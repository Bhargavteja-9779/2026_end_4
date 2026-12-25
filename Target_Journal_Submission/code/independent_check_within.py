"""Independent recomputation of the main results of protocol 11: gain of the any-PFAS rule within systems (national and California), outcomes with values below 4 ng/L as zero, how far unconfirmed results fell, and the time between samples.
Standard library only; shares only the file reader of independent_check_states.py. Point estimates, no intervals.
Usage: python independent_check_within.py"""
import zipfile, statistics as st, datetime as dt, collections as C
from concurrent.futures import ProcessPoolExecutor
from independent_check_states import california, WORDS, LIMIT, RAW, mean
T=('PFOS','PFOA')
def report(name,L):
    """L: one entry per site: system, PFOS or PFOA detected, another PFAS detected, later exceedance of PFOS, of PFOA."""
    S=C.defaultdict(list); [S[r[0]].append(r) for r in L]; print(name,'sites',len(L),'systems',len(S))
    for j,t in enumerate((*T,'either')):
        ex=lambda r:(r[3] or r[4]) if j==2 else r[3+j]; tot=sum(ex(r) for r in L); found=same=nm=fm=em=xm=0.; free=[r for r in L if not r[1]]; every=sum(r[2] for r in free)*sum(ex(r) for r in free)/len(free)
        for q in S.values():
            u=[r for r in q if not r[1]]; f=sum(r[2] for r in u); e=sum(ex(r) for r in u); k=sum(r[2] and ex(r) for r in u); x=f*e/len(u) if u else 0.; found+=k; same+=x
            if u and 0<f<len(u): nm+=1; fm+=f; em+=k; xm+=x
        print(f'  {t}: whole gain {100*(found-every)/tot:.1f} points, within systems {100*(found-same)/tot:.1f}; systems with both kinds of sites {nm:.0f}: found {em:.0f}, expected {xm:.1f}, visits per find {fm/em:.1f} against {fm/xm:.1f}')
def national():
    z=zipfile.ZipFile(RAW/'ucmr5.zip'); f=z.open('UCMR5_All.txt'); h=next(f).decode('latin1').rstrip('\r\n').split('\t'); I={k:h.index(k) for k in h}; D=C.defaultdict(lambda:C.defaultdict(lambda:C.defaultdict(list))); W={}
    for l in f:
        r=l.decode('latin1').rstrip('\r\n').split('\t'); c=r[I['Contaminant']]
        if c.upper() not in LIMIT: continue
        m,d,y=r[I['CollectionDate']].split('/'); k=(r[I['PWSID']],r[I['FacilityID']],r[I['SamplePointID']]); W[k]=r[I['FacilityWaterType']]; D[k][dt.date(int(y),int(m),int(d))][c.upper()].append(0. if r[I['AnalyticalResultsSign']]=='<' else float(r[I['AnalyticalResultValue']])*1000)
    L=[]; G=C.defaultdict(list); Y={t:C.Counter() for t in T}
    for k,d in D.items():
        o={}; other=False; det=False
        for t in T:
            ds=sorted(x for x in d if t in d[x]); la=[x for x in ds[1:] if (x-ds[0]).days>=30]
            if not la: continue
            a=mean(d[ds[0]][t]); b=round(mean([mean(d[x][t]) for x in la]),6)>=4.05-1e-9; o[t]=b; det|=a>0; other|=any(mean(v)>0 for p,v in d[ds[0]].items() if p not in T); up=round(a,6)>=4.05-1e-9
            if up: G[t,W[k]].append(mean([(x-ds[0]).days for x in la]))
            if len(la)==1: Y[t]['contradicted']+=up and not b; Y[t]['missed']+=b and not up; Y[t]['above 12']+=a>12; Y[t]['above 12, later below']+=a>12 and not b
        if len(o)==2: L.append((k[0],det,other,o['PFOS'],o['PFOA']))
    report('National',L)
    for t in T: print(f'  {t}: median days to later samples, groundwater {st.median(G[t,"GW"]):.0f}, surface water {st.median(G[t,"SW"]):.0f}; one later sample: {dict(Y[t])}')
if __name__=='__main__':
    national()
    with ProcessPoolExecutor(3) as e: R=list(e.map(california,('SDWIS3','SDWIS4','SDWIS5')))
    nm=C.defaultdict(set); D=C.defaultdict(lambda:C.defaultdict(lambda:C.defaultdict(list))); U={}
    for P,_,_ in R:
        for p,d,s,v,u,ty,n in P: nm[p].add((ty,bool(WORDS.search(n))))
    for P,_,_ in R:
        for p,d,s,v,u,*_ in P:
            if nm[p]=={('WL',False)}: D[p][d][s].append(v); U[p]=u
    L=[]; Z=[]; fall={t:[] for t in T}; four={t:[] for t in T}
    for p,d in D.items():
        ds=sorted(x for x in d if 'PFOS' in d[x] and 'PFOA' in d[x])
        if not ds: continue
        f={k:round(mean(v),4) for k,v in d[ds[0]].items()}; g=lambda k:f.get(k,0.); q={(t,z):C.defaultdict(list) for t in T for z in(0,1)}; k0=ds[0].year*4+(ds[0].month-1)//3; Q={t:C.defaultdict(list) for t in T}
        for x in d:
            for t in T:
                if t not in d[x] or (x-ds[0]).days<30: continue
                Q[t][x.year*4+(x.month-1)//3-k0].append(mean([v if v>=4 else 0. for v in d[x][t]])); v=round(mean(d[x][t]),4)
                if (x-ds[0]).days<=1095 and x in ds:
                    for z in(0,1): q[t,z][x.year,(x.month-1)//3].append(v if not z or v>=4 else 0.)
        for t in T:
            if all(i in Q[t] for i in(1,2,3,4)): four[t].append((f[t]>=4.05-1e-9,mean([mean(Q[t][i]) for i in(1,2,3,4)])>=4.05-1e-9))
        if not q['PFOS',0]: continue
        m={k:mean([mean(v) for v in w.values()]) for k,w in q.items()}; tr=g('PFOS')>=2 or g('PFOA')>=2 or any(g(k)>=5 for k in('PFHXS','PFNA','HFPO-DA')) or (g('HFPO-DA')+g('PFHXS')+g('PFNA'))/10+g('PFBS')/2000>=.5-1e-9; hit={k for k,v in f.items() if v>=LIMIT[k]-1e-9}
        L.append((U[p],bool(hit&set(T)),bool(hit-set(T)),m['PFOS',0]>=4.05-1e-9,m['PFOA',0]>=4.05-1e-9)); Z.append((tr,bool(hit),m['PFOS',1]>=4.05-1e-9,m['PFOA',1]>=4.05-1e-9))
        for t in T:
            if f[t]>=4.05-1e-9 and m[t,1]<4.05-1e-9: fall[t].append(m[t,0]>=2-1e-9)
    report('California wells',L)
    for j,t in enumerate(T,2):
        n=sum(z[j] for z in Z); a,b=(sum(z[j] and not z[i] for z in Z) for i in(0,1)); w=four[t]; x=sum(i for i,_ in w); y=sum(i for _,i in w); print(f'  {t}, below 4 ng/L as zero: later {n}, missed by the trigger {a} ({100*a/n:.1f}%), by the any-PFAS rule {b} ({100*b/n:.1f}%); next four quarters: wells {len(w)}, not confirmed {100*sum(i and not k for i,k in w)/x:.1f}%, missed {100*sum(k and not i for i,k in w)/y:.1f}%; all later samples: not confirmed with a later mean, as reported, of at least 2 ng/L {sum(fall[t])} of {len(fall[t])}')
