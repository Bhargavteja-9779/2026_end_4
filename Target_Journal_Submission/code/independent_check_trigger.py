"""Independent recomputation of protocol 5 for California (federal trigger levels). Standard library only; shares only the file reader of independent_check_states.py.
Usage: python independent_check_trigger.py"""
import re, collections as C
from concurrent.futures import ProcessPoolExecutor
from independent_check_states import california, WORDS, LIMIT, mean
if __name__ == '__main__':
    with ProcessPoolExecutor(3) as e: R=list(e.map(california,('SDWIS3','SDWIS4','SDWIS5')))
    D=C.defaultdict(lambda:C.defaultdict(lambda:C.defaultdict(list)))
    for P,_,_ in R:
        for p,d,s,v,u,ty,nm in P:
            if ty=='WL' and not WORDS.search(nm): D[p][d][s].append(v)
    L=[]
    for p,d in D.items():
        ds=sorted(x for x in d if 'PFOS' in d[x] and 'PFOA' in d[x])
        if not ds: continue
        q={t:C.defaultdict(list) for t in('PFOS','PFOA')}
        for x in ds[1:]:
            if 30<=(x-ds[0]).days<=1095:
                for t in q: q[t][(x.year,(x.month-1)//3)].append(round(mean(d[x][t]),4))
        if not q['PFOS']: continue
        f={k:round(mean(v),4) for k,v in d[ds[0]].items()}; g=lambda k:f.get(k,0.)
        trig=g('PFOS')>=2 or g('PFOA')>=2 or any(g(k)>=5 for k in('PFHXS','PFNA','HFPO-DA')) or (g('HFPO-DA')+g('PFHXS')+g('PFNA'))/10+g('PFBS')/2000>=.5-1e-9
        L.append((trig,any(v>=LIMIT[k]-1e-9 for k,v in f.items()),trig or any(v>0 for v in f.values()),*[mean([mean(v) for v in q[t].values()])>=4.05-1e-9 for t in q]))
    print('points',len(L),'followed up (%): trigger, any PFAS at UCMR 5 limits, trigger or any PFAS',[round(100*mean([x[i] for x in L]),1) for i in range(3)])
    for j,t in enumerate(('PFOS','PFOA'),3): n=sum(x[j] for x in L); print(t,'later',n,'missed',[sum(x[j] and not x[i] for x in L) for i in range(3)],[round(100*sum(x[j] and not x[i] for x in L)/n,1) for i in range(3)])
