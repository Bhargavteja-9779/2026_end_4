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
    print(t,'points',N,'systems',len(u),'first over',A,'unconfirmed',round(100*sum(p[0] and not p[1] for p in P)/A,1),'later over',B,'missed',round(100*sum(p[1] and not p[0] for p in P)/B,1),'same decision',round(100*sum(p[0]==p[1] for p in P)/N,1),'never over',round(100*sum(not p[0] and not p[1] for p in P)/N,1),'any PFAS workload',round(100*sum(p[3] for p in P)/N,1),'misses',round(100*sum(p[1] and not p[3] for p in P)/B,1),'random',round(100*mt/B*(1-ex/len(nd)),1))
run('PFOS'); run('PFOA')
def both():
    """Entry points with a later result for both compounds; a detection in the first sample of either compound counts (Table 2, national rows)."""
    R=[]
    for k,D in S.items():
        q={}
        for t in ('PFOS','PFOA'):
            ds=sorted(d for d in D if t in D[d]); L=[round(mean(D[d][t]),6) for d in ds[1:] if (d-ds[0]).days>=30]
            if L: x=round(mean(D[ds[0]][t]),6); q[t]=(x,L,round(mean(L),6)>=4.05,any(max(v)>0 for v in D[ds[0]].values()))
        if len(q)==2: R.append(q)
    ov=[max(q[t][0] for t in q)>=4.05 for q in R]; ba=[max(q[t][0] for t in q)>0 for q in R]; an=[any(q[t][3] for t in q) for q in R]; add=(sum(an)-sum(ba))/(len(R)-sum(ba)); w=lambda f:round(100*sum(f)/len(R),1)
    print('both compounds: points',len(R),'followed up, above limit',w(ov),'detected',w(ba),'any PFAS',w(an))
    for t in ('PFOS','PFOA'):
        D=[q[t][2] for q in R]; m=lambda f:100*sum(d and not g for d,g in zip(D,f))/sum(D); print(' ',t,'misses: above limit',round(m(ov),1),'detected',round(m(ba),1),'plus random',round(m(ba)*(1-add),1),'any PFAS',round(m(an),1))
        for n,c in (('one later sample',lambda v:v==1),('two or more',lambda v:v>1)): U=[q[t][1] for q in R if q[t][0]>=4.05 and not q[t][2] and c(len(q[t][1]))]; print('    unconfirmed,',n,len(U),'with no later reportable result',round(100*sum(max(v)==0 for v in U)/len(U),1))
both()
def two(t):
    """Sites with four samples: decision from the second sample, or from the mean of the first two, against the mean of the last two."""
    R=[]
    for D in S.values():
        ds=sorted(d for d in D if t in D[d]); ds=ds[:1]+[d for d in ds[1:] if (d-ds[0]).days>=30]
        if len(ds)==4: v=[mean(D[d][t]) for d in ds]; R.append((round(v[1],6)>=4.05,round((v[0]+v[1])/2,6)>=4.05,round((v[2]+v[3])/2,6)>=4.05))
    for i,n in ((0,'one sample'),(1,'mean of two')): print(t,'four samples, sites',len(R),n,'not confirmed',round(100*sum(r[i] and not r[2] for r in R)/sum(r[i] for r in R),1),'missed',round(100*sum(r[2] and not r[i] for r in R)/sum(r[2] for r in R),1))
two('PFOS'); two('PFOA')
def dated(end=dt.date(2025,12,31)):
    """Main shares without collection dates after December 2025, the end of sampling given by EPA (stage x16)."""
    P={p.upper() for p in ('PFOS','PFOA','PFHxS','PFBS','PFHxA','PFPeA','PFBA','PFHpA','PFNA','6:2 FTS','HFPO-DA','PFPeS','PFDA')}; e=[(k,d) for k,D in S.items() for d,v in D.items() if P&{c.upper() for c in v}]; l=[k for k,d in e if d>end]; print('sampling events with any of the 13 PFAS',len(e),'after',end,len(l),'at sites',len(set(l)))
    for k in list(S): S[k]={d:v for d,v in S[k].items() if d<=end}
    run('PFOS'); run('PFOA')
dated()
