#!/usr/bin/env python3
"""Upload a video to the connected YouTube channel through treg.

usage:
  python3 scripts/video/youtube_upload.py --video <path-or-url> --copy video/<name>/youtube.md \
      [--thumbnail <path-or-url>] [--privacy private|unlisted|public]

Flow: start a resumable session (metadata), send the bytes, set the thumbnail.
Privacy is set at upload time (default private). The treg YouTube connection
can upload and set thumbnails but cannot edit a video afterwards (tried
8 Dec 2026: "insufficient authentication scopes"), so a private upload is made
public in YouTube Studio, not from here.

The treg token is read from ~/.treg/config.json and passed to curl through a
temporary header file. It is never printed and never written anywhere else.
Where that file does not exist, a placeholder token is sent and the environment's
network proxy adds the real one (the same arrangement as scripts/recs/gsc_call.py).
Exit code 3 means YouTube's daily upload allowance (shared across treg) is
used up; it resets at 08:00 UTC.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile

TREG = "https://treg.to/call/"
YT = "youtube/"  # the team's tool name on treg


def curl(args, hdr):
    r = subprocess.run(["curl", "-sS", "-H", "@" + hdr] + args, capture_output=True, text=True)
    return r.stdout, r.stderr


def fetch(src, dest):
    if re.match(r"^https?://", src):
        subprocess.run(["curl", "-sS", "-L", "-o", dest, src], check=True)
        return dest
    return src


def parse_copy(path):
    t = open(path).read()
    sec = lambda a, b: t.split("## " + a)[1].split("## " + b)[0].strip()
    return sec("Title", "Description"), sec("Description", "Tags"), [x.strip() for x in sec("Tags", "Upload notes").split(",")]


def headers(tmp):
    p = os.path.expanduser("~/.treg/config.json")
    cfg = json.load(open(p)) if os.path.exists(p) else {"token": "dummy"}
    hdr = os.path.join(tmp, "h")
    fd = os.open(hdr, os.O_WRONLY | os.O_CREAT, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write("X-Treg-Token: %s\n" % cfg["token"])
        if cfg.get("active_org"):
            f.write("X-Treg-Org: %s\n" % cfg["active_org"])
    return hdr


def clean(tmp):
    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))
    os.rmdir(tmp)


class DailyLimit(Exception):
    pass


def upload(video, title, desc, tags, thumbnail=None, privacy="private", category="28"):
    """Upload one video. Returns its YouTube id. Raises DailyLimit when YouTube's daily allowance is used up."""
    tmp = tempfile.mkdtemp()
    hdr = headers(tmp)
    try:
        video = fetch(video, os.path.join(tmp, "video.mp4"))
        size = os.path.getsize(video)
        status = {"privacyStatus": privacy, "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}
        meta = os.path.join(tmp, "meta.json")
        json.dump({"snippet": {"title": title, "description": desc, "tags": tags, "categoryId": category,
                               "defaultLanguage": "en", "defaultAudioLanguage": "en-IN"}, "status": status}, open(meta, "w"))

        # 1. start the session
        hfile, bfile = os.path.join(tmp, "ih"), os.path.join(tmp, "ib")
        curl(["-o", bfile, "-D", hfile, "-X", "POST",
              TREG + YT + "upload/youtube/v3/videos?part=id,snippet,status&uploadType=resumable",
              "-H", "Content-Type: application/json; charset=UTF-8", "-H", "X-Upload-Content-Type: video/mp4",
              "-H", "X-Upload-Content-Length: %d" % size, "--data-binary", "@" + meta], hdr)
        heads = open(hfile).read()
        loc = re.search(r"(?im)^location:\s*(\S+)", heads)
        if not loc:
            body = open(bfile).read()
            if "video_insert" in body or "Quota exceeded" in body or "uploadLimitExceeded" in body or re.search(r"(?m)^HTTP/\S+ 429", heads):
                raise DailyLimit()
            raise RuntimeError("no upload address returned: %s %s" % (re.findall(r"(?m)^HTTP/\S+ \d+", heads), body[:400]))
        session = loc.group(1)

        # 2. send the bytes: through treg first, then straight to the session address
        out = ""
        for target, h in ((TREG + session, hdr), (session, os.devnull)):
            out, err = curl(["-X", "PUT", target, "-H", "Content-Type: video/mp4", "--data-binary", "@" + video,
                             "--max-time", "900"], h)
            if '"id"' in out:
                break
            print("upload attempt did not return a video:", (out or err)[:300])
        if '"id"' not in out:
            raise RuntimeError("upload did not return a video id")
        vid = json.loads(out)["id"]

        # 3. thumbnail
        if thumbnail:
            th = fetch(thumbnail, os.path.join(tmp, "thumb.png"))
            out, _ = curl(["-X", "POST", TREG + YT + "upload/youtube/v3/thumbnails/set?videoId=%s&uploadType=media" % vid,
                           "-H", "Content-Type: image/png", "--data-binary", "@" + th], hdr)
            print("thumbnail:", "set" if '"items"' in out else out[:300])
        return vid
    finally:
        clean(tmp)


def status(ids):
    """privacyStatus and uploadStatus for a list of video ids."""
    tmp = tempfile.mkdtemp()
    hdr = headers(tmp)
    try:
        out, _ = curl([TREG + YT + "youtube/v3/videos?part=status,snippet&id=" + ",".join(ids)], hdr)
        return {i["id"]: {"privacy": i["status"]["privacyStatus"], "upload": i["status"]["uploadStatus"], "title": i["snippet"]["title"]}
                for i in json.loads(out).get("items", [])}
    finally:
        clean(tmp)


def connected(probe="J0rFdKB6Mis"):
    """True when the YouTube connection answers in this session (a read of one known video; nothing is uploaded)."""
    tmp = tempfile.mkdtemp()
    hdr = headers(tmp)
    try:
        out, _ = curl(["-m", "60", TREG + YT + "youtube/v3/videos?part=status&id=" + probe], hdr)
        try:
            return "items" in json.loads(out), out[:200]
        except Exception:
            return False, out[:200]
    finally:
        clean(tmp)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--copy", required=True, help="markdown file with Title, Description, Tags sections")
    ap.add_argument("--thumbnail")
    ap.add_argument("--privacy", default="private", choices=["private", "unlisted", "public"])
    ap.add_argument("--category", default="28")
    a = ap.parse_args()
    title, desc, tags = parse_copy(a.copy)
    try:
        vid = upload(a.video, title, desc, tags, a.thumbnail, a.privacy, a.category)
    except DailyLimit:
        print("blocked: daily upload allowance used up (resets 08:00 UTC)")
        sys.exit(3)
    except RuntimeError as e:
        print(e)
        sys.exit(1)
    print("uploaded as %s:" % a.privacy, vid)
    print("https://www.youtube.com/watch?v=" + vid)


if __name__ == "__main__":
    main()
