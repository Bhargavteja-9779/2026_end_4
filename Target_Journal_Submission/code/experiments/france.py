"""France, and why concentrations change (supplementary/PROTOCOL_3_france_and_mechanism.md)."""
import json, numpy as np, pandas as pd
from scipy.stats import rankdata
from src import features, stats
from src.data import PFAS
from src.france import with_traces
from src.risk import threshold, evaluate
from experiments.external import PORT, A, AT, TG, table, gb, lr, lz, compare, x1, ipw, quarters
NOFR = ['6:2 FTS','HFPO-DA']; FP = [p for p in PFAS if p not in NOFR]; PF = [c for c in PORT if c not in ('gw','large','c_6:2 FTS','c_HFPO-DA')]
def _co(x, a): x = x.copy(); c = [f'c_{p}' for p in FP if p != a]; V = x[c].fillna(0); x['co_n'], x['co_max'], x['co_sum'] = (V > 0).sum(axis=1), V.max(axis=1), V.sum(axis=1); return x
def france(w, t, h, cfg, out):
    O = {}; C = []; B = cfg['boot']; w = w.copy(); w.loc[:, NOFR] = np.nan
    for a in A:
        xn, yn, mn = features.make(t, h, a, cfg); X, Y, U = _co(xn, a)[PF], yn.D.values, mn.PWSID.values; M = [gb(X, Y, s, cfg) for s in cfg['seeds']]; L = lr(xn, Y)
        x, D, late, m, nq = table(w, a, True); r = np.isfinite(D); xr, d, u = x[r], D[r] == 1, m.PWSID.values[r]; sc = np.mean([g.predict_proba(xr[PF].values.astype(float))[:, 1] for g in M], 0); bs = L.predict_proba(lz(xr))[:, 1]; tg, an = xr.y1.values > 0, (xr.y1.values > 0)|(xr.co_n.values > 0)
        o = dict(censored=compare(d, tg, an, u, B, sc, bs)); T, N = x.y1.values > 0, x.co_n.values > 0; o['resampled'] = {k: dict(n=int(i.sum()), share=float(r[i].mean())) for k, i in {'target detected': T, 'other PFAS only': ~T&N, 'none detected': ~T&~N}.items()}; o['weighted'] = compare(d, tg, an, u, B, sc, bs, ipw(x, D, m))
        xx, DD, _, mm, _ = table(w, a, False); q = np.isfinite(DD); z = xx[q]; w2, n2 = with_traces(w); y2, D2, _, m2, _ = table(w2, a, True); q2 = np.isfinite(D2); y2, d2 = y2[q2], D2[q2] == 1; o['traces as non-detects'] = dict(filled=n2, **compare(d2, y2.y1.values > 0, (y2.y1.values > 0)|(y2.co_n.values > 0), m2.PWSID.values[q2], B, np.mean([g.predict_proba(y2[PF].values.astype(float))[:, 1] for g in M], 0), L.predict_proba(lz(y2))[:, 1]))      # sensitivity, protocol 9
        o['native'] = compare(DD[q] == 1, z.y1.values > 0, (z.y1.values > 0)|(z.co_n.values > 0), mm.PWSID.values[q], B); o['X1'] = {'national limits': x1(x, D, m.PWSID.values, B), 'native': x1(xx, DD, mm.PWSID.values, B)}
        for s in cfg['seeds']:
            un = np.unique(U); f = np.random.default_rng(s).permutation(len(un))%5; f = f[np.searchsorted(un, U)]; g = gb(X[f > 0], Y[f > 0], s, cfg); cs = g.predict_proba(X[f == 0].values.astype(float))[:, 1]; p = g.predict_proba(xr[PF].values.astype(float))[:, 1]
            for al in TG: C.append(dict(target=a, seed=s, alpha=al, **evaluate(p, d, u, threshold(cs, Y[f == 0], U[f == 0], al))))
        b = pd.cut(z.y1.values, [-1, 0, 2, 3, 4.05, 5, 6, 8, 12, 1e9], labels=['ND','<=2','2-3','3-4','>4-5','5-6','6-8','8-12','>12']); o['curve'] = [dict(band=str(g), n=int((b == g).sum()), rate=float((DD[q] == 1)[b == g].mean()) if (b == g).any() else None) for g in b.categories]; O[a] = o
    # French limit: 100 ng/L for the sum of 20 PFAS
    s = w[w.sum20.notna()].sort_values(['ps','date']).copy(); s['d0'] = s.groupby('ps').date.transform('first'); f = s.drop_duplicates('ps').set_index('ps'); dd = (s.date-s.d0).dt.days; l = s[(dd >= 30)&(dd <= 1095)]; l = l.assign(q=l.date.dt.to_period('Q')).groupby(['ps','q']).sum20.mean().groupby('ps').mean().reindex(f.index); r = l.notna().values; e, D = f.sum20.values[r] > 100, l.values[r] > 100; W_ = np.array(list(stats.boot_weights(f.PWSID.values[r], B))); O['french_limit'] = dict(unconfirmed_ci=stats.ci((W_@(e&~D))/np.maximum(W_@e, 1e-9)), n=int(r.sum()), first_over=int(e.sum()), later_over=int(D.sum()), unconfirmed=float((e&~D).sum()/max(e.sum(), 1)), missed=float((~e&D).sum()/max(D.sum(), 1)))
    for c in ('C1','C2','C3'):
        for k in ('censored','weighted','traces as non-detects'):
            for a, p in zip(A, stats.holm([O[a][k][c]['p'] for a in A])): O[a][k][c]['p_holm'] = float(p)
    O['points'] = int(w.ps.nunique()); O['units'] = int(w.PWSID.nunique()); O['departments'] = int(w.State.nunique()); (out/'x_france.json').write_text(json.dumps(O, indent=1)); pd.DataFrame(C).to_csv(out/'x_france_risk.csv', index=False)

