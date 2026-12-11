#!/usr/bin/env python3
"""Publish a finished video and its Shorts on YouTube as public, then mark the tasks.

usage: python3 scripts/video/publish.py <work> --run <run_id> --group <key> [--wait]
       python3 scripts/video/publish.py --resume [--wait]   # only what is already parked

Order: the gate must pass -> the files are parked in storage (so a later session can finish the job) -> every parked
run is published, oldest first: long video, Shorts, each upload read back and confirmed public, tasks marked Live
with their links, ledger written, parked files removed. A task is marked only when its own Short is live.
YouTube's daily upload allowance on this connection is shared and resets at 08:00 UTC (13:30 IST). --wait holds
until just after the reset when started in the two hours before it. Exit 3 = stopped at the allowance; what is
live stays live and the rest goes up on the next run."""
import datetime, json, os, shutil, subprocess, sys, tempfile, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vlib, youtube_upload as yt
from vlib import CFG

NOTE = 'The presenter and voice in this video are AI-generated. The screens are from AI Accountant with sample data.'
WATCH = 'https://www.youtube.com/watch?v='
SHORT = 'https://www.youtube.com/shorts/'
out_key = lambda run, f: 'video/out/%s/%s' % (run, f)
stamp = lambda t: '%d:%02d' % (int(t) // 60, int(t) % 60)


def plan(W, spec):
    """Final titles, descriptions and tags for every file."""
    T = json.loads(subprocess.run(['python3', os.path.join(os.path.dirname(__file__), 'build.py'), W, 'prepare'], capture_output=True, text=True).stdout.strip().splitlines()[-1])
    y = spec['youtube']; ch = [(0 if i == 0 else st, s.get('chapter')) for i, (st, s) in enumerate(zip(T['ST'], spec['scenes'])) if s.get('chapter')]
    desc = y['description'].strip()
    if len(ch) >= 3: desc += '\n\nChapters\n' + '\n'.join('%s %s' % (stamp(t), c) for t, c in ch)
    items = [{'name': 'long', 'kind': 'long', 'title': y['title'], 'description': desc + '\n\n' + NOTE, 'tags': y['tags'], 'task_keys': spec['task_keys']}]
    for s in spec['shorts']:
        items.append({'name': 'short-' + s['key'], 'kind': 'short', 'title': s['title'], 'description': s['description'].strip(), 'tags': s['tags'], 'task_keys': s['task_keys']})
    return items


def finish(run, group, spec, items, get_file):
    led = (vlib.rows('aeo_video_runs?select=*&run_id=eq.' + run) or [{}])[0]
    done = {x['name']: x for x in (led.get('shorts') or [])}
    if led.get('long_url'): done['long'] = {'name': 'long', 'url': led['long_url']}
    save = lambda status, note=None: vlib.run_save(run_id=run, group_key=group, slug=spec['slug'], status=status, task_keys=spec['task_keys'], note=note,
                                                   long_url=(done.get('long') or {}).get('url'), shorts=[v for k, v in done.items() if k != 'long'])
    limit = False
    for it in items:
        if it['name'] in done: continue
        desc = it['description']
        if it['kind'] == 'short':
            if 'long' not in done: break
            desc += '\n\nFull walkthrough: %s\n\n%s' % (done['long']['url'], NOTE)
        try:
            vid = yt.upload(get_file(it['name'] + '.mp4'), it['title'], desc, it['tags'], get_file('thumbnail.png') if it['kind'] == 'long' else None, privacy='public')
        except yt.DailyLimit:
            limit = True; break
        done[it['name']] = {'name': it['name'], 'id': vid, 'url': (WATCH if it['kind'] == 'long' else SHORT) + vid, 'title': it['title'], 'task_keys': it['task_keys']}
        save('partial'); print('live:', it['name'], done[it['name']]['url'])
    # read every upload back: it must exist and be public
    ids = [v['id'] for v in done.values() if v.get('id')]
    st = yt.status(ids) if ids else {}
    for v in done.values():
        if v.get('id') and st.get(v['id'], {}).get('privacy') != 'public':
            save('partial', 'YouTube did not confirm %s as public' % v['name'])
            raise SystemExit('STOP: %s is not public on YouTube (%s). Tasks were not marked.' % (v['name'], st.get(v['id'])))
    # tasks: one is marked when the long video and its own Short are both live
    marked = []
    if 'long' in done:
        for it in items[1:]:
            if it['name'] not in done: continue
            for k in it['task_keys']:
                note = 'Long video:\n- %s: %s\nShort for this search:\n- %s: %s' % (items[0]['title'], done['long']['url'], it['title'], done[it['name']]['url'])
                if vlib.rpc('aeo_video_task_live', {'task_key': k, 'url': done['long']['url'], 'note': note}) == 'live': marked.append(k)
    allup = all(it['name'] in done for it in items)
    save('published' if allup else 'partial', 'all uploads confirmed public; tasks marked: %s' % (', '.join(marked) or 'none') if allup else 'stopped at the daily YouTube upload limit; run publish.py --resume')
    print('tasks marked Live:', ', '.join(marked) or 'none')
    return allup, limit, done


def record(spec, items, done, run=None):
    d = os.path.join(vlib.ROOT, 'video', spec['slug']); os.makedirs(d, exist_ok=True)
    json.dump(spec, open(d + '/spec.json', 'w'), indent=1, ensure_ascii=False)
    lines = ['# %s' % spec['youtube']['title'], '', 'Tasks: %s.' % ', '.join(spec['task_keys']), '']
    for it in items:
        lines += ['## %s' % ('Long video' if it['kind'] == 'long' else 'Short ' + it['name'][6:]), '', (done.get(it['name']) or {}).get('url', 'not uploaded yet'), '', '**' + it['title'] + '**', '', it['description'], '', 'Tags: ' + ', '.join(it['tags']), '']
    open(d + '/youtube.md', 'w').write('\n'.join(lines))
    if run:  # the same record in storage, so it survives a session that cannot push to the repository
        json.dump({'spec': spec, 'items': items, 'done': done}, open(d + '/.record.json', 'w'), ensure_ascii=False)
        vlib.store_put(d + '/.record.json', 'video/specs/%s.json' % run, 'application/json'); os.remove(d + '/.record.json')


def wait_for_reset():
    """YouTube's upload allowance is shared and resets at 08:00 UTC. In the two hours before that, wait for it."""
    now = datetime.datetime.now(datetime.timezone.utc)
    at = now.replace(hour=8, minute=3, second=0, microsecond=0)
    if at - datetime.timedelta(hours=2) <= now < at:
        print('waiting %d minutes for the YouTube upload allowance to reset (13:33 IST)' % ((at - now).seconds // 60), flush=True)
        time.sleep((at - now).seconds)


def drain():
    """Publish every parked run, oldest first. Returns True when nothing is left waiting."""
    part = vlib.rows('aeo_video_runs?select=run_id,group_key&status=eq.partial&order=created_at.asc')
    if not part: print('nothing waiting to be published'); return True
    ok, why = yt.connected()
    if not ok: raise SystemExit('STOP: the YouTube connection is not signed in for this session (treg answered: %s). Nothing was uploaded; the finished files stay parked. The owner needs to add the treg key as a network secret for treg.to.' % why)
    for r in part:
        tmp = tempfile.mkdtemp(); run = r['run_id']
        try:
            get = lambda f: vlib.store_get(out_key(run, f), os.path.join(tmp, f))
            try: pj = json.load(open(get('publish.json')))
            except SystemExit:
                vlib.run_save(run_id=run, status='failed', note='parked files are gone; could not publish'); print('could not publish', run); continue
            ok, limit, done = finish(run, r['group_key'], pj['spec'], pj['items'], get)
            record(pj['spec'], pj['items'], done, run)
            if ok:
                for it in pj['items']: vlib.store_del(out_key(run, it['name'] + '.mp4'))
                vlib.store_del(out_key(run, 'thumbnail.png')); vlib.store_del(out_key(run, 'publish.json'))
                print('PUBLISHED %s %s' % (run, done['long']['url']))
            else:
                print('STOP: YouTube daily upload limit reached during %s. Live so far: %s. The rest is parked and goes up on the next run.' % (run, ', '.join(done) or 'nothing'))
                return False
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    return True


def park(W, run, group, spec, items):
    json.dump({'spec': spec, 'items': items}, open(W + '/out/publish.json', 'w'), ensure_ascii=False)
    for f, ct in [('publish.json', 'application/json'), ('thumbnail.png', 'image/png')] + [(it['name'] + '.mp4', 'video/mp4') for it in items]:
        if os.path.exists('%s/out/%s' % (W, f)): vlib.store_put('%s/out/%s' % (W, f), out_key(run, f), ct)
    led = (vlib.rows('aeo_video_runs?select=long_url,shorts&run_id=eq.' + run) or [{}])[0]
    vlib.run_save(run_id=run, group_key=group, slug=spec['slug'], status='partial', task_keys=spec['task_keys'], note='parked, waiting to be uploaded')


def main():
    if '--resume' not in sys.argv:
        W = os.path.abspath(sys.argv[1]); run = sys.argv[sys.argv.index('--run') + 1]; group = sys.argv[sys.argv.index('--group') + 1]
        g = subprocess.run(['python3', os.path.join(os.path.dirname(__file__), 'gate.py'), W], capture_output=True, text=True)
        print(g.stdout.strip())
        if g.returncode != 0: raise SystemExit('STOP: the gate did not pass. Nothing was uploaded.')
        spec = vlib.load_spec(W)
        park(W, run, group, spec, plan(W, spec))
        print('parked', run, flush=True)
    if '--wait' in sys.argv: wait_for_reset()
    sys.exit(0 if drain() else 3)


if __name__ == '__main__':
    main()
