#!/usr/bin/env python3
"""Assemble, check and render one video and its Shorts.

usage: python3 scripts/video/build.py <work> prepare     # copy the engine in, fetch library screens, write data.js, print timing
       python3 scripts/video/build.py <work> stills      # contact sheets in <work>/stills to look at before the full render
       python3 scripts/video/build.py <work> check       # the engine's own layout check, wide and every Short
       python3 scripts/video/build.py <work> render      # out/long.mp4, out/short-<key>.mp4, out/thumbnail.png

<work> holds spec.json, audio/ (from voice_collect.py), pres/ (from presenter.py), shots/ and boxes.json (from capture)."""
import hashlib, json, os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vlib
from vlib import CFG

W = os.path.abspath(sys.argv[1]); cmd = sys.argv[2]
ENG = os.path.join(vlib.ROOT, 'video', 'engine')
spec = vlib.load_spec(W)
FPS = 30


def run(args, cwd=W, quiet=False):
    r = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.stdout.write(r.stdout[-3000:]); sys.stderr.write(r.stderr[-3000:])
        raise SystemExit('failed: ' + ' '.join(args[:4]))
    if not quiet and r.stdout.strip(): print(r.stdout.strip()[-1500:])
    return r.stdout


def shot_names(o, acc):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ('img', 'shot') and isinstance(v, str): acc.add(v)
            else: shot_names(v, acc)
    elif isinstance(o, list):
        for v in o: shot_names(v, acc)
    return acc


def prepare():
    if not os.path.isdir(ENG + '/node_modules/gsap'):
        run(['npm', 'install', '--no-audit', '--no-fund', '--silent'], cwd=ENG, quiet=True)
    for f in ('comp.html', 'render.js', 'thumb.html'):
        shutil.copy(os.path.join(ENG, f), W)
    for d in ('logo', 'node_modules'):
        if not os.path.isdir(os.path.join(W, d)): shutil.copytree(os.path.join(ENG, d), os.path.join(W, d), symlinks=True)
    # screens: a name like "bank/f1_review" comes from the shared library, with that set's boxes under BOXES.bank
    boxes = json.load(open(W + '/boxes.json')) if os.path.exists(W + '/boxes.json') else {}
    lib = CFG['storage']['lib'] + '/shots/'
    for n in sorted(shot_names(spec, set())):
        p = '%s/shots/%s.png' % (W, n)
        if os.path.exists(p): continue
        if '/' not in n: raise SystemExit('screen %s is not in %s/shots and is not a library name (set/shot)' % (n, W))
        vlib.store_get(lib + n + '.png', p); print('library screen', n)
    for st in sorted({n.split('/')[0] for n in shot_names(spec, set()) if '/' in n}):
        boxes[st] = json.load(open(vlib.store_get(lib + st + '.boxes.json', '%s/shots/%s.boxes.json' % (W, st))))
    vo = json.load(open(W + '/audio/vo.json'))
    if len(vo) != len(spec['scenes']): raise SystemExit('vo.json has %d scenes, spec has %d' % (len(vo), len(spec['scenes'])))
    cnt = {str(s['i']): len(os.listdir('%s/pres/s%d' % (W, s['i']))) for s in vo if os.path.isdir('%s/pres/s%d' % (W, s['i']))}
    open(W + '/data.js', 'w').write(
        'window.SPEC=%s;\nwindow.VO=%s;\nwindow.CNT=%s;\nwindow.BOXES=%s;\n' % (
            json.dumps(spec, ensure_ascii=False), json.dumps([{'i': s['i'], 'dur': s['dur'], 'words': s['words']} for s in vo]), json.dumps(cnt), json.dumps(boxes)))
    return timing()


def timing(query=None):
    a = ['node', 'render.js', 'comp.html', 'tmp', '--info'] + (['--query', query] if query else [])
    out = run(a, quiet=True)
    return json.loads([l for l in out.splitlines() if l.strip().startswith('{')][-1])


def views():
    v = [('long', None, 1920, 1080)]
    for k, s in enumerate(spec.get('shorts') or []):
        v.append(('short-' + s['key'], 'mode=tall&short=%d' % k, 1080, 1920))
    return v


