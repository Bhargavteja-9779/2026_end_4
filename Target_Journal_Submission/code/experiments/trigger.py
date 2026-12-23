"""Protocol 5: any-PFAS follow-up against the trigger levels of the federal rule (40 CFR 141.902(a)(5))."""
import json, numpy as np, pandas as pd
from src import stats, california, states, france
from .external import frames, table
A = ('PFOS','PFOA'); LEVEL = {'PFOS': 2., 'PFOA': 2., 'PFHxS': 5., 'PFNA': 5., 'HFPO-DA': 5.}; HI = {'HFPO-DA': 10., 'PFHxS': 10., 'PFNA': 10., 'PFBS': 2000.}
def est(v, b): return dict(est=float(v), ci=stats.ci(b), p=stats.boot_p(b))
def x9(S, cfg, out):
    P = {'california': frames(california.load()[0])['wells'], 'france': france.load(), 'states': states.load()}; O = {}
    for g, w in P.items():
        T = {a: table(w, a, False) for a in A}; Z = {a: table(w, a, True) for a in A}; O[g] = {}; assert T['PFOS'][0].index.equals(T['PFOA'][0].index)
        x = {a: T[a][0] for a in A}; k = np.isfinite(T['PFOS'][1])&np.isfinite(T['PFOA'][1]); c = {p: (x['PFOA'][f'c_{p}'] if p == 'PFOS' else x['PFOS'][f'c_{p}']).values for p in (*[q for q in LEVEL if q != 'PFOA'], 'PFBS')}; c['PFOA'] = x['PFOS']['c_PFOA'].values
        near = lambda v, l: v >= l-1e-9; tr = np.any([near(c[p], l) for p, l in LEVEL.items()], axis=0)|near(sum(c[p]/d for p, d in HI.items()), .5); two = near(c['PFOS'], 2.)|near(c['PFOA'], 2.)
        ap = (x['PFOS'].y1.values > 0)|(x['PFOS'].co_n.values > 0); u5 = (Z['PFOS'][0].y1.values > 0)|(Z['PFOS'][0].co_n.values > 0); u = T['PFOS'][3].PWSID.values[k]; W = np.array(list(stats.boot_weights(u, cfg['boot'])))
        l4 = (Z['PFOS'][0].y1.values > 0)|(Z['PFOA'][0].y1.values > 0)      # exploratory, added after the results were seen
        R = {'PFOA or PFOS at UCMR 5 limits': l4[k], 'federal trigger': tr[k], 'PFOA and PFOS triggers only': two[k], 'any PFAS at UCMR 5 limits': u5[k], 'trigger or any PFAS': (tr|ap)[k]}; D = {a: T[a][1][k] == 1 for a in A}; D['either'] = D['PFOS']|D['PFOA']
        O[g] = dict(points=int(k.sum()), systems=int(len(np.unique(u))), followup={n: float(f.mean()) for n, f in R.items()}, trigger_not_u5=float((R['federal trigger']&~R['any PFAS at UCMR 5 limits']).mean()))
        for a, d in D.items():
            den = np.maximum(W@d, 1e-9); m = lambda f: (float((d&~f).sum()/d.sum()), (W@(d&~f))/den); r = dict(later=int(d.sum()), miss={}); f0, f1 = R['federal trigger'], R['trigger or any PFAS']
            for n, f in R.items(): v, b = m(f); r['miss'][n] = dict(n=int((d&~f).sum()), est=v, ci=stats.ci(b))
            q = lambda V: (V@(d&~f0))/np.maximum(V@d, 1e-9)*(1-(V@(f1&~f0))/np.maximum(V@~f0, 1e-9)); v1, b1 = m(f1); o = np.ones((1, len(d))); r['random'] = float(q(o)[0]); r['G1'] = est(v1-q(o)[0], b1-q(W))
            v0, b0 = m(f0); v5, b5 = m(R['any PFAS at UCMR 5 limits']); r['u5_minus_trigger'] = est(v5-v0, b5-b0); ex = f1&~f0; r['extra'] = dict(points=int(ex.sum()), found=int((ex&d).sum())); O[g][a] = r
    K = [(g, a) for g in ('california','france') for a in A]
    for (g, a), v in zip(K, stats.holm([O[g][a]['G1']['p'] for g, a in K])): O[g][a]['G1']['p_holm'] = float(v)
    (out/'x_trigger.json').write_text(json.dumps(O, indent=1))