def _pairs(w, chem, a, K):
    """Consecutive PFAS samples of one well with other constituents within 14 days of each."""
    g = w.groupby('ps')[a].mean(); z = w[w.ps.isin(g.index[g >= 4])&(w[a] > 0)].sort_values(['date','ps']).reset_index(drop=True)
    for k in K: c = chem.loc[chem[k].notna(), ['ps','date',k]].sort_values('date'); z = pd.merge_asof(z, c, on='date', by='ps', direction='nearest', tolerance=pd.Timedelta(days=14))
    z = z.sort_values(['ps','date']); n = z.groupby('ps').shift(-1); lag = (n.date-z.date).dt.days; D = pd.DataFrame({'ps': z.ps, 'PWSID': z.PWSID, 'lag': lag, 'lev': np.log(z.groupby('ps')[a].transform('mean')), 'd': np.log(n[a]/z[a])})
    for k in K: D[k] = np.log(n[k]/z[k])
    return D[D.lag.between(30, 730)&D.d.notna()]
def _partial(x, y, Z, w):
    s = np.sqrt(w); G = np.column_stack([np.ones(len(x)), Z])*s[:, None]; r = [v*s-G@np.linalg.lstsq(G, v*s, rcond=None)[0] for v in (x, y)]; return float(r[0]@r[1]/np.sqrt((r[0]@r[0])*(r[1]@r[1])))
