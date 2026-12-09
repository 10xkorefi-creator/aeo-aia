#!/usr/bin/env python3
"""Preflight and task picking for the video agent.

usage: python3 scripts/video/pick.py [--group <key>] [--no-preflight]

Prints "STOP: <reason>" and exits 2 when the run must not start (no login, budget, nothing to do).
Otherwise prints one JSON object: the run id, the group, its open tasks with what Google cites today,
our own page for each keyword, the questions people ask, and the budget for this run."""
import datetime, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vlib
from vlib import CFG, rows, die

args = sys.argv[1:]
want = args[args.index('--group') + 1] if '--group' in args else None

# ---- preflight: things that must be true before anything is spent
if '--no-preflight' not in args:
    miss = vlib.test_login()
    if miss:
        die('test app login was not found in the environment or the private store (%s). Nothing was spent.' % ', '.join(miss))
    import youtube_upload
    ok, why = youtube_upload.connected()
    if not ok:
        die('the YouTube connection is not signed in for this session (treg answered: %s). Nothing was spent. The owner needs to add the treg key as a network secret for treg.to.' % why)
    limit, left = vlib.key_left()
    caps = CFG['caps']
    if left is not None and left < caps['key_floor_usd']:
        die('OpenRouter key has $%.2f left, below the floor of $%d. Nothing was spent.' % (left, caps['key_floor_usd']))
    spent = vlib.month_spend()
    if spent + caps['per_video_usd'] > caps['month_usd']:
        die('monthly cap: $%.2f spent this month of $%d. Nothing was spent.' % (spent, caps['month_usd']))
    today = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=5, minutes=30)).date().isoformat()
    made = rows('aeo_video_runs?select=run_id,status&run_date=eq.%s&status=in.(published,partial)' % today)
    if made and not want:
        die('a video was already published today (%s).' % made[0]['run_id'])
else:
    spent, left = vlib.month_spend(), None

# ---- open video tasks
tasks = {t['task_key']: t for t in rows('aeo_rec_tasks?select=task_key,title,priority,status,keyword_ids,prompt_keys,body,score&channel=eq.YouTube&is_active=eq.true')}
opened = {k for k, t in tasks.items() if t['status'] == 'To do'}
groups = json.load(open(os.path.join(vlib.ROOT, 'video', 'groups.json')))['groups']
listed = {k for g in groups for k in g['tasks']}
ran = {r['group_key'] for r in rows('aeo_video_runs?select=group_key,status&status=in.(published,partial,skipped)')}
rank = {'High': 0, 'Medium': 1, 'Low': 2}
# tasks the list does not know yet (new ones from the daily refresh) become one-task groups, most important first
extra = sorted(opened - listed, key=lambda k: (rank.get(tasks[k]['priority'], 3), -(tasks[k]['score'] or 0)))
groups += [{'key': k.lower(), 'topic': re.sub(r'^YouTube video for ', '', tasks[k]['title']).strip('“”"'), 'tasks': [k]} for k in extra]

pick, held = None, []
for g in groups:
    if want and g['key'] != want: continue
    if g.get('hold'): held.append(g['key']); continue
    if g.get('done') and not want: continue
    if g['key'] in ran and not want: continue
    todo = [k for k in g['tasks'] if k in opened]
    if todo or want:
        pick = dict(g, tasks=todo or [k for k in g['tasks'] if k in tasks]); break
if not pick:
    die('no open video task to work on. Groups on hold: %s.' % (', '.join(held) or 'none'))

# ---- what the script writer needs
kw_ids = sorted({i for k in pick['tasks'] for i in (tasks[k]['keyword_ids'] or [])})
pr_keys = sorted({i for k in pick['tasks'] for i in (tasks[k]['prompt_keys'] or [])})
kws = {r['keyword_id']: r for r in rows('aeo_keywords?select=keyword_id,keyword,ahrefs_volume_in&keyword_id=in.(%s)' % ','.join(kw_ids))} if kw_ids else {}
prompts = {r['prompt_key']: r['prompt_text'] for r in rows('aeo_prompts?select=prompt_key,prompt_text&prompt_key=in.(%s)' % ','.join(pr_keys))} if pr_keys else {}
pages = {}
if kw_ids:
    for r in rows('aeo_rec_tasks?select=keyword_ids,page_url,status&channel=eq.Website&page_url=not.is.null&status=in.(Live,Done)'):
        for i in r['keyword_ids'] or []:
            if i in kw_ids: pages.setdefault(i, r['page_url'])
out_tasks = []
for k in pick['tasks']:
    t = tasks[k]; b = t['body'] or {}
    out_tasks.append({
        'task_key': k, 'priority': t['priority'],
        'search': [kws[i]['keyword'] for i in t['keyword_ids'] or [] if i in kws] or [prompts.get(i) for i in t['prompt_keys'] or [] if prompts.get(i)],
        'monthly_searches_india': max([kws[i]['ahrefs_volume_in'] or 0 for i in t['keyword_ids'] or [] if i in kws] or [0]),
        'our_page': next((pages[i] for i in t['keyword_ids'] or [] if i in pages), None),
        'cited_videos': [{'title': m.get('title'), 'url': m.get('url'), 'note': m.get('note')} for m in (b.get('model') or [])][:3],
        'today': b.get('today'),
    })
slug = re.sub(r'[^a-z0-9]+', '-', pick['key'].lower()).strip('-')
day = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=5, minutes=30)).strftime('%Y%m%d')
print(json.dumps({
    'run_id': 'V%s-%s' % (day, slug), 'group': pick['key'], 'slug': slug, 'topic': pick['topic'], 'tasks': out_tasks,
    'budget': {'per_video_usd': CFG['caps']['per_video_usd'], 'month_spent_usd': round(spent, 2), 'month_cap_usd': CFG['caps']['month_usd'], 'key_left_usd': left,
               'max_narration_sec': CFG['caps']['max_narration_sec'], 'max_narration_words': int(CFG['caps']['max_narration_sec'] * CFG['words_per_sec'])},
    'length_sec': CFG['length_sec'], 'shorts_per_video': CFG['shorts_per_video'], 'closing_scene': CFG['closing_scene'], 'voice': CFG['voice'],
}, indent=1, ensure_ascii=False))
