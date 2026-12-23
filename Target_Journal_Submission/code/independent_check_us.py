"""Independent recomputation of the main US numbers from the raw EPA file. Uses only the standard library and none of the project code."""
from pathlib import Path
RAW=Path(__file__).resolve().parent/'data/raw'
import zipfile,datetime as dt,collections as C
z=zipfile.ZipFile(RAW/'ucmr5.zip'); f=z.open('UCMR5_All.txt'); h=next(f).decode('latin1').rstrip('\r\n').split('\t'); I={k:h.index(k) for k in h}
S=C.defaultdict(lambda:C.defaultdict(lambda:C.defaultdict(list))); n=0; sysn=set()
for l in f:
    r=l.decode('latin1').rstrip('\r\n').split('\t'); n+=1; sysn.add(r[I['PWSID']]); c=r[I['Contaminant']]
    if c.lower()=='lithium': continue
    m,d,y=r[I['CollectionDate']].split('/'); v=0. if r[I['AnalyticalResultsSign']]=='<' else float(r[I['AnalyticalResultValue']])*1000
    S[(r[I['PWSID']],r[I['FacilityID']],r[I['SamplePointID']])][dt.date(int(y),int(m),int(d))][c].append(v)
print('rows',n,'systems',len(sysn)); mean=lambda a:sum(a)/len(a)
def run(t,quick=[]):
    N=over=lat=unc=mis=anyf=anym=0; tgt=rn=0; u=set(); o=None
    P=[]
    for k,D in S.items():
        ds=sorted(d for d in D if t in D[d])
        if not ds: continue
        i=ds[0]; L=[mean(D[d][t]) for d in ds[1:] if (d-i).days>=30]
        if not L: continue
        a=round(mean(D[i][t]),6)>=4.05; b=round(mean(L),6)>=4.05; td=mean(D[i][t])>0; an=any(max(v)>0 for v in D[i].values()); P.append((a,b,td,an)); u.add(k[0])
    N=len(P); A=sum(p[0] for p in P); B=sum(p[1] for p in P); nd=[p for p in P if not p[2]]; ex=sum(p[3] for p in nd); mt=sum(p[1] and not p[2] for p in P)
    print(t,'points',N,'systems',len(u),'first over',A,'unconfirmed',round(100*sum(p[0] and not p[1] for p in P)/A,1),'later over',B,'missed',round(100*sum(p[1] and not p[0] for p in P)/B,1),'any PFAS workload',round(100*sum(p[3] for p in P)/N,1),'misses',round(100*sum(p[1] and not p[3] for p in P)/B,1),'random',round(100*mt/B*(1-ex/len(nd)),1))
run('PFOS'); run('PFOA')
