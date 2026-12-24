"""Independent recomputation of the main results of protocol 10: PFAS measured in first samples, the trigger comparison on points with all PFAS measured and with weights, and shares not confirmed at the national mix of concentrations.
Standard library only; shares only the file readers of the other checks. The weights are simpler than in the paper (one weight per year and class of first result, no model), so weighted values are close but not equal.
Usage: python independent_check_coverage.py"""
import zipfile, bisect, datetime as dt, collections as C
from concurrent.futures import ProcessPoolExecutor
from independent_check_states import california, WORDS, LIMIT, RAW, mean
from independent_check_france import year, MRL
FR={'a':'PFHXS','b':'PFBS','c':'PFHXA','d':'PFPEA','e':'PFBA','f':'PFHPA','g':'PFNA','h':'PFPES','i':'PFDA'}; UC={'PFHxS':'PFHXS','PFHxA':'PFHXA','PFPeA':'PFPEA','PFHpA':'PFHPA','PFPeS':'PFPES'}; NEW=('PFBA','PFPEA','PFPES','6:2 FTS'); T=('PFOS','PFOA')
def trigger(f): g=lambda k:f.get(k,0.); return any(g(k)>=2-1e-9 for k in T) or any(g(k)>=5-1e-9 for k in('PFHXS','PFNA','HFPO-DA')) or (g('HFPO-DA')+g('PFHXS')+g('PFNA'))/10+g('PFBS')/2000>=.5-1e-9
def table(D,last):
    """Per point: first sample, later means as reported and at UCMR 5 limits (None without a later sample)."""
    O=[]
    for p,d in D.items():
        ds=sorted(x for x in d if 'PFOS' in d[x] and 'PFOA' in d[x])
        if not ds or (last-ds[0]).days<30: continue
        q={(t,c):C.defaultdict(list) for t in T for c in(0,1)}
        for x in ds[1:]:
            if 30<=(x-ds[0]).days<=1095:
                for t in T: v=round(mean(d[x][t]),4); k=(x.year,(x.month-1)//3); q[t,0][k].append(v); q[t,1][k].append(v if v>=LIMIT[t]-1e-9 else 0.)
        O.append((ds[0],{k:round(mean(v),4) for k,v in d[ds[0]].items()},{k:mean([mean(v) for v in z.values()]) for k,z in q.items()} if q['PFOS',0] else None))
    return O
def rules(L,w=None):
    w=w or [1.]*len(L); O=[]
    for t in(*T,'either'):
        R=[(trigger(f),trigger(f) or any(v>0 for v in f.values()),any(v>=LIMIT[k]-1e-9 for k,v in f.items()),any(l[a,0]>=4.05-1e-9 for a in(T if t=='either' else (t,))),x) for (_,f,l),x in zip(L,w)]
        n=sum(r[4] for r in R if r[3]); m=lambda i:sum(r[4] for r in R if r[3] and not r[i])/n; nt=[r for r in R if not r[0]]; rn=m(0)*(1-sum(r[4] for r in nt if r[1])/sum(r[4] for r in nt)); O.append(f'{t}: later {sum(r[3] for r in R)}, trigger misses {100*m(0):.1f}%, any PFAS at UCMR 5 limits minus trigger {100*(m(2)-m(0)):.1f}, trigger or any PFAS minus random {100*(m(1)-rn):.2f}, found {sum(r[3] and r[1] and not r[0] for r in R)} in {sum(r[1] and not r[0] for r in R)}')
    return '\n    '.join(O)
def weights(P):
    """One over the share sampled again among points of the same year and class of first result."""
    c=lambda f:(max(bisect.bisect_right((1e-9,2-1e-9,4.05-1e-9),f[t]) for t in T),any(v>0 for k,v in f.items() if k not in T)); k=[(d.year,c(f)) for d,f,_ in P]; n=C.Counter(k); r=C.Counter(a for a,p in zip(k,P) if p[2]); return [n[a]/r[a] for a,p in zip(k,P) if p[2]]
def national():
    z=zipfile.ZipFile(RAW/'ucmr5.zip'); f=z.open('UCMR5_All.txt'); h=next(f).decode('latin1').rstrip('\r\n').split('\t'); I={k:h.index(k) for k in h}; S=C.defaultdict(lambda:C.defaultdict(list)); O={t:[] for t in T}
    for l in f:
        r=l.decode('latin1').rstrip('\r\n').split('\t')
        if r[I['Contaminant']] in T: m,d,y=r[I['CollectionDate']].split('/'); S[r[I['PWSID']],r[I['FacilityID']],r[I['SamplePointID']],r[I['Contaminant']]][dt.date(int(y),int(m),int(d))].append(0. if r[I['AnalyticalResultsSign']]=='<' else float(r[I['AnalyticalResultValue']])*1000)
    for k,D in S.items():
        ds=sorted(D); L=[mean(D[x]) for x in ds[1:] if (x-ds[0]).days>=30]
        if L: O[k[3]].append((round(mean(D[ds[0]]),6),round(mean(L),6)))
    return O
def bands(P):
    b={i:[0,0] for i in range(5)}
    for x,y in P:
        if x>=4.05-1e-9: i=bisect.bisect_right((5,6,8,12),x); b[i][0]+=1; b[i][1]+=y<4.05-1e-9
    return b
if __name__=='__main__':
    with ProcessPoolExecutor(3) as e: R=list(e.map(california,('SDWIS3','SDWIS4','SDWIS5'))); Y=list(e.map(year,range(2021,2027)))
    nm=C.defaultdict(set); D={g:C.defaultdict(lambda:C.defaultdict(lambda:C.defaultdict(list))) for g in('California','France')}
    for P,_,_ in R:
        for p,d,s,v,u,ty,n in P: nm[p].add((ty,bool(WORDS.search(n))))
    last=max(d for P,_,_ in R for p,d,*_ in P if nm[p]=={('WL',False)})
    for P,_,_ in R:
        for p,d,s,v,*_ in P:
            if nm[p]=={('WL',False)}: D['California'][p][d][s].append(v)
    for O in Y:
        for p,d,v in O.values():
            for k,x in v.items():
                if k!='sum': D['France'][p][dt.date.fromisoformat(d)][FR.get(k,k)]+=x
    N=national(); W={'California':(last,13),'France':(max(d for v in D['France'].values() for d in v),11)}
    for g,(last,k) in W.items():
        P=table(D[g],last); L=[p for p in P if p[2]]; F=[p for p in L if len(p[1])==k]; print(g,'points',len(L),'all PFAS measured',len(F),'four or more of 13 missing (%)',round(100*sum(len(p[1])<=9 for p in L)/len(L),1)); print('  all points\n   ',rules(L)); print('  all PFAS measured\n   ',rules(F)); print('  weighted by year and class of first result\n   ',rules(L,weights(P)))
        if g=='California': print('  all PFAS measured, four ignored\n   ',rules([(d,{a:v for a,v in f.items() if a not in NEW},l) for d,f,l in F]))
        for t in T: a=bands(N[t]); b=bands([(p[1][t] if p[1][t]>=4-1e-9 else 0.,p[2][t,1]) for p in L]); n=sum(v[0] for v in a.values()); m=sum(v[0] for v in b.values()); print(f'  {t} not confirmed: national {100*sum(v[1] for v in a.values())/n:.1f}%, {g} {100*sum(v[1] for v in b.values())/m:.1f}%, at the national mix {100*sum(a[i][0]/n*b[i][1]/b[i][0] for i in a):.1f}%; first exceedances of 12 ng/L or more: national {100*a[4][0]/n:.0f}%, {g} {100*b[4][0]/m:.0f}%')