def stills():
    T = prepare(); shutil.rmtree(W + '/stills', ignore_errors=True); os.makedirs(W + '/stills')
    for name, q, w, h in views():
        t = timing(q) if q else T
        if q:
            pts = [round(t['T0'] + (t['TE'] - t['T0']) * f, 2) for f in (0.03, 0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86, 0.94, 0.995)]
        else:
            pts = []
            for st, du in zip(t['ST'], t['DUR']): pts += [round(st + du * f, 2) for f in (0.12, 0.45, 0.8, 0.97)]
        d = '%s/stills/%s' % (W, name)
        run(['node', 'render.js', 'comp.html', d, '--w', str(w), '--h', str(h), '--times', ','.join(map(str, pts))] + (['--query', q] if q else []), quiet=True)
        files = sorted(os.listdir(d)); per = 4 if not q else 5; tile = (480, 270) if not q else (270, 480)
        for n in range(0, len(files), per * 2):
            part = files[n:n + per * 2]; lst = d + '/_l.txt'
            open(lst, 'w').write(''.join("file '%s/%s'\nduration 1\n" % (d, f) for f in part))
            run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-vf', 'scale=%d:%d,tile=%dx2' % (tile[0] * 2, tile[1] * 2, per), '-frames:v', '1', '-q:v', '3',
                 '%s/stills/%s-sheet%d.jpg' % (W, name, n // (per * 2) + 1)], quiet=True)
        print('%s: %d stills at %s' % (name, len(files), pts))
    print('look at every sheet in %s/stills before rendering' % W)


def check():
    prepare(); bad = 0
    for name, q, w, h in views():
        r = subprocess.run(['node', 'render.js', 'comp.html', 'tmp', '--check', '--w', str(w), '--h', str(h)] + (['--query', q] if q else []), cwd=W, capture_output=True, text=True)
        lines = [l for l in (r.stdout + r.stderr).splitlines() if l.startswith('CHECK') or 'Error' in l or 'PAGEERR' in l]
        print(name + ':', '; '.join(lines) or ('exit %d' % r.returncode))
        bad += r.returncode != 0
    if bad: raise SystemExit('layout check failed')


def mix(voice, music, off, length, out):
    fo = max(0.0, length - 2.9)
    run(['ffmpeg', '-loglevel', 'error', '-y', '-i', voice, '-stream_loop', '-1', '-ss', str(off), '-i', music, '-filter_complex',
         '[1]atrim=0:%(L)s,aresample=48000,aformat=channel_layouts=stereo,volume=0.135,afade=t=in:d=0.8,afade=t=out:st=%(F)s:d=2.9[m];'
         '[0]asplit=2[v1][v2];[m][v1]sidechaincompress=threshold=0.02:ratio=3:attack=30:release=800:makeup=1[md];'
         '[v2][md]amix=inputs=2:normalize=0,volume=7dB,alimiter=limit=0.84:attack=5:release=60:level=disabled[o]' % {'L': length, 'F': fo},
         '-map', '[o]', '-ar', '48000', '-c:a', 'pcm_s16le', out], quiet=True)


def encode(frames, start, audio, out, crf):
    run(['ffmpeg', '-loglevel', 'error', '-y', '-framerate', str(FPS), '-start_number', str(start), '-i', frames + '/%05d.jpg', '-i', audio,
         '-c:v', 'libx264', '-preset', 'slow', '-crf', str(crf), '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
         '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', out], quiet=True)


def render():
    T = prepare(); os.makedirs(W + '/out', exist_ok=True)
    tracks = CFG['music']; track = tracks[int(hashlib.md5(spec['slug'].encode()).hexdigest(), 16) % len(tracks)]
    music = vlib.store_get(track, W + '/audio/music.mp3') if not os.path.exists(W + '/audio/music.mp3') else W + '/audio/music.mp3'
    n = len(T['ST']); END = T['END']
    ins, fc = [], ''
    for i in range(n):
        ins += ['-i', '%s/audio/s%d.mp3' % (W, i + 1)]; fc += '[%d]adelay=%d:all=1[a%d];' % (i, round(T['ST'][i] * 1000), i)
    run(['ffmpeg', '-loglevel', 'error', '-y'] + ins + ['-filter_complex', fc + ''.join('[a%d]' % i for i in range(n)) +
         'amix=inputs=%d:normalize=0,apad=whole_dur=%s,atrim=0:%s,aresample=48000,aformat=channel_layouts=stereo[v]' % (n, END, END),
         '-map', '[v]', '-c:a', 'pcm_s16le', W + '/audio/voice.wav'], quiet=True)
    only = sys.argv[3] if len(sys.argv) > 3 else None
    for name, q, w, h in views():
        if only and name != only: continue
        t = timing(q) if q else T
        d = '%s/frames-%s' % (W, name); shutil.rmtree(d, ignore_errors=True)
        run(['node', 'render.js', 'comp.html', d, '--w', str(w), '--h', str(h), '--workers', '4'] + (['--query', q] if q else []), quiet=True)
        if not q:
            mix(W + '/audio/voice.wav', music, 0, END, W + '/audio/mix-long.wav')
            encode(d, 0, W + '/audio/mix-long.wav', W + '/out/long.mp4', 17)
        else:
            L = round(t['TE'] - t['T0'], 3); cut = '%s/audio/v-%s.wav' % (W, name)
            run(['ffmpeg', '-loglevel', 'error', '-y', '-i', W + '/audio/voice.wav', '-af', 'atrim=%s:%s,asetpts=PTS-STARTPTS,apad=whole_dur=%s,atrim=0:%s' % (t['T0'], t['T1'], L, L),
                 '-c:a', 'pcm_s16le', cut], quiet=True)
            mix(cut, music, round(t['T0'] % 60, 2), L, '%s/audio/mix-%s.wav' % (W, name))
            encode(d, round(t['T0'] * FPS), '%s/audio/mix-%s.wav' % (W, name), '%s/out/%s.mp4' % (W, name), 18)
        shutil.rmtree(d, ignore_errors=True)
        print('%s.mp4  %.1fs' % (name, vlib.probe('%s/out/%s.mp4' % (W, name))))
    if not only:
        run(['node', 'render.js', 'thumb.html', 'out', '--thumb'], quiet=True)
        print('thumbnail.png')


if cmd == 'prepare': print(json.dumps(prepare()))
elif cmd == 'stills': stills()
elif cmd == 'check': check()
elif cmd == 'render': render()
else: raise SystemExit(__doc__)
