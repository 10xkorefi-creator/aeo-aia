"""Build the lead sheet the PhantomBuster "LinkedIn Outreach" Phantom reads: one row per person.
Columns are filled into the locked message templates (see docs/agents/outreach-agent.md).
Left out: "Likely" matches, the three poor targets, and anyone who has replied (a person handles them from there).
Priority (owner, 8 Dec 2026): for now only sites with Domain Rating 50 or more get a NEW connection request. People already past
"Message drafted" stay in the sheet whatever their site's rating, so a sequence that has started is not cut off. Rows are ordered by rating, highest first."""
import json,subprocess,re,csv,sys,collections
MIN_DR=50   # contact.dr is the Ahrefs Domain Rating of the site
SKIP_SITES={'trulyinvoice.com','finifi.io','credfloat.in','rankite.com'}  # rankite.com: owner handles it by hand (2 Dec 2026)
d=json.loads(subprocess.run(['curl','-s','https://qmaphtslnvvifkzmbrvh.supabase.co/rest/v1/aeo_rec_tasks?select=task_key,sort,contact&kind=eq.Outreach&order=sort','-H','apikey: dummy','-H','Authorization: Bearer dummy'],capture_output=True).stdout)
by=collections.OrderedDict()
for x in d:
    c=x.get('contact') or {}
    if c.get('linkedin_url'): by.setdefault(c['linkedin_url'],[]).append(x)
rows=[];skipped=[]
for url,ts in by.items():
    c=ts[0]['contact']
    if (c.get('linkedin_confidence') or '').startswith('Likely') or c.get('site') in SKIP_SITES or c.get('li_stage') in ('Left out','Replied','Listed','Declined') or c.get('discarded'):
        skipped.append((c.get('site'),c.get('linkedin_confidence'))); continue
    if (c.get('li_stage') or 'Message drafted')=='Message drafted' and float(c.get('dr') or 0)<MIN_DR:
        skipped.append((c.get('site'),f"held: Domain Rating {c.get('dr')} is under {MIN_DR}")); continue
    lines=c['li_message'].split('\n'); intro=lines[2]; listy='a spot on your list' in c['li_message']
    rows.append(dict(profileUrl=url,greetName=re.match(r'Hi (.+),$',lines[0]).group(1),introLine=intro,
        askLine='a spot on your list' if listy else 'a mention in it', pieceWord='entry' if listy else 'paragraph',
        articleTitle=re.search(r'about "(.+)", in case',c['li_followup']).group(1),site=c.get('site'),dr=float(c.get('dr') or 0),taskKeys=' '.join(t['task_key'] for t in ts)))
rows.sort(key=lambda r:-r['dr'])
for r in rows: del r['dr']
w=csv.DictWriter(open(sys.argv[1],'w',newline=''),fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(len(rows),'rows; skipped',len(skipped)); [print('  skip',s) for s in skipped]
