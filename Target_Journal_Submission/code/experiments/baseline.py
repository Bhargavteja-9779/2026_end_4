"""Protocol 7 (exploratory): any-PFAS rule against detection of PFOA or PFOS with random additions, and later results of unconfirmed first exceedances."""
import json, numpy as np, pandas as pd
from src import stats, california, states, france
from .external import frames, table
A = ('PFOS','PFOA')
q = lambda v, b: dict(est=float(v), ci=stats.ci(b[np.isfinite(b)]))
def rules(base, any_, over, D, unit, B):
    """Misses (share of later exceedances) for each rule; random additions as exact expected value."""
    W = np.array(list(stats.boot_weights(unit, B))); I = np.ones((1, len(base))); assert not (base&~any_).any()
    ms = lambda V, d, f: V@(d&~f)/np.maximum(V@d, 1e-9); rnd = lambda V, d: ms(V, d, base)*(1-V@(any_&~base)/(V@~base))
    o = dict(points=len(base), systems=int(len(np.unique(unit))), followup=dict(over=float(over.mean()), baseline=float(base.mean()), any=float(any_.mean())))
    for n, d in D.items():
        m = {k: (f(I, d), f(W, d)) for k, f in dict(over=lambda V, d: ms(V, d, over), baseline=lambda V, d: ms(V, d, base), any=lambda V, d: ms(V, d, any_), random=rnd).items()}
        o[n] = dict(later=int(d.sum()), miss={k: q(e[0], b) for k, (e, b) in m.items()}, any_minus_baseline=q(m['any'][0][0]-m['baseline'][0][0], m['any'][1]-m['baseline'][1]), any_minus_random=q(m['any'][0][0]-m['random'][0][0], m['any'][1]-m['random'][1]))
    ex, d = any_&~base, D['either']; o['visits'] = dict(extra=int(ex.sum()), found=int((ex&d).sum()), per_found=q(ex.sum()/(ex&d).sum(), (W@ex)/np.maximum(W@(ex&d), 1e-9)), random_per_found=float((~base).sum()/(d&~base).sum())); return o
def x11(S, cfg, out):
    O = {}; B = cfg['boot']; ix = S['PFOS'][0].index.intersection(S['PFOA'][0].index); Z = {a: (S[a][0].loc[ix], S[a][1].D.loc[ix].values == 1) for a in A}
    det = {a: Z[a][0].y1.values > 0 for a in A}; base = det['PFOS']|det['PFOA']; any_ = base|(Z['PFOS'][0].co_n.values > 0)|(Z['PFOA'][0].co_n.values > 0); over = (Z['PFOS'][0].y1.values >= cfg['exceed_at'])|(Z['PFOA'][0].y1.values >= cfg['exceed_at'])
    D = {a: Z[a][1] for a in A}; D['either'] = D['PFOS']|D['PFOA']; O['national'] = rules(base, any_, over, D, S['PFOS'][2].PWSID.loc[ix].values, B)
    for g, w in (('california', frames(california.load()[0])['wells']), ('france', france.load()), ('states', states.load())):
        T, C = {a: table(w, a, False) for a in A}, {a: table(w, a, True)[0] for a in A}; k = np.isfinite(T['PFOS'][1])&np.isfinite(T['PFOA'][1]); base = (C['PFOS'].y1.values > 0)|(C['PFOA'].y1.values > 0); any_ = base|(C['PFOS'].co_n.values > 0); over = (C['PFOS'].y1.values >= cfg['exceed_at'])|(C['PFOA'].y1.values >= cfg['exceed_at'])
        D = {a: T[a][1][k] == 1 for a in A}; D['either'] = D['PFOS']|D['PFOA']; O[g] = rules(base[k], any_[k], over[k], D, T['PFOS'][3].PWSID.values[k], B)
    for a, (x, y, m, Y) in S.items():
        W = np.array(list(stats.boot_weights(m.PWSID.values, B))); un = (x.y1.values >= cfg['exceed_at'])&(y.D.values == 0); zero = np.nansum(Y[:, 1:], axis=1) == 0; n = m.n_later.values; r = {}
        for nm, i in (('one later', n == 1), ('two or more later', n >= 2)): d = un&i; r[nm] = dict(n=int(d.sum()), none_reported=int((d&zero).sum()), share=q((d&zero).sum()/d.sum(), W@(d&zero)/np.maximum(W@d, 1e-9)))
        i = (Y[:, 0] > 0)&~np.isnan(Y[:, 1]); nxt = Y[i, 1]; f = lambda v: float(np.exp(np.median(np.abs(np.log(v/Y[i, 0])))))
        O.setdefault('unconfirmed', {})[a] = r; O.setdefault('change', {})[a] = dict(pairs=int(i.sum()), next_not_reported=int((nxt == 0).sum()), median_fold_at_least=f(np.where(nxt > 0, nxt, 4.)))
    (out/'x_baseline.json').write_text(json.dumps(O, indent=1))
