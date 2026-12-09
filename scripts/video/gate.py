#!/usr/bin/env python3
"""The checks a video must pass before it may be published. Exit 0 = pass, 1 = fail (each failure printed).

usage: python3 scripts/video/gate.py <work> [--spec-only]

--spec-only checks the script and the YouTube copy before any money is spent (run it right after writing spec.json)."""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vlib
from vlib import CFG

W = sys.argv[1].rstrip('/'); spec = vlib.load_spec(W); bad = []
fail = lambda m: bad.append(m)

# ---- words that must never appear, in anything said, shown or published
texts = []
def gather(o, path=''):
    if isinstance(o, str): texts.append((path, o))
    elif isinstance(o, dict):
        for k, v in o.items(): gather(v, path + '/' + k)
    elif isinstance(o, list):
        for n, v in enumerate(o): gather(v, '%s[%d]' % (path, n))
gather(spec)
for path, t in texts:
    low = ' ' + t.lower()
    for w in CFG['forbidden']:
        if re.search(w, low): fail('forbidden text (%s) at %s: %s' % (w, path, t[:60]))
    if re.search(r'\b(guarantee|100% accurate|no errors|never wrong|best in india|number one|#1)\b', low): fail('claim that cannot be supported at %s: %s' % (path, t[:80]))

# ---- structure
sc = spec.get('scenes') or []
if not 4 <= len(sc) <= 9: fail('scenes: %d (want 4 to 9)' % len(sc))
for i, s in enumerate(sc, 1):
    if not (s.get('text') or '').strip(): fail('scene %d has no narration' % i)
    n = len((s.get('text') or '').split())
    if n > 75: fail('scene %d narration is %d words (keep a scene under 75)' % (i, n))
words = sum(len((s.get('text') or '').split()) for s in sc if not s.get('lib'))
cap = CFG['caps']['max_narration_sec']
if words > cap * CFG['words_per_sec']: fail('narration is %d words, about %ds; the budget allows %ds (%d words)' % (words, words / CFG['words_per_sec'], cap, cap * CFG['words_per_sec']))
cl = CFG['closing_scene']
if not sc or sc[-1].get('lib') != cl['lib'] or sc[-1].get('text') != cl['text']: fail('the last scene must be the library closing scene: lib "%s" with its exact text' % cl['lib'])
for i, s in enumerate(sc, 1):
    if not s.get('chapter') or len(s['chapter']) > 40: fail('scene %d needs a "chapter" label of at most 40 characters' % i)
    if re.search(r'\d', s.get('text') or ''): fail('scene %d: write numbers as words in the narration (the voice reads digits badly)' % i)

# ---- YouTube copy
def copy_ok(c, where, short=False):
    if not c: return fail('%s: no YouTube copy' % where)
    t, d, tags = c.get('title') or '', c.get('description') or '', c.get('tags') or []
    if not 20 <= len(t) <= 95: fail('%s: title is %d characters (20 to 95)' % (where, len(t)))
    if re.search(r'[<>]', t + d): fail('%s: angle brackets are not allowed by YouTube' % where)
    if not (150 if not short else 60) <= len(d) <= 4500: fail('%s: description is %d characters' % (where, len(d)))
    if 'aiaccountant.com' not in d: fail('%s: description has no link to the site' % where)
    if not 3 <= len(tags) <= 15 or len(','.join(tags)) > 450: fail('%s: tags (%d, %d characters)' % (where, len(tags), len(','.join(tags))))
