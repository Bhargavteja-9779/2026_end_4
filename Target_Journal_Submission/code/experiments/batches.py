"""Protocol 8, part A, and protocol 9, part A (exploratory): variation between results of one day analysed on one or on two dates, and between results of different days (California wells)."""
import json, numpy as np, pandas as pd
from scipy.stats import rankdata
from src import california, stats
A = ('PFOS','PFOA'); CLASS = ('same day, one analysis date','same day, two analysis dates','1 to 45 days apart')
def pairs(r, on):
    """All pairs of rows of one well sampled at most 45 days apart. on: value columns; class 0 to 2 as in CLASS, -1 for different sampling dates analysed on one date."""
    r = r.sort_values(['ps','date']).reset_index(drop=True); O = []; d = r.date.values.astype('datetime64[D]').astype(int); g = r.groupby('ps').indices
    for ix in g.values():
        if len(ix) > 1: i, j = np.triu_indices(len(ix), 1); i, j = ix[i], ix[j]; k = np.abs(d[j]-d[i]) <= 45; O.append(np.column_stack([i[k], j[k]]))
    i, j = np.concatenate(O).T; x, y = r.iloc[i].reset_index(drop=True), r.iloc[j].reset_index(drop=True); day, an = (x.date == y.date).values, (x.analysed == y.analysed).values
    p = pd.DataFrame({'ps': x.ps, 'PWSID': x.PWSID, 'c': np.where(day, np.where(an, 0, 1), np.where(an, -1, 2)), 'lag': (y.date-x.date).dt.days, 'gap': (y.analysed-x.analysed).dt.days.abs(), 'lab': (x.lab == y.lab).values, 'method': (x.method.notna()&(x.method == y.method)).values, 'time': (x.time.notna()&(x.time == y.time)).values})
    for v in on: p[v] = np.log(y[v]/x[v]).values
    return p
def variation(p, B):
    """Standard deviation of one result per class (variances averaged within wells, then over wells), with systems resampled jointly for all classes."""
    q = p[p.c >= 0].assign(s=lambda z: z.d**2/2).groupby(['PWSID','ps','c']).s.mean().reset_index(); W = np.array(list(stats.boot_weights(q.PWSID.values, B))); I = np.ones((1, len(q))); o = {'n': {}}
    with np.errstate(invalid='ignore', divide='ignore'): m = lambda V: [V[:, (q.c == c).values]@q.s.values[(q.c == c).values]/V[:, (q.c == c).values].sum(1) for c in range(3)]; e, b = m(I), m(W); f = lambda v, w: dict(est=float(v[0]), ci=stats.ci(w[np.isfinite(w)])) if np.isfinite(v[0]) else None; o['sd'] = {n: f(np.sqrt(e[c]), np.sqrt(b[c])) for c, n in enumerate(CLASS)}; o['var_3_minus_2'], o['var_2_minus_1'], o['share_not_batch'] = f(e[2]-e[1], b[2]-b[1]), f(e[1]-e[0], b[1]-b[0]), f(1-e[1]/e[2], 1-b[1]/b[2])
    for c, n in enumerate(CLASS): z = p[p.c == c]; o['n'][n] = dict(pairs=len(z), wells=int(z.ps.nunique()), systems=int(z.PWSID.nunique()))
    return o
BIG = np.log(1.3)
def wmed(s, W):
    """Weighted median of s for every row of weights W (lower median)."""
    o = np.argsort(s); c = np.cumsum(W[:, o], axis=1); return s[o][np.minimum((c < c[:, -1:]/2-1e-9).sum(1), len(s)-1)]
