"""Independent recomputation of protocol 8, part A, and of two counts from the raw files. Standard library only; shares only word list and helpers of independent_check_states.py.
Same-day and 45-day variation by analysis date, PFOS and PFOA together, time spanned by the next four sampled quarters, and decisions from one or two of four national samples.
Usage: python independent_check_batches.py"""
import zipfile, math, datetime as dt, collections as C
from concurrent.futures import ProcessPoolExecutor
from independent_check_states import RAW, WORDS, mean, num, rank, corr
def day(s): m,d,y=s.split('-'); return dt.date(int(y),int(m),int(d))
def read(n):
    z=zipfile.ZipFile(RAW/f'{n}.zip'); f=z.open(z.namelist()[0]); h=[x.strip() for x in next(f).decode('latin1').rstrip('\r\n').split('\t')]; I={k:i for i,k in enumerate(h)}; O=[]
    for l in f:
        s='PFOS' if b'(PFOS)' in l else 'PFOA' if b'(PFOA)' in l else None
        if not s: continue
        r=[x.strip() for x in l.decode('latin1').rstrip('\r\n').split('\t')]; g=lambda k:r[I[k]]; nd=g('Less Than Reporting Level')=='Y'; v=0. if nd else num(g('Result')); rl=num(g('Reporting Level'))
        if g('Facility Type')!='WL' or WORDS.search(g('Sampling Point Name').upper()) or v is None or (nd and rl and rl>4): continue
        O.append((s,g('PS Code'),g('Water System Number'),day(g('Sample Date')),day(g('Analysis Date')),g('Sample Time'),g('Lab Name'),g('Method'),v))
    return O
def cls(a,b): return (0 if a[1]==b[1] else 1) if a[0]==b[0] else 2 if abs((a[0]-b[0]).days)<=45 and a[1]!=b[1] else None
NAME=('same day, one analysis date','same day, two analysis dates','1 to 45 days apart')
if __name__=='__main__':
    with ProcessPoolExecutor(3) as e: R=[x for y in e.map(read,('SDWIS3','SDWIS4','SDWIS5')) for x in y]
    D=C.defaultdict(lambda:C.defaultdict(list)); U={}
    for s,p,u,d,a,t,l,m,v in R: D[s,p][d].append((d,a,t,l,m,v)); U[p]=u
    lev={k:mean([round(mean([r[5] for r in q]),4) for q in d.values()]) for k,d in D.items()}
    for s in('PFOS','PFOA'):
        W=[C.defaultdict(list) for _ in range(3)]; M=C.Counter()
        for (t,p),d in D.items():
            if t!=s or lev[t,p]<4: continue
            r=[x for q in d.values() for x in q if x[5]>0]
            for i in range(len(r)):
                for j in range(i):
                    a,b=r[i],r[j]; c=cls(a,b)
                    if c is None or a[3]!=b[3] or (c<2 and a[5]==b[5]): continue
                    W[c][p].append(math.log(a[5]/b[5])**2/2); M[c]+=not a[4] or a[4]!=b[4]
        v=[mean([mean(q) for q in w.values()]) for w in W]; print(s,*[f'{n}: {sum(map(len,w.values()))} pairs, {len(w)} wells, {len({U[p] for p in w})} systems, s.d. {math.sqrt(x):.3f};' for n,w,x in zip(NAME,W,v)],f'share not explained by batches {100*(1-v[1]/v[2]):.0f}%')
        for i,(n,w) in enumerate(zip(NAME,W)):          # protocol 9: median well, large changes, concentration, methods
            z=sorted((mean(q) for q in w.values()),reverse=True); k=len(z); med=z[k//2] if k%2 else (z[k//2-1]+z[k//2])/2; big=math.log(1.3)**2/2; print('   ',n,f'median well s.d. {100*math.sqrt(med):.1f}%, changes above 30%: {100*mean([mean([x>big for x in q]) for q in w.values()]):.1f}% averaged over wells, {100*mean([x>big for q in w.values() for x in q]):.1f}% of pairs; top 5% of wells hold {100*sum(z[:max(1,round(.05*k))])/sum(z):.0f}% of the variance; two methods {100*M[i]/sum(map(len,w.values())):.0f}%')
    G=C.defaultdict(lambda:C.defaultdict(list))
    for s,p,u,d,a,t,l,m,v in R:
        if v>0 and max(lev.get(('PFOS',p),0),lev.get(('PFOA',p),0))>=4: G[p][(d,a,t,l,m)].append((s,v))
    X=[[],[],[]]
    for p,g in G.items():
        r=[(k,dict(q)) for k,q in g.items() if sorted(s for s,_ in q)==['PFOA','PFOS']]
        for i in range(len(r)):
            for j in range(i):
                (a,x),(b,y)=r[i],r[j]; c=cls(a,b)
                if c is None or a[3]!=b[3]: continue
                e=[math.log(x[s]/y[s]) for s in('PFOS','PFOA')]
                if any(e): X[c]+=[e,[-e[0],-e[1]]]
    for n,x in zip(NAME,X): print('PFOS with PFOA,',n,len(x)//2,'pairs, rank correlation',round(corr(rank([e[0] for e in x]),rank([e[1] for e in x])),3))
    for s in('PFOS','PFOA'):
        z=[]
        for (t,p),d in D.items():
            q=sorted({x.year*4+(x.month-1)//3 for x in d})
            if t==s and len(q)>=8: z.append(q[7]-q[3])
        z.sort(); print(s,'wells with eight sampled quarters',len(z),'quarters spanned by the next four: median',z[len(z)//2],'range',z[0],'to',z[-1],f'exactly four {100*z.count(4)/len(z):.0f}%')
    f=zipfile.ZipFile(RAW/'ucmr5.zip').open('UCMR5_All.txt'); h=next(f).decode('latin1').rstrip('\r\n').split('\t'); I={k:h.index(k) for k in h}; S=C.defaultdict(lambda:C.defaultdict(list))
    for l in f:
        r=l.decode('latin1').rstrip('\r\n').split('\t'); c=r[I['Contaminant']]
        if c in('PFOS','PFOA'): m,d,y=r[I['CollectionDate']].split('/'); S[c,r[I['PWSID']],r[I['FacilityID']],r[I['SamplePointID']]][dt.date(int(y),int(m),int(d))].append(0. if r[I['AnalyticalResultsSign']]=='<' else 1000*float(r[I['AnalyticalResultValue']]))
    for s in('PFOS','PFOA'):
        Z=[]
        for k,d in S.items():
            if k[0]!=s: continue
            q=sorted(d); q=[x for x in q if x==q[0] or (x-q[0]).days>=30]
            if len(q)==4: Z.append([round(mean(d[x]),6) for x in q])
        w=lambda f:round(100*mean([(f(z)>=4.05-1e-9)!=(mean(z[2:])>=4.05-1e-9) for z in Z]),1); print(s,'national points with four samples',len(Z),'wrong decisions (%) with one and two samples',w(lambda z:z[1]),w(lambda z:mean(z[:2])))