copy_ok(spec.get('youtube'), 'long video')
shorts = spec.get('shorts') or []
if not 1 <= len(shorts) <= CFG['shorts_per_video']: fail('shorts: %d (want 1 to %d)' % (len(shorts), CFG['shorts_per_video']))
seen_t, seen_r, covered = set(), set(), set()
for s in shorts:
    w = 'short ' + str(s.get('key'))
    copy_ok(s, w, short=True)
    if not re.fullmatch(r'[A-Za-z0-9-]{2,24}', str(s.get('key') or '')): fail(w + ': key must be letters, digits, hyphen')
    a, b = s.get('from', 0), s.get('to', 0)
    if not (1 <= a <= b <= len(sc)): fail(w + ': from/to must be scene numbers in order')
    if (a, b) in seen_r: fail(w + ': same scenes as another Short; every Short must be a different cut')
    seen_r.add((a, b))
    if (s.get('title') or '').lower() in seen_t: fail(w + ': title repeats another Short')
    seen_t.add((s.get('title') or '').lower())
    hl = s.get('headline') or []
    if len(hl) != 2 or any(len(x.replace('*', '')) > 24 for x in hl): fail(w + ': headline must be two lines of at most 24 characters')
    if not s.get('task_keys'): fail(w + ': no task_keys')
    covered |= set(s.get('task_keys') or [])
tasks = set(spec.get('task_keys') or [])
if not tasks: fail('spec.task_keys is empty')
if tasks - covered: fail('tasks with no Short: %s' % sorted(tasks - covered))
if covered - tasks: fail('Shorts name tasks that are not in spec.task_keys: %s' % sorted(covered - tasks))

if '--spec-only' not in sys.argv:
    # ---- the rendered files
    def media(p):
        r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,width,height,duration,nb_frames', '-of', 'json', p], capture_output=True, text=True)
        st = json.loads(r.stdout or '{}').get('streams') or []
        v = next((x for x in st if x['codec_type'] == 'video'), None); a = next((x for x in st if x['codec_type'] == 'audio'), None)
        return v, a
    def loud(p):
        r = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True)
        m = re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr); return float(m[-1]) if m else None
    def black(p):
        r = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-vf', 'blackdetect=d=1.2:pix_th=0.06', '-an', '-f', 'null', '-'], capture_output=True, text=True)
        return re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', r.stderr)
    def freeze(p):
        r = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-vf', 'freezedetect=n=0.001:d=6', '-an', '-f', 'null', '-'], capture_output=True, text=True)
        return re.findall(r'freeze_start: ([\d.]+)', r.stderr)
    files = [('long', 1920, 1080, CFG['length_sec']['long'])] + [('short-' + s['key'], 1080, 1920, CFG['length_sec']['short']) for s in shorts]
    for name, w, h, (lo, hi) in files:
        p = '%s/out/%s.mp4' % (W, name)
        if not os.path.exists(p): fail(name + ': file missing'); continue
        v, a = media(p)
        if not v or not a: fail(name + ': needs one video and one audio stream'); continue
        if (v['width'], v['height']) != (w, h): fail('%s: %sx%s, want %dx%d' % (name, v['width'], v['height'], w, h))
        dv, da = float(v['duration']), float(a['duration'])
        if abs(dv - da) > 0.25: fail('%s: picture %.2fs and sound %.2fs differ' % (name, dv, da))
        if not lo <= dv <= hi: fail('%s: %.1fs long, want %d to %d' % (name, dv, lo, hi))
        L = loud(p)
        if L is None or not -19 <= L <= -13: fail('%s: loudness %s LUFS, want -19 to -13' % (name, L))
        bl = [b for b in black(p) if float(b[1]) < dv - 0.2 and name == 'long']
        if bl: fail('%s: black picture at %s' % (name, bl[:3]))
        fr = freeze(p)
        if fr: fail('%s: picture does not move for 6s or more from %s' % (name, fr[:3]))
        print('%-22s %6.1fs  %s LUFS' % (name, dv, L))
    if not os.path.exists(W + '/out/thumbnail.png'): fail('thumbnail missing')
    vo = json.load(open(W + '/audio/vo.json'))
    for s in vo:
        d = '%s/pres/s%d' % (W, s['i'])
        if spec['scenes'][s['i'] - 1].get('presenter') is False: continue
        if not os.path.isdir(d) or len(os.listdir(d)) < s['dur'] * 29: fail('scene %d: presenter frames missing or short' % s['i'])

if bad:
    print('GATE FAILED'); [print(' -', b) for b in bad]; sys.exit(1)
print('GATE PASSED')
