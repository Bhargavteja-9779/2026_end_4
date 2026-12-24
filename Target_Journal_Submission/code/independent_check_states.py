"""Independent recomputation for California, the five states, the nitrate test and the visits per exceedance found. Standard library only, none of the project code.
Usage: python independent_check_states.py [EPA state export as csv or csv.gz]"""
import sys, re, csv, gzip, zipfile, math, datetime as dt, collections as C
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
RAW=Path(__file__).resolve().parent/'data/raw'
LIMIT={'PFOS':4,'PFOA':4,'PFHXS':3,'PFBS':3,'PFHXA':3,'PFPEA':3,'PFBA':5,'PFHPA':3,'PFNA':4,'6:2 FTS':5,'HFPO-DA':5,'PFPES':4,'PFDA':3}
WORDS=re.compile(r'EFF|INF|VESSEL|LEAD|\bLAG\b|GAC|\bIX|MIDP|PORT|TRAIN|COMB|TREAT|TRT|BLEND|\bRO\b|\bPRE\b|\bPOST\b|\bBED\b|%|PFAS|AFTER|TANK|PLANT')
mean=lambda a:sum(a)/len(a); num=lambda s:float(s) if re.fullmatch(r'-?\d*\.?\d+(E-?\d+)?',s or '',re.I) else None
def short(a):
    a=a.upper()
    if '6:2 FTS' in a: return '6:2 FTS'
    if a=='HFPO-DA': return a
    m=re.search(r'\((PF\w+)\)$',a); return m[1] if m and m[1] in LIMIT and a.startswith('PERFLUORO') else None
def california(n):
    z=zipfile.ZipFile(RAW/f'{n}.zip'); f=z.open(z.namelist()[0]); h=[x.strip() for x in next(f).decode('latin1').rstrip('\r\n').split('\t')]; I={k:i for i,k in enumerate(h)}; P=[]; N=[]; bad=C.Counter()
    for l in f:
        if b'PERFLUORO' not in l and b'HFPO-DA' not in l and b'NITRATE' not in l: continue
        r=[x.strip() for x in l.decode('latin1').rstrip('\r\n').split('\t')]
        if len(r)<len(h) or r[I['Sample Date']].count('-')!=2: bad[f'malformed line, {len(r)} of {len(h)} fields, '+('PFAS' if b'PERFLUORO' in l else 'nitrate')]+=1; continue
        g=lambda k:r[I[k]]; a=g('Analyte Name'); nd=g('Less Than Reporting Level')=='Y'; v=num(g('Result')); m,d,y=g('Sample Date').split('-'); day=dt.date(int(y),int(m),int(d))
        if a=='NITRATE':
            if g('Facility Type')=='WL' and not nd and v and v>0: N.append((g('PS Code'),day,v))
            continue
        s=short(a)
        if not s: bad[a]+=1; continue
        if g('Units of Measure').upper()!='NG/L': bad['unit '+g('Units of Measure')]+=1; continue
        if nd:
            rl=num(g('Reporting Level')); v=0.
            if s in('PFOS','PFOA') and rl and rl>4: continue
        if v is None or v<0: continue
        P.append((g('PS Code'),day,s,v,g('Water System Number'),g('Facility Type'),g('Sampling Point Name').upper()))
    return P,N,bad
