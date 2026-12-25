"""Independent recomputation of the French numbers from the raw ministry files. Uses only the standard library and none of the project code."""
from pathlib import Path
import zipfile,csv,io,os,re,datetime as dt,collections as C,sys
from concurrent.futures import ProcessPoolExecutor
D=str(Path(__file__).resolve().parent/'data/raw/dis-%d.zip')
K={'6561':'PFOS','5347':'PFOA','6830':'a','6025':'b','5978':'c','5979':'d','5980':'e','5977':'f','6508':'g','8738':'h','6509':'i','8847':'sum'}; MRL={'PFOS':4,'PFOA':4,'a':3,'b':3,'c':3,'d':3,'e':5,'f':3,'g':4,'h':4,'i':3}
def year(y):
    z=zipfile.ZipFile(D%y); N=z.namelist(); R=C.defaultdict(lambda:C.defaultdict(list))
    f=z.open([x for x in N if 'RESULT' in x][0]); h=next(f).decode().strip().split(','); i=[h.index(k) for k in('referenceprel','cdparametre','rqana','cdunitereference')]; codes=[('"%s"'%k).encode() for k in K]
    for l in f:
        if b'FLUORO' not in l and b'PFAS' not in l: continue
        r=next(csv.reader([l.decode('utf8','replace')])); k=K.get(r[i[1]])
        if not k or r[i[3]]!='133': continue
        s=r[i[2]].strip().replace(',','.'); m=re.fullmatch(r'(<?)\s*(\d*\.?\d+)',s)
        if k=='sum' and s in('<SEUIL','N.D.'): R[r[i[0]]][k].append(0.); continue          # below the threshold: zero (protocol 9)
        if not m: continue
        v=float(m[2])*1000
        if m[1]:
            if k in('PFOS','PFOA') and v>4.0000001: continue
            v=0.
        R[r[i[0]]][k].append(v)
    O={}
    for r in csv.DictReader(io.TextIOWrapper(z.open([x for x in N if 'PLV' in x][0]),'utf8',errors='replace')):
        q=r['referenceprel']
        if q in R and q not in O: O[q]=(r['cdreseauamont'] or 'N'+r['cdreseau'],r['dateprel'],{k:v for k,v in R[q].items()})
    return O
if __name__=='__main__':
    P=C.defaultdict(lambda:C.defaultdict(lambda:C.defaultdict(list)))
    with ProcessPoolExecutor(int(os.environ.get('JOBS',4))) as e:
        for O in e.map(year,range(2021,2027)):
            for p,d,v in O.values():
                for k,x in v.items(): P[p][dt.date.fromisoformat(d)][k]+=x
    mean=lambda a:sum(a)/len(a); cen=lambda k,v:v if v>=MRL[k]-1e-6 else 0.
    for t in('PFOS','PFOA'):
        L=[]
        for p,d in P.items():
            ds=sorted(x for x in d if 'PFOS' in d[x] and 'PFOA' in d[x])
            if len(ds)<2: continue
            q=C.defaultdict(list)
            for x in ds[1:]:
                if 30<=(x-ds[0]).days<=1095: q[(x.year,(x.month-1)//3)].append(cen(t,mean(d[x][t])))
            if not q: continue
            F={k:cen(k,mean(v)) for k,v in d[ds[0]].items() if k!='sum'}; L.append((F[t]>=4.05-1e-9,mean([mean(v) for v in q.values()])>=4.05-1e-9,F[t]>0,any(v>0 for v in F.values())))
        A=sum(x[0] for x in L);B=sum(x[1] for x in L); nd=[x for x in L if not x[2]]; mt=sum(x[1] for x in nd)/B; print('FR',t,len(L),'first',A,'unconf',round(100*sum(x[0] and not x[1] for x in L)/A,1),'later',B,'missed',round(100*sum(x[1] and not x[0] for x in L)/B,1),'any miss',round(100*sum(x[1] and not x[3] for x in L)/B,1),'random',round(100*mt*(1-sum(x[3] for x in nd)/len(nd)),1))
    S=[]          # French limit: 100 ng/L for the sum of 20 PFAS
    for p,d in P.items():
        ds=sorted(x for x in d if 'sum' in d[x]); q=C.defaultdict(list)
        for x in ds[1:]:
            if 30<=(x-ds[0]).days<=1095: q[(x.year,(x.month-1)//3)].append(mean(d[x]['sum']))
        if q: S.append((mean(d[ds[0]]['sum'])>100,mean([mean(v) for v in q.values()])>100))
    a=sum(x for x,_ in S); print('sum of 20 PFAS: points',len(S),'first above 100 ng/L',a,'not confirmed',round(100*sum(x and not y for x,y in S)/a,1))
