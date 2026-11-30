#!/usr/bin/env python3
"""Google results for the pages our tasks created or changed: for every Live or Done website task, the searches its
page showed for in the last 28 days (Search Console), saved on the task as `results`. Run daily; needs the treg command."""
import json, subprocess, datetime, urllib.parse
SITE = 'sc-domain:aiaccountant.com'
BASE = 'https://qmaphtslnvvifkzmbrvh.supabase.co/rest/v1/aeo_rec_tasks'; H = ['-H', 'apikey: dummy', '-H', 'Authorization: Bearer dummy']
def norm(u):
    p = urllib.parse.urlparse(u.split('#')[0]); return (p.netloc.lower().replace('www.', '') + p.path.rstrip('/')).lower()
def gsc(body):
    for _ in range(3):
        r = subprocess.run(['treg', 'call', 'google-search-console.performance', '--method', 'POST', '--query', 'siteUrl=' + SITE, '--data', json.dumps(body)], capture_output=True, text=True)
        try: return json.loads(r.stdout).get('rows', [])
        except Exception: err = (r.stdout + r.stderr)[:300]
    raise SystemExit('Search Console pull failed: ' + err)
tasks = json.loads(subprocess.run(['curl', '-s', BASE + '?select=task_key,status,page_url,live_at,drafted_at,updated_at,body->build->>url&is_active=eq.true&status=in.(Live,Done)'] + H, capture_output=True).stdout)
tasks = [t for t in tasks if (t['page_url'] or t['url'] or '').startswith('http')]
end = datetime.date.today() - datetime.timedelta(days=1); start = end - datetime.timedelta(days=27)
win = {'startDate': str(start), 'endDate': str(end), 'dataState': 'all'}
by = {}; off = 0   # page -> query -> [clicks, impressions, position weighted by impressions]; the site answers on www and non-www, so add them up
while True:
    rows = gsc({**win, 'dimensions': ['page', 'query'], 'rowLimit': 25000, 'startRow': off})
    for r in rows:
        q = by.setdefault(norm(r['keys'][0]), {}).setdefault(r['keys'][1], [0, 0, 0.0])
        q[2] = (q[2] * q[1] + r['position'] * r['impressions']) / max(1, q[1] + r['impressions']); q[0] += r['clicks']; q[1] += r['impressions']
    if len(rows) < 25000: break
    off += 25000
tot = {}
for r in gsc({**win, 'dimensions': ['page'], 'rowLimit': 25000}):
    T = tot.setdefault(norm(r['keys'][0]), [0, 0, 0.0])
    T[2] = (T[2] * T[1] + r['position'] * r['impressions']) / max(1, T[1] + r['impressions']); T[0] += r['clicks']; T[1] += r['impressions']
n = 0
for t in tasks:
    u = t['page_url'] or t['url']; k = norm(u)
    rows = sorted(({'q': q, 'clicks': int(v[0]), 'impressions': int(v[1]), 'position': round(v[2], 1)} for q, v in by.get(k, {}).items()), key=lambda r: (-r['clicks'], -r['impressions'], r['position']))
    T = tot.get(k, [0, 0, 0.0])
    res = {'url': u, 'from': str(start), 'to': str(end), 'checked': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
           'clicks': int(T[0]), 'impressions': int(T[1]), 'position': round(T[2], 1) if T[1] else None,
           'page_one': sum(1 for r in rows if r['position'] <= 10), 'top3': sum(1 for r in rows if r['position'] <= 3), 'query_count': len(rows), 'queries': rows[:20]}
    c = subprocess.run(['curl', '-s', '-o', '/dev/null', '-w', '%{http_code}', '-X', 'PATCH', f"{BASE}?task_key=eq.{t['task_key']}"] + H + ['-H', 'Content-Type: application/json', '-d', json.dumps({'results': res})], capture_output=True, text=True).stdout
    n += c.startswith('2'); print(t['task_key'], res['impressions'], 'impressions,', res['page_one'], 'searches on page one', c)
print('saved', n, 'of', len(tasks), 'window', start, 'to', end)