def tables(D,unit,label,censor=True):
    cen=(lambda k,v:v if v>=LIMIT[k]-1e-9 else 0.) if censor else (lambda k,v:v)
    for t in('PFOS','PFOA'):
        L=[]
        for p,d in D.items():
            ds=sorted(x for x in d if 'PFOS' in d[x] and 'PFOA' in d[x])
            if len(ds)<2: continue
            q=C.defaultdict(list)
            for x in ds[1:]:
                if 30<=(x-ds[0]).days<=1095: q[(x.year,(x.month-1)//3)].append(cen(t,round(mean(d[x][t]),4)))
            if not q: continue
            F={k:cen(k,round(mean(v),4)) for k,v in d[ds[0]].items()}; L.append((F[t]>=4.05-1e-9,mean([mean(v) for v in q.values()])>=4.05-1e-9,F[t]>0,any(v>0 for v in F.values()),unit[p]))
        A=sum(x[0] for x in L);B=sum(x[1] for x in L); nd=[x for x in L if not x[2]]; mt=sum(x[1] for x in nd)/B; am=sum(x[1] and not x[3] for x in L)/B; rn=mt*(1-sum(x[3] for x in nd)/len(nd))
        print(f'{label} {t}: points {len(L)}, systems {len(set(x[4] for x in L))}, first {A}, not confirmed {100*sum(x[0] and not x[1] for x in L)/A:.1f}%, later {B}, missed {100*sum(x[1] and not x[0] for x in L)/B:.1f}%, any-PFAS {100*am:.1f}%, random {100*rn:.1f}%, difference {100*(am-rn):.1f}')
def rank(v):
    o=sorted(range(len(v)),key=lambda i:v[i]); r=[0.]*len(v); i=0
    while i<len(o):
        j=i
        while j+1<len(o) and v[o[j+1]]==v[o[i]]: j+=1
        for k in range(i,j+1): r[o[k]]=(i+j)/2+1
        i=j+1
    return r
def corr(a,b): x,y=mean(a),mean(b); return sum((p-x)*(q-y) for p,q in zip(a,b))/math.sqrt(sum((p-x)**2 for p in a)*sum((q-y)**2 for q in b))
def part(a,b,c): r=corr(a,b);s=corr(a,c);t=corr(b,c); return (r-s*t)/math.sqrt((1-s*s)*(1-t*t))
if __name__=='__main__':
    with ProcessPoolExecutor(3) as e: R=list(e.map(california,('SDWIS3','SDWIS4','SDWIS5')))
    D=C.defaultdict(lambda:C.defaultdict(lambda:C.defaultdict(list))); U={}; N=C.defaultdict(lambda:C.defaultdict(list)); bad=C.Counter()
    names=C.defaultdict(set)
    for P,Q,b in R:
        bad.update(b)
        for p,d,s,v,u,ty,nm in P: names[p].add((ty,bool(WORDS.search(nm))))
    ok={p for p,s in names.items() if s=={('WL',False)}}; print('points with mixed labels',sum(len(s)>1 for s in names.values()))
    for P,Q,b in R:
        for p,d,s,v,u,ty,nm in P:
            if p in ok: D[p][d][s].append(v); U[p]=u
        for p,d,v in Q:
            if p in ok: N[p][d].append(v)
    print('left out:',bad.most_common(8)); tables(D,U,'California wells')
    for t in('PFOS','PFOA'):          # nitrate test: partial rank correlation, two control variables in turn
        X=[]
        for p,d in D.items():
            S=[(x,round(mean(d[x][t]),4)) for x in sorted(d) if t in d[x]]; 
            if not S or mean([v for _,v in S])<4: continue
            S=[(x,v) for x,v in S if v>0]; nn=sorted(N.get(p,{}).items())
            def near(x):
                c=[(abs((y-x).days),y>x,mean(v)) for y,v in nn if abs((y-x).days)<=14]; return min(c)[2] if c else None
            m=[near(x) for x,_ in S]; lev=math.log(mean([v for _,v in S]))
            for (x,v),(y,w),a,b in zip(S,S[1:],m,m[1:]):
                if 30<=(y-x).days<=730 and a and b: X.append((abs(math.log(w/v)),abs(math.log(b/a)),(y-x).days,lev))
        a,b,c,d=(rank(list(z)) for z in zip(*X)); r=lambda i,j:part(i,j,c); q=(r(a,b)-r(a,d)*r(b,d))/math.sqrt((1-r(a,d)**2)*(1-r(b,d)**2)); print(f'nitrate {t}: pairs {len(X)}, rank correlation {q:.3f}')
    if len(sys.argv)>1:
        f=(gzip.open if sys.argv[1].endswith('gz') else open)(sys.argv[1],'rt',encoding='utf8'); G=C.defaultdict(lambda:C.defaultdict(lambda:C.defaultdict(list))); V={}
        for r in csv.DictReader(f):
            st=r['State'].strip(); a=r['Contaminant'].upper(); pt=r['Sample Point ID']
            if st not in('MA','NJ','VT','MI','IL') or a not in LIMIT or pt in('','MULT','-') or r['Sample Type']=='FB': continue
            v=num(r['Concentration (ng/L)']); m=re.search(r'([\d.]+(?:E-?\d+)?)\s*(UG/L)?',r['Reporting Level'],re.I)
            if v is None and r['Detected']!='No' and not r['Reporting Level'].strip().startswith('<'): bad['five states, neither concentration nor limit']+=1; continue
            if v is None:
                rl=float(m[1])*(1000 if m[2] else 1) if m else None; v=0.
                if a in('PFOS','PFOA') and rl and rl>4.0000001: continue
            try: mo,da,ye=r['Sample Date'].split('/')
            except ValueError: continue
            k=r['PWSID']+'|'+pt; G[k][dt.date(int(ye),int(mo),int(da))][a].append(v); V[k]=r['PWSID']
        print('five states left out:',bad['five states, neither concentration nor limit']); tables(G,V,'Five states')