def typical(p, B):
    """Protocol 9: median well, share of the variance held by the top 5% of wells, and share of pairs that differ by more than 30%."""
    q = p[p.c >= 0].assign(s=lambda z: z.d**2/2, big=lambda z: (z.d.abs() > BIG)*1.).groupby(['PWSID','ps','c']).agg(s=('s','mean'), big=('big','mean')).reset_index(); W = np.vstack([np.ones(len(q)), np.array(list(stats.boot_weights(q.PWSID.values, B)))]); o = {}; M, G = {}, {}
    f = lambda v: dict(est=float(v[0]), ci=stats.ci(v[1:][np.isfinite(v[1:])]))
    for c, n in enumerate(CLASS):
        k = (q.c == c).values; z = p[p.c == c]
        if k.sum() < 5: continue
        s = np.sort(q.s.values[k])[::-1]; w = W[:, k]; w = np.where(w.sum(1, keepdims=True) > 0, w, np.nan); M[c] = np.sqrt(wmed(q.s.values[k], w)); G[c] = w@q.big.values[k]/w.sum(1); top = z.groupby('PWSID').size().sort_values(ascending=False)
        o[n] = dict(median_sd=f(M[c]), top5_share=float(s[:max(1, round(.05*len(s)))].sum()/s.sum()), large_pairs=float((z.d.abs() > BIG).mean()), double_pairs=float((z.d.abs() > np.log(2)).mean()), large_wells=f(G[c]), two_methods=int((~z.method).sum()), top3_systems=float(top.iloc[:3].sum()/top.sum()))
    for n, a, b in (('45 days minus two dates', 2, 1), ('45 days minus one date', 2, 0), ('two dates minus one date', 1, 0)):
        if a in M and b in M: o[n] = dict(median_sd=f(M[a]-M[b]), large_wells=f(G[a]-G[b]))
    r = q.pivot(index='ps', columns='c', values='s'); r = r[[1, 2]].dropna() if {1, 2} <= set(r) else r.iloc[:0]; o['wells with two dates and 45 days'] = dict(wells=len(r), larger_over_45=float((r[2] > r[1]).mean()) if len(r) else None); return o
def together(p, B):
    """Rank correlation of the PFOS and PFOA log ratios; each pair enters in both directions because the order within a day is arbitrary."""
    p = p[(p.PFOS != 0)|(p.PFOA != 0)]
    if len(p) < 3: return dict(pairs=len(p))
    x, y = (rankdata(np.r_[p[a], -p[a]]) for a in A); x, y = x-x.mean(), y-y.mean(); f = lambda w: (np.r_[w, w]@(x*y))/np.sqrt((np.r_[w, w]@(x*x))*(np.r_[w, w]@(y*y))); return dict(pairs=len(p), wells=int(p.ps.nunique()), systems=int(p.PWSID.nunique()), est=float(f(np.ones(len(p)))), ci=stats.ci([f(w) for w in stats.boot_weights(p.PWSID.values, B)]))
def x12(S, cfg, out):
    r = california.load_records(); w = california.load()[0]; w = w[w.ps.isin(r.ps)]; O = {}; B = cfg['boot']; g = w.groupby('ps')[list(A)].mean()
    for a in A:
        z = r[(r.a == a)&(r.v > 0)&r.ps.isin(g.index[g[a] >= 4])]; p = pairs(z, ['v']).rename(columns={'v': 'd'}); same = (p.c.isin([0, 1]))&(p.d == 0); q = p[~same]; n = q[q.lab]; both = set(n.ps[n.c == 1])&set(n.ps[n.c == 2])
        V_ = {'primary': n, 'identical included': p[p.lab], 'same method': n[n.method], 'analysis dates 7 days apart or more': n[(n.c != 1)|(n.gap >= 7)], 'any laboratory': q, 'wells with both': n[n.ps.isin(both)]}; O[a] = {k_: variation(z_, B) for k_, z_ in V_.items()}; O[a]['typical'] = {k_: typical(z_, B) for k_, z_ in V_.items()}; k = n[n.c == 1]; O[a]['two_dates'] = dict(identical_left_out=int((p.lab&same).sum()), median_gap_days=float(k.gap.median()), by_two_methods=int((~k.method).sum()), median_lag_45=float(n.lag[n.c == 2].median()), different_days_one_analysis_date=int((n.c == -1).sum()))
    K = ['ps','PWSID','date','time','lab','method','analysed']; z = r[(r.v > 0)&r.ps.isin(g.index[(g >= 4).any(axis=1)])]; n = z.groupby(K+['a'], dropna=False).v.agg(['size','first']).unstack('a'); u = n[(n['size'] == 1).all(axis=1)]['first'].reset_index(); p = pairs(u, list(A)); p = p[p.lab]
    O['together'] = {n_: together(p[p.c == c], B) for c, n_ in enumerate(CLASS)}; O['together']['same day, all'] = together(p[p.c.isin([0, 1])], B); O['together']['same method'] = {n_: together(p[(p.c == c)&p.method], B) for c, n_ in enumerate(CLASS)}
    (out/'x_batches.json').write_text(json.dumps(O, indent=1))
