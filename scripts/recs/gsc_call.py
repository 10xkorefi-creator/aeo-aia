"""One Search Console query through treg. Uses the treg command where it is installed and signed in; otherwise calls
treg over HTTPS with a placeholder token, which works where the environment holds the treg credential as a network
secret for treg.to (header X-Treg-Token). Scheduled sessions have the command but no sign-in, so they take the second route."""
import json, os, shutil, subprocess, urllib.parse
SITE = 'sc-domain:aiaccountant.com'
def gsc(body):
    err = ''
    for _ in range(3):
        if shutil.which('treg') and os.path.exists(os.path.expanduser('~/.treg/config.json')):
            r = subprocess.run(['treg', 'call', 'google-search-console.performance', '--method', 'POST', '--query', 'siteUrl=' + SITE, '--data', json.dumps(body)], capture_output=True, text=True)
        else:
            r = subprocess.run(['curl', '-s', '-m', '120', '-X', 'POST', 'https://treg.to/call/google-search-console.performance?siteUrl=' + urllib.parse.quote(SITE),
                                '-H', 'X-Treg-Token: dummy', '-H', 'Content-Type: application/json', '-d', json.dumps(body)], capture_output=True, text=True)
        try:
            j = json.loads(r.stdout)
            if isinstance(j, dict) and ('rows' in j or 'responseAggregationType' in j): return j.get('rows', [])
            err = r.stdout[:300]
        except Exception: err = (r.stdout + r.stderr)[:300]
    raise SystemExit('Search Console pull failed: ' + err)
