#!/usr/bin/env python3
"""Collect the narration clips and their word timings into <work>/audio.

usage: python3 scripts/video/voice_collect.py <work> [--status-file <json>]

The voice is generated with the ElevenLabs connector (creative_generate_speech, one call per scene, prompt = the
scene's text exactly; then creative_get_flow_run_status until all_completed). That status result holds, for every
clip, the audio address and the start and end of each word. This script reads it from the session's own transcript
(or from --status-file if you saved it), matches clips to scenes by their text, downloads the audio and writes
audio/vo.json. Scenes with "lib" take their audio, words and presenter clip from the shared library instead."""
import glob, json, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vlib

W = sys.argv[1].rstrip('/')
spec = vlib.load_spec(W)
norm = lambda s: re.sub(r'\s+', ' ', s or '').strip()
media = {}


def take(found):
    for m in found.get('media') or []:
        if m.get('kind') == 'audio' and m.get('words') and m.get('url'):
            media[norm(m.get('prompt'))] = m


def walk(x):
    if isinstance(x, str):
        s = x.lstrip()
        if s.startswith('{') and '"media"' in s and '"words"' in s:
            try: take(json.loads(s))
            except Exception: pass
    elif isinstance(x, dict):
        for v in x.values(): walk(v)
    elif isinstance(x, list):
        for v in x: walk(v)


if '--status-file' in sys.argv:
    walk(open(sys.argv[sys.argv.index('--status-file') + 1]).read())
else:
    files = [f for f in glob.glob(os.path.expanduser('~/.claude/projects/**/*.jsonl'), recursive=True) if time.time() - os.path.getmtime(f) < 6 * 3600]
    for f in sorted(files, key=os.path.getmtime):
        for line in open(f, errors='ignore'):
            if '\\"words\\"' not in line and '"words"' not in line: continue
            try: walk(json.loads(line))
            except Exception: continue

os.makedirs(W + '/audio', exist_ok=True)
out, missing = [], []
for i, sc in enumerate(spec['scenes'], 1):
    mp3 = '%s/audio/s%d.mp3' % (W, i)
    if sc.get('lib'):
        base = '%s/scenes/%s/' % (vlib.CFG['storage']['lib'], sc['lib'])
        vlib.store_get(base + 'audio.mp3', mp3)
        meta = json.load(open(vlib.store_get(base + 'meta.json', '%s/audio/lib%d.json' % (W, i))))
        if norm(meta['text']) != norm(sc['text']):
            raise SystemExit('scene %d: its text must be exactly the library text: %s' % (i, meta['text']))
        vlib.store_get(base + 'pres.mp4', '%s/pres/p%d.mp4' % (W, i))
        words = meta['words']
    else:
        m = media.get(norm(sc['text']))
        if not m: missing.append(i); continue
        r = vlib.sh(['curl', '-sS', '-L', '-m', '120', '-o', mp3, '-w', '%{http_code}', m['url']])
        if r.stdout.strip() != '200': raise SystemExit('scene %d: audio download failed (%s)' % (i, r.stdout.strip()))
        words = [[w['text'], w['start'], w['end']] for w in m['words'] if w.get('type') == 'word']
    dur = round(vlib.probe(mp3), 2)
    if abs(len(words) - len(sc['text'].split())) > 3:
        raise SystemExit('scene %d: the voice has %d words, the script has %d. Do not publish this clip; generate the scene again.' % (i, len(words), len(sc['text'].split())))
    if dur < 1 or not words or words[-1][2] > dur + 0.6:
        raise SystemExit('scene %d: audio (%.2fs) and word timings do not agree' % (i, dur))
    out.append({'i': i, 'text': sc['text'], 'dur': dur, 'words': words, 'lib': sc.get('lib')})
    print('scene %d  %.2fs  %d words%s' % (i, dur, len(words), '  (library)' if sc.get('lib') else ''))
if missing:
    raise SystemExit('no voice clip found for scene(s) %s. Generate them with the exact scene text, poll the status once more, then run this again.' % missing)
json.dump(out, open(W + '/audio/vo.json', 'w'))
total = sum(s['dur'] for s in out)
print('narration %.1fs, video about %.1fs' % (total, total + 0.5 * len(out) + 2.6))