def _boot(f, u, B): e = f(np.ones(len(u))); v = np.array([f(np.maximum(w, 0)) for w in stats.boot_weights(u, B)]); return dict(est=e, ci=stats.ci(v), p=stats.boot_p(v))
def mechanism(w, chem, cfg, out):
    O = {}; B = cfg['boot']; K = ['nitrate','conductivity','chloride','sulfate','solids']
    for a in A:
        P = _pairs(w, chem, a, K); o = dict(pairs=len(P), M1={}, signed={})
        for k in K:
            q = P[P[k].notna()]; u = q.PWSID.values; base = dict(pairs=len(q), wells=int(q.ps.nunique()), systems=int(q.PWSID.nunique()))
            R = [rankdata(v) for v in (q.d.abs(), q[k].abs(), q.lag, q.lev)]; o['M1'][k] = {**base, **_boot(lambda s: _partial(R[0], R[1], np.column_stack(R[2:]), s), u, B)}
            i = (q.groupby('ps').d.transform('size') >= 4).values; g = q.ps[i]; V = [pd.Series(v[i], index=q.index[i]) for v in R]; V = [(v-v.groupby(g).transform('mean')).values for v in V]; o['within'] = {**o.get('within', {}), k: dict(pairs=int(i.sum()), wells=int(g.nunique()), systems=int(q.PWSID[i].nunique()), **_boot(lambda s: _partial(V[0], V[1], V[2][:, None], s), u[i], B))}      # added afterwards: same wells, do changes coincide in time?
            r = [rankdata(q.d), rankdata(q[k])]; o['signed'][k] = {**base, **_boot(lambda s: _partial(r[0], r[1], np.zeros((len(q), 0)), s), u, B)}
        # added afterwards: does the direction of the relation with nitrate differ between wells more than chance allows?
        q = P[P.nitrate.notna()]; q = q[q.groupby('ps').d.transform('size') >= 8]; g = pd.factorize(q.ps)[0]; n = np.bincount(g); std = lambda v: (lambda k: (k-np.bincount(g, k)[g]/n[g])/np.sqrt(np.maximum(np.bincount(g, k**2)/n-(np.bincount(g, k)/n)**2, 0))[g])(v.groupby(q.ps).rank().values); x, y = std(q.d), std(q.nitrate); rho = lambda y: np.bincount(g, x*y)/n; r0 = rho(y); ok = np.isfinite(r0); r0 = r0[ok]; rng = np.random.default_rng(0); st = np.r_[0, np.cumsum(n)[:-1]]; pos = np.arange(len(g))-st[g]      # rows are sorted by well and date; circular shifts keep the order of the changes in time (protocol 9)
        assert (np.diff(g) >= 0).all(); N = np.array([rho(y[st[g]+(pos+rng.integers(0, n)[g])%n[g]])[ok] for _ in range(2000)]); sp = (N**2).mean(axis=1); lo, hi = np.percentile(N, [2.5, 97.5]); o['direction'] = dict(wells=len(r0), positive=float((r0 > hi).mean()), negative=float((r0 < lo).mean()), mean_square=float((r0**2).mean()), mean_square_chance=float(sp.mean()), p=float((1+(sp >= (r0**2).mean()).sum())/2001))
        # size of PFAS change by third of the change in nitrate and conductivity
        o['thirds'] = {k: [float(np.sqrt((g.d**2).mean()/2)) for _, g in P[P[k].notna()].groupby(pd.qcut(P[k].abs().rank(method='first'), 3), observed=True)] for k in ('nitrate','conductivity')}
        # trend and season within wells with at least eight quarters
        q = quarters(w[w[a] > 0], a); g = q.groupby('ps')[a].agg(['mean','size']); q = q[q.ps.isin(g.index[(g['mean'] >= 4)&(g['size'] >= 8)])].copy(); q['z'] = np.log(q[a]); S0 = S1 = S2 = 0.; wl = 0; T = []
        q['z0'] = q.z-q.groupby('ps').z.transform('mean')
        for _, z in q.groupby('ps'): t_ = z.q.values-z.q.mean(); b = (t_@z.z0)/(t_@t_); S0 += (z.z0**2).sum(); S1 += ((z.z0-b*t_)**2).sum(); T.append(b*4); n_ = len(z)
        se = q.q%4; sm = q.groupby(se).z0.transform('mean'); o['variance'] = dict(wells=int(q.ps.nunique()), trend_share=float(1-S1/S0), trend_share_by_chance=float(np.mean(1/(q.groupby('ps').size()-1))), season_share=float((sm**2).sum()/S0), falling=float(np.mean(np.array(T) < 0)), median_change_pct_per_year=float(100*(np.exp(np.median(T))-1))); O[a] = o
    f = [(a, k) for a in A for k in ('nitrate','conductivity')]
    for (a, k), p in zip(f, stats.holm([O[a]['M1'][k]['p'] for a, k in f])): O[a]['M1'][k]['p_holm'] = float(p)
    # do the two compounds move together over time? (same-day samples: experiments/batches.py)
    z = w[(w.PFOS > 0)&(w.PFOA > 0)].sort_values(['ps','date']); g = z.groupby('ps')[['PFOS','PFOA']].mean(); z = z[z.ps.isin(g.index[(g >= 4).any(axis=1)])]; n = z.groupby('ps').shift(-1); k = (n.date-z.date).dt.days.between(30, 730); r = [rankdata(np.log(n[a]/z[a])[k]) for a in A]; O['together'] = {'over_time': dict(pairs=int(k.sum()), **_boot(lambda s: _partial(r[0], r[1], np.zeros((int(k.sum()), 0)), s), z.PWSID.values[k], B))}
    (out/'x_mechanism.json').write_text(json.dumps(O, indent=1))
