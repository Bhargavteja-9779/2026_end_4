"""Independent check of protocol 8, part B: boosting with the predictors of the external models, national data. Predictors are rebuilt from the raw UCMR 5 file with none of the project code; only LightGBM and its published settings are shared.
Folds are drawn separately, so results should be close to the paper, not identical. Usage: python independent_check_models.py"""
import zipfile, json, math, os, datetime as dt, collections as C
from pathlib import Path
import numpy as np
from lightgbm import LGBMClassifier
H=Path(__file__).resolve().parent; P=['PFOS','PFOA','PFHxS','PFBS','PFHxA','PFPeA','PFBA','PFHpA','PFNA','6:2 FTS','HFPO-DA','PFPeS','PFDA']; SET=json.loads((H/'config/default.json').read_text())['lgbm']; mean=lambda a:sum(a)/len(a)
f=zipfile.ZipFile(H/'data/raw/ucmr5.zip').open('UCMR5_All.txt'); h=next(f).decode('latin1').rstrip('\r\n').split('\t'); I={k:h.index(k) for k in h}; S=C.defaultdict(lambda:C.defaultdict(lambda:C.defaultdict(list))); M={}
for l in f:
    r=l.decode('latin1').rstrip('\r\n').split('\t'); c=r[I['Contaminant']]
    if c not in P: continue
    m,d,y=r[I['CollectionDate']].split('/'); k=(r[I['PWSID']],r[I['FacilityID']],r[I['SamplePointID']]); q=dt.date(int(y),int(m),int(d)); S[k][q][c].append(0. if r[I['AnalyticalResultsSign']]=='<' else 1000*float(r[I['AnalyticalResultValue']])); M[k]=(r[I['FacilityWaterType']],r[I['Size']])
for t in ('PFOS','PFOA'):
    first={k:min(x for x in d if t in d[x]) for k,d in S.items() if any(t in v for v in d.values())}; sib=C.defaultdict(list)
    for k,q in first.items(): sib[k[0]].append((k,q,mean(S[k][q][t])))
    X=[];D=[];U=[]
    for k,q in first.items():
        late=[mean(S[k][x][t]) for x in S[k] if t in S[k][x] and (x-q).days>=30]
        if not late: continue
        v={p:round(mean(S[k][q][p]),6) if p in S[k][q] else 0. for p in P}; s=[z for j,x,z in sib[k[0]] if j!=k and x<=q]; a=2*math.pi*q.timetuple().tm_yday/365.25; w=M[k]
        X.append([v[t],v[t]>0,*[0. if p==t else v[p] for p in P],len(s),*((max(s),mean(s),mean([z>0 for z in s])) if s else (0,0,0)),w[0]=='GW',w[1]=='L',math.sin(a),math.cos(a)]); D.append(round(mean(late),6)>=4.05); U.append(k[0])
    X=np.array(X,float); D=np.array(D); u=np.unique(U,return_inverse=True)[1]
    for name,drop in (('as in California',()),('as in France',('6:2 FTS','HFPO-DA'))):
        c=[2+i for i,p in enumerate(P) if p!=t and p not in drop]; B=X[:,c]; Z=np.column_stack([X[:,:2],(B>0).sum(1),B.max(1),B.sum(1),B,X[:,15:19],X[:,19:] if not drop else X[:,21:]]); rule=(X[:,0]>0)|(B>0).any(1); s=np.zeros(len(D))
        for seed in range(100,105):
            g=(np.random.default_rng(seed).permutation(u.max()+1)%5)[u]
            for i in range(5): s[g==i]+=LGBMClassifier(random_state=seed,n_jobs=int(os.environ.get('JOBS',4)),verbose=-1,**SET).fit(Z[g!=i],D[g!=i]).predict_proba(Z[g==i])[:,1]
        top=np.zeros(len(D),bool); top[np.argsort(-s,kind='mergesort')[:rule.sum()]]=True; print(f'{t}, {name}: points {len(D)}, followed up {100*rule.mean():.1f}%, missed by rule {100*(D&~rule).sum()/D.sum():.1f}%, by boosting {100*(D&~top).sum()/D.sum():.1f}%',flush=True)
