#!/usr/bin/env python3
"""The shared screen library: list it, or add a video's screens to it so later videos can reuse them.

usage: python3 scripts/video/lib_push.py --list
       python3 scripts/video/lib_push.py <work> <set-name> [notes.json]

Adding uploads <work>/shots/*.png as <set-name>/<shot>.png with <work>/boxes.json as the set's boxes. notes.json is
{"<shot>": "one line saying what the screen shows"}; every new screen needs one. A later spec uses a library
screen as "<set-name>/<shot>" and its boxes as "<set-name>.<dotted name>"."""
import datetime, json, os, re, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vlib
LIB = vlib.CFG['storage']['lib'] + '/shots'
tmp = tempfile.mkdtemp()
try: idx = json.load(open(vlib.store_get(LIB + '/index.json', tmp + '/index.json')))
except SystemExit: idx = {}
if sys.argv[1] == '--list':
    print(json.dumps(idx, indent=1)); sys.exit(0)
W, name = sys.argv[1].rstrip('/'), sys.argv[2]
if not re.fullmatch(r'[a-z0-9-]{2,30}', name): raise SystemExit('set name: lowercase letters, digits, hyphen')
given = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
shots = sorted(f[:-4] for f in os.listdir(W + '/shots') if f.endswith('.png'))
notes = (idx.get(name) or {}).get('shots') or {}
notes.update(given)
lack = [s for s in shots if not notes.get(s)]
if lack: raise SystemExit('say what these screens show (notes.json): %s' % lack)
for s in shots:
    vlib.store_put('%s/shots/%s.png' % (W, s), '%s/%s/%s.png' % (LIB, name, s), 'image/png')
bf = W + '/boxes.json'
if not os.path.exists(bf): open(bf, 'w').write('{}')
vlib.store_put(bf, '%s/%s.boxes.json' % (LIB, name), 'application/json')
idx[name] = {'captured': datetime.date.today().isoformat(), 'from_video': vlib.load_spec(W).get('slug'), 'shots': {s: notes[s] for s in shots}}
json.dump(idx, open(tmp + '/index.json', 'w'), indent=1)
vlib.store_put(tmp + '/index.json', LIB + '/index.json', 'application/json')
print('library set %s: %d screens' % (name, len(shots)))
