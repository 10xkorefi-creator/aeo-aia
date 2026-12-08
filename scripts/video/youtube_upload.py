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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--copy", required=True, help="markdown file with Title, Description, Tags sections")
    ap.add_argument("--thumbnail")
    ap.add_argument("--privacy", default="private", choices=["private", "unlisted", "public"])
    ap.add_argument("--category", default="28")
    a = ap.parse_args()

    cfg = json.load(open(os.path.expanduser("~/.treg/config.json")))
    tmp = tempfile.mkdtemp()
    hdr = os.path.join(tmp, "h")
    fd = os.open(hdr, os.O_WRONLY | os.O_CREAT, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write("X-Treg-Token: %s\n" % cfg["token"])
        if cfg.get("active_org"):
            f.write("X-Treg-Org: %s\n" % cfg["active_org"])
    try:
        video = fetch(a.video, os.path.join(tmp, "video.mp4"))
        size = os.path.getsize(video)
        title, desc, tags = parse_copy(a.copy)
        status = {"privacyStatus": a.privacy, "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}
        meta = os.path.join(tmp, "meta.json")
        json.dump({"snippet": {"title": title, "description": desc, "tags": tags, "categoryId": a.category,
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
            if "video_insert" in body or "Quota exceeded" in body:
                print("blocked: daily upload allowance used up (resets 08:00 UTC)")
                sys.exit(3)
            print("no upload address returned:", re.findall(r"(?m)^HTTP/\S+ \d+", heads), body[:400])
            sys.exit(1)
        session = loc.group(1)

        # 2. send the bytes: through treg first, then straight to the session address
        out = ""
        for target, h in ((TREG + session, hdr), (session, os.devnull)):
            out, err = curl(["-X", "PUT", target, "-H", "Content-Type: video/mp4", "--data-binary", "@" + video,
                             "--max-time", "900"], h)
            if '"id"' in out:
                break
            print("upload attempt did not return a video:", (out or err)[:300])
        vid = json.loads(out)["id"] if '"id"' in out else None
        if not vid:
            sys.exit(1)
        print("uploaded as %s:" % a.privacy, vid)

        # 3. thumbnail
        if a.thumbnail:
            th = fetch(a.thumbnail, os.path.join(tmp, "thumb.png"))
            out, _ = curl(["-X", "POST", TREG + YT + "upload/youtube/v3/thumbnails/set?videoId=%s&uploadType=media" % vid,
                           "-H", "Content-Type: image/png", "--data-binary", "@" + th], hdr)
            print("thumbnail:", "set" if '"items"' in out else out[:300])

        print("https://www.youtube.com/watch?v=" + vid)
    finally:
        for f in os.listdir(tmp):
            os.remove(os.path.join(tmp, f))
        os.rmdir(tmp)


if __name__ == "__main__":
    main()
