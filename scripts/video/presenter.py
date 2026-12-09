#!/usr/bin/env python3
"""Generate the presenter clip for every scene (HeyGen Avatar IV through OpenRouter) and cut it into frames.

usage: python3 scripts/video/presenter.py <work> --run <run_id> [--estimate]

Reads audio/vo.json. Stops before spending if the clips would cost more than the per-video cap, if the month cap
would be passed, or if the OpenRouter key does not hold enough. Safe to run again: finished clips are kept."""
import json, os, sys, time, secrets
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vlib
from vlib import CFG, die

W = sys.argv[1].rstrip('/')
run = sys.argv[sys.argv.index('--run') + 1] if '--run' in sys.argv else None
P = CFG['presenter']
spec = vlib.load_spec(W)
vo = json.load(open(W + '/audio/vo.json'))
os.makedirs(W + '/pres', exist_ok=True)
jf = W + '/pres/jobs.json'
jobs = json.load(open(jf)) if os.path.exists(jf) else {}
save = lambda: json.dump(jobs, open(jf, 'w'))
need = [s for s in vo if not s.get('lib') and spec['scenes'][s['i'] - 1].get('presenter') is not False]
todo = [s for s in need if not jobs.get(str(s['i']), {}).get('done')]
est = sum(s['dur'] for s in todo) * P['usd_per_sec']
spent_here = sum(j.get('cost', 0) for j in jobs.values())
caps = CFG['caps']
print('clips to make: %d (%.0fs), estimate $%.2f; already spent on this video $%.2f' % (len(todo), sum(s['dur'] for s in todo), est, spent_here))
if '--estimate' in sys.argv: sys.exit(0)
if spent_here + est > caps['per_video_usd']:
    die('presenter clips would cost $%.2f, over the $%d cap for one video. Shorten the script.' % (spent_here + est, caps['per_video_usd']))
if vlib.month_spend() + est > caps['month_usd']:
    die('monthly cap of $%d would be passed.' % caps['month_usd'])
limit, left = vlib.key_left()
if left is not None and left < est + 1:
    die('OpenRouter key has $%.2f left; these clips need about $%.2f.' % (left, est))

img = vlib.store_url(P['image'])
tmp = []
for s in todo:
    i = str(s['i']); j = jobs.setdefault(i, {})
    if j.get('id'): continue
    key = '%s/%s-s%s.mp3' % (CFG['storage']['tmp'], secrets.token_hex(6), i)
    aurl = vlib.store_put('%s/audio/s%s.mp3' % (W, i), key, 'audio/mpeg'); tmp.append(key); j['tmp'] = key
    body = {'model': P['model'], 'prompt': s['text'], 'aspect_ratio': P['aspect_ratio'], 'resolution': P['resolution'],
            'input_references': [{'type': 'image_url', 'image_url': {'url': img}}, {'type': 'audio_url', 'audio_url': {'url': aurl}}],
            'provider': {'options': {'heygen': {'parameters': {'motion_prompt': P['motion_prompt']}}}}}
    t = vlib.curl(['-X', 'POST', vlib.OR + '/videos', '-H', 'Authorization: Bearer dummy', '-H', 'Content-Type: application/json', '-d', json.dumps(body)], tries=1)
    try: r = json.loads(t[t.index('{'):])
    except Exception: r = {'error': {'message': t[:200]}}
    if 'id' not in r:
        save(); die('presenter request for scene %s was refused: %s' % (i, json.dumps(r.get('error', r))[:300]))
    j['id'] = r['id']; save(); print('scene', i, 'submitted')

deadline = time.time() + 40 * 60
while True:
    waiting = [i for i, j in jobs.items() if j.get('id') and not j.get('done')]
    if not waiting: break
    if time.time() > deadline: save(); die('presenter clips still not ready after 40 minutes: scenes %s. Run this again later; nothing is charged twice.' % waiting)
    for i in waiting:
        j = jobs[i]
        try: r = json.loads(vlib.curl([vlib.OR + '/videos/' + j['id'], '-H', 'Authorization: Bearer dummy']))
        except Exception: continue
        st = r.get('status')
        if st == 'completed':
            mp4 = '%s/pres/p%s.mp4' % (W, i)
            vlib.sh(['curl', '-sS', '-L', '-m', '300', '-o', mp4, '%s/videos/%s/content?index=0' % (vlib.OR, j['id']), '-H', 'Authorization: Bearer dummy'])
            if vlib.probe(mp4) < 1: continue
            j['cost'] = float((r.get('usage') or {}).get('cost') or 0); j['done'] = True; save(); print('scene', i, 'ready, $%.2f' % j['cost'])
        elif st in ('failed', 'error', 'cancelled'):
            j.pop('id', None); save(); die('presenter clip for scene %s failed at the provider: %s. Run this again to retry that scene.' % (i, json.dumps(r)[:300]))
    time.sleep(20)

# frames, for every scene that has a clip (library scenes included)
for s in vo:
    i = s['i']; mp4 = '%s/pres/p%d.mp4' % (W, i); d = '%s/pres/s%d' % (W, i)
    if not os.path.exists(mp4): continue
    if abs(vlib.probe(mp4) - s['dur']) > 0.5: die('scene %d: presenter clip is %.2fs, voice is %.2fs' % (i, vlib.probe(mp4), s['dur']))
    if not os.path.isdir(d) or len(os.listdir(d)) < s['dur'] * 29:
        os.makedirs(d, exist_ok=True)
        vlib.sh(['ffmpeg', '-loglevel', 'error', '-y', '-i', mp4, '-vf', 'fps=30,scale=640:640:flags=lanczos', '-q:v', '3', d + '/%04d.jpg'])
    print('scene %d frames %d' % (i, len(os.listdir(d))))
for j in jobs.values():
    if j.get('tmp'):
        try: vlib.store_del(j.pop('tmp'))
        except SystemExit: pass
save()
total = sum(j.get('cost', 0) for j in jobs.values())
json.dump({'presenter_usd': round(total, 4)}, open(W + '/pres/cost.json', 'w'))
if run: vlib.run_save(run_id=run, spend_usd=round(total + sum(s['dur'] for s in vo if not s.get('lib')) * CFG['voice']['usd_per_sec'], 2))
print('presenter spend $%.2f' % total)
