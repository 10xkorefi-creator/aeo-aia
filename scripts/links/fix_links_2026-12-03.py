import json,re,os,collections
items=json.load(open('items.json')); tasks=json.load(open('tasks.json'))
ids=sorted({t['webflow_item_id'] for t in tasks})
A=re.compile(r'<a\b([^>]*)>(.*?)</a>',re.S)
href=lambda attrs:(re.search(r'href="([^"]*)"',attrs) or [None,''])[1]
HOME='https://www.aiaccountant.com/'; VB='https://www.aiaccountant.com/products/vendor-bill-matching'
KEEP=('tallysolutions.com','gov.in','icai.org','microsoft.com','google.com','aiaccountant.com')
def host(h):
    m=re.match(r'https?://([^/]+)',h); return m.group(1).lower().replace('www.','') if m else ''
def is_comp(h):
    d=host(h); return bool(d) and not any(d==k or d.endswith('.'+k) or d.endswith(k) for k in KEEP)
log=collections.Counter()
def fix(slug,b):
    # 1 llms.txt
    def llms(m):
        attrs,txt=m.group(1),m.group(2)
        if 'llms.txt' not in href(attrs): return m.group(0)
        t=re.sub(r'<[^>]+>','',txt).strip(); log['llms']+=1
        if t=='Virtual Accounting': return '<a href="https://www.aiaccountant.com/accounting-bookkeeping-services">%s</a>'%txt
        if t in('up to 100 bills at a time','about 95% accuracy'): return '<a href="%s">%s</a>'%(VB,txt)
        if t.startswith('company facts, November'): return t
        if t=='AI Accountant': return '<a href="%s">AI Accountant</a>'%HOME
        new={'company summary':'home page','company fact sheet':'home page','company facts':'home page','llms.txt':'home page','aiaccountant.com/llms.txt':'aiaccountant.com'}[t]
        return '<a href="%s">%s</a>'%(HOME,new)
    b=b.replace(' (<a href="https://www.aiaccountant.com/llms.txt">llms.txt</a>).','.')
    b=re.sub(r", according to the company's <a href=\"https://www.aiaccountant.com/llms.txt\">llms.txt</a>\.",', according to the company.',b)
    b=b.replace('in its <a href="https://www.aiaccountant.com/llms.txt">company summary</a>, is','on its <a href="%s">home page</a>, is'%HOME)
    b=A.sub(llms,b)
    # 2 trulyinvoice: unlink
    def tru(m):
        if 'trulyinvoice' in href(m.group(1)): log['truly']+=1; return m.group(2)
        return m.group(0)
    b=A.sub(tru,b)
    # 3 book-a-demo
    n=len(re.findall(r'href="https://www\.aiaccountant\.com/book-a-demo/?"',b)); log['demo']+=n
    b=re.sub(r'href="https://www\.aiaccountant\.com/book-a-demo/?"','href="https://www.aiaccountant.com/free-trial"',b)
    # 4 competitor links
    spans=[(m.start(),m.end()) for m in re.finditer(r'<p\b[^>]*>(?:\s*<(?:em|strong|i)>)*\s*Sources?\b.*?</p>',b,re.S)]
    insrc=lambda pos:any(s<=pos<e for s,e in spans)
    links=[(m.start(),href(m.group(1))) for m in A.finditer(b) if is_comp(href(m.group(1)))]
    srcdom={host(h) for p,h in links if insrc(p)}
    seen_url=set(); seen_dom=set(); keep=set()
    for p,h in links:                      # sources lines first
        if insrc(p) and h not in seen_url: keep.add(p); seen_url.add(h)
    for p,h in links:
        d=host(h)
        if not insrc(p) and d not in srcdom and d not in seen_dom: keep.add(p); seen_dom.add(d)
    def comp(m):
        h=href(m.group(1))
        if not is_comp(h): return m.group(0)
        if m.start() in keep: log['comp_keep']+=1; return '<a href="%s" target="_blank" rel="nofollow noopener noreferrer">%s</a>'%(h,m.group(2))
        log['comp_unlink']+=1; return m.group(2)
    b=A.sub(comp,b)
    return b
os.makedirs('out',exist_ok=True); man=[]
txt=lambda x:re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',x))
for i in ids:
    it=items[i]; old=it['fieldData']['post-body']; new=fix(it['fieldData']['slug'],old)
    if new!=old:
        open('out/%s.html'%i,'w').write(new)
        man.append({'id':i,'slug':it['fieldData']['slug'],'draft':it['isDraft'],'chars':len(new),'textdelta':len(txt(new))-len(txt(old))})
    assert 'llms.txt' not in new and 'trulyinvoice.com' not in new, it['fieldData']['slug']
json.dump(man,open('manifest.json','w'),indent=1)
print(dict(log)); print(len(man),'posts changed; drafts',sum(m['draft'] for m in man),'total chars',sum(m['chars'] for m in man))
for m in man:
    if m['textdelta']: print(m['slug'][:50],m['textdelta'])
