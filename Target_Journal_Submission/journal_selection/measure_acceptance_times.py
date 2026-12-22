"""Received->accepted medians from Crossref assertions (Springer Nature) and PubMed history (OUP etc)."""
import json,urllib.request,urllib.parse,statistics as st,re,sys
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor
def get(u):
    try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script/1.0'}),timeout=20).read()
    except Exception as e: return None
def pd(s):
    for f in('%d %B %Y','%Y-%m-%d','%d %b %Y'):
        try: return datetime.strptime(s.strip(),f)
        except: pass
def summ(n,d,src):
    d=[x for x in d if x is not None and 0<=x<1500]
    if len(d)<10: return f'{n:52s} {src} n={len(d)} insufficient'
    q=st.quantiles(d,n=4); return f'{n:52s} {src} n={len(d):3d} median={st.median(d):5.0f} IQR={q[0]:.0f}-{q[2]:.0f} share<=72d={sum(x<=72 for x in d)/len(d):.2f}'
def cr(a):
    n,i=a; b=get(f'https://api.crossref.org/journals/{i}/works?filter=from-pub-date:2026-01-01,type:journal-article&rows=200&sort=published&order=desc&select=DOI,assertion')
    if not b: return n+' crossref fetch failed'
    out=[]
    for w in json.loads(b)['message']['items']:
        d={}
        for x in w.get('assertion',[]):
            l=(x.get('label') or '').lower(); v=pd(str(x.get('value','')))
            if v and l in('received','accepted'): d[l]=v
        if len(d)==2: out.append((d['accepted']-d['received']).days)
    return summ(n,out,'crossref')
def pm(a):
    n,i=a; b=get('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&retmax=150&term='+urllib.parse.quote(f'{i}[IS] AND 2026[dp]'))
    if not b: return n+' pubmed failed'
    ids=json.loads(b)['esearchresult']['idlist']
    if not ids: return n+' pubmed none'
    x=(get('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id='+','.join(ids)) or b'').decode()
    out=[]
    for art in x.split('<PubmedArticle>')[1:]:
        d={}
        for k in('received','accepted'):
            m=re.search(rf'PubStatus="{k}">\s*<Year>(\d+)</Year>\s*<Month>(\d+)</Month>\s*<Day>(\d+)</Day>',art)
            if m: d[k]=datetime(*map(int,m.groups()))
        if len(d)==2: out.append((d['accepted']-d['received']).days)
    return summ(n,out,'pubmed  ')
CR={'Journal of Big Data':'2196-1115','Artificial Intelligence Review':'1573-7462','Complex & Intelligent Systems':'2198-6053','Applied Intelligence':'1573-7497','Int J Machine Learning & Cybernetics':'1868-808X','Machine Learning':'1573-0565','Knowledge and Information Systems':'0219-3116','Stoch Env Res Risk Assess':'1436-3259','Water Resources Management':'1573-1650','Earth Science Informatics':'1865-0481','Engineering with Computers':'1435-5663','Financial Innovation':'2199-4730','J King Saud Univ CIS':'2213-1248','Neural Computing & Applications':'1433-3058','npj Climate and Atmospheric Science':'2397-3722','Scientific Data':'2052-4463','Cluster Computing':'1573-7543','J Supercomputing':'1573-0484','Archives Comput Methods Eng':'1886-1784','EPJ Data Science':'2193-1127'}
PM={'GigaScience (OUP)':'2047-217X','PNAS Nexus (OUP)':'2752-6542','National Science Review (OUP)':'2053-714X','JAMIA (OUP)':'1527-974X','Patterns (Cell)':'2666-3899','Water Research (Elsevier)':'1879-2448','ISA Transactions (Elsevier)':'1879-2022','Neural Networks (Elsevier)':'1879-2782','J Environ Management (Elsevier)':'1095-8630','Sci Total Environ (Elsevier)':'1879-1026'}
with ThreadPoolExecutor(5) as e:
    for r in e.map(cr,CR.items()): print(r,flush=True)
with ThreadPoolExecutor(2) as e:
    for r in e.map(pm,PM.items()): print(r,flush=True)
