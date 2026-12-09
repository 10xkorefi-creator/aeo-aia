"""Shared helpers for the video agent scripts: Supabase (rows, storage), OpenRouter, config, the run ledger.

The Supabase and OpenRouter keys are placeholders; the environment's network proxy adds the real ones.
Nothing here prints or stores a credential."""
import json, os, subprocess, sys, datetime, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CFG = json.load(open(os.path.join(ROOT, 'video', 'config.json')))
SB = 'https://qmaphtslnvvifkzmbrvh.supabase.co'
AUTH = ['-H', 'apikey: dummy', '-H', 'Authorization: Bearer dummy']
OR = 'https://openrouter.ai/api/v1'
BUCKET = CFG['storage']['bucket']


def sh(args, **kw):
    return subprocess.run(args, capture_output=True, text=True, **kw)


def curl(args, tries=3):
    out = None
    for _ in range(tries):
        out = sh(['curl', '-sS', '-m', '180'] + args)
        if out.returncode == 0:
            return out.stdout
    raise SystemExit('network call failed: ' + (out.stderr or '')[:300])


def die(msg):
    print('STOP: ' + msg)
    sys.exit(2)


# ---- Supabase rows
def rows(path):
    t = curl([SB + '/rest/v1/' + path] + AUTH)
    try:
        j = json.loads(t)
    except Exception:
        raise SystemExit('Supabase read failed: ' + t[:300])
    if isinstance(j, dict) and j.get('message'):
        raise SystemExit('Supabase read failed: ' + t[:300])
    return j


def rpc(name, p):
    t = curl(['-X', 'POST', SB + '/rest/v1/rpc/' + name] + AUTH + ['-H', 'Content-Type: application/json', '-d', json.dumps({'p': p})])
    return t.strip().strip('"')


# ---- Supabase storage (public bucket; used for the shared library and for files a vendor must fetch)
def store_url(key):
    return '%s/storage/v1/object/public/%s/%s' % (SB, BUCKET, urllib.parse.quote(key))


def store_put(local, key, ctype):
    t = curl(['-X', 'POST', '%s/storage/v1/object/%s/%s' % (SB, BUCKET, urllib.parse.quote(key))] + AUTH +
             ['-H', 'x-upsert: true', '-H', 'Content-Type: ' + ctype, '--data-binary', '@' + local])
    if '"Key"' not in t and '"Id"' not in t:
        raise SystemExit('storage upload failed for %s: %s' % (key, t[:300]))
    return store_url(key)


def store_get(key, local):
    os.makedirs(os.path.dirname(local) or '.', exist_ok=True)
    r = sh(['curl', '-sS', '-L', '-m', '300', '-o', local, '-w', '%{http_code}', store_url(key)])
    if r.stdout.strip() != '200':
        raise SystemExit('storage download failed for %s (%s)' % (key, r.stdout.strip()))
    return local


def store_del(key):
    curl(['-X', 'DELETE', '%s/storage/v1/object/%s/%s' % (SB, BUCKET, urllib.parse.quote(key))] + AUTH, tries=1)


# ---- OpenRouter
LOGIN = ('AIA_TEST_URL', 'AIA_TEST_EMAIL', 'AIA_TEST_PASSWORD')


def test_login():
    """Test-app address and login. From the environment if set there, otherwise from the private bucket
    `agent-private` (service role only; the network proxy adds the key). Returns the names still missing."""
    if not all(os.environ.get(v) for v in LOGIN):
        r = subprocess.run(['curl', '-s', '-m', '30', SB + '/storage/v1/object/agent-private/video-agent.json'] + AUTH, capture_output=True, text=True)
        try:
            for k, v in json.loads(r.stdout).items():
                if k in LOGIN and v and not os.environ.get(k): os.environ[k] = v
        except Exception:
            pass
    return [v for v in LOGIN if not os.environ.get(v)]


def key_left():
    d = json.loads(curl([OR + '/key', '-H', 'Authorization: Bearer dummy']))['data']
    return d.get('limit'), d.get('limit_remaining')


# ---- ledger and caps
def month_spend():
    first = datetime.date.today().replace(day=1).isoformat()
    return sum(float(r['spend_usd'] or 0) for r in rows('aeo_video_runs?select=spend_usd&run_date=gte.' + first))


def run_save(**p):
    return rpc('aeo_video_run_save', p)


def probe(path):
    r = sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path])
    return float(r.stdout.strip() or 0)


def load_spec(W):
    return json.load(open(os.path.join(W, 'spec.json')))
