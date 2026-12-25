"""Protocol 11 (exploratory): gain of the any-PFAS rule between and within systems, outcomes with values below 4 ng/L set to zero as in 40 CFR 141.903(f)(1)(iv), size of the fall, time gaps by source, and symmetry."""
import json, numpy as np, pandas as pd
from src import stats, california, states, france
from src.data import PROC
from . import external as X, coverage as V
A = ('PFOS','PFOA'); AT = X.AT; PQL = 4.; B2 = [5, 6, 8, 12]
def q(v, b):
    """Estimate and percentile interval. Bootstrap samples without a denominator are left out; samples without a find give an infinite number of visits, and an infinite limit is written as null."""
    b = np.sort(np.asarray(b, float)); b = b[~np.isnan(b)]; c = [float(np.percentile(b, p, method='linear' if np.isfinite(b).all() else 'higher' if p > 50 else 'lower')) for p in (2.5, 97.5)]; return dict(est=float(v), ci=[z if np.isfinite(z) else None for z in c])

def split(base, any_, D, unit, B):
    """Whole gain over random additions, split into parts between and within systems (they add up), and the comparison in systems that hold both flagged and unflagged sites."""
    u, s = np.unique(np.asarray(unit), return_inverse=True); n = len(u); c = lambda v: np.bincount(s, np.asarray(v, float), minlength=n); fr = ~base; fl = any_&fr; N, F = c(fr), c(fl); W = np.array(list(stats.boot_weights(u, B))); I = np.ones((1, n)); mx = (F > 0)&(F < N)
    o = dict(sites=len(base), systems=n, systems_with_two_or_more_sites=int((c(np.ones(len(base))) > 1).sum()), systems_with_two_or_more_undetected=int((N > 1).sum()), mixed=dict(systems=int(mx.sum()), sites=int(c(np.ones(len(base)))[mx].sum()), undetected=int(N[mx].sum()), flagged=int(F[mx].sum()))); rt = lambda a, b: np.divide(a, b, out=np.where(np.abs(a) > 1e-9, np.inf, np.nan), where=np.abs(b) > 1e-9)
    for a, d in D.items():
        E, K, T = c(d&fr), c(d&fl), c(d); x = np.where(N > 0, F*E/np.maximum(N, 1), 0.)
        def f(M):
            t = M@T; k, w, g = M@K, M@x, rt((M@F)*(M@E), M@N); m = M*mx; tm, km, wm, em, fm = m@T, m@K, m@x, m@E, m@F
            return dict(whole=rt(k-g, t), within=rt(k-w, t), between=rt(w-g, t), share_within=rt(k-w, k-g), mixed_missed_base=rt(em, tm), mixed_missed_random=rt(em-wm, tm), mixed_missed_any=rt(em-km, tm), mixed_any_minus_random=rt(wm-km, tm), mixed_any_minus_base=rt(-km, tm), mixed_visits_rule=rt(fm, km), mixed_visits_random=rt(fm, wm), mixed_ratio=rt(km, wm))
        e, b = f(I), f(W); o[a] = dict(later=int(d.sum()), later_undetected=int(E.sum()), found=int(K.sum()), expected_same_system=float(x.sum()), expected_anywhere=float(F.sum()*E.sum()/N.sum()), mixed_later=int(T[mx].sum()), mixed_later_undetected=int(E[mx].sum()), mixed_systems_with_exceedance=int((E[mx] > 0).sum()), mixed_found=int(K[mx].sum()), mixed_expected=float(x[mx].sum()), **{k: q(e[k][0], b[k]) for k in e})
    return o

def quarters4(r, m, a, zero):
    """Later means of wells sampled in each of the next four calendar quarters, from single results; zero: values below 4.0 ng/L become zero before any averaging. Also the average as the rule forms it, with the first sample and the next three quarters."""
    z = r[(r.a == a)&r.ps.isin(m.index)].copy(); z['v'] = z.v.where((z.v >= PQL)|(not zero), 0.); d = z.groupby(['ps','date']).v.mean().round(4).reset_index(); d0 = d.ps.map(m.date); d['l'] = d.date.dt.year*4+d.date.dt.quarter-d0.dt.year*4-d0.dt.quarter; f = d[d.date == d0].set_index('ps').v; l = d[(d.date-d0).dt.days >= 30]; Q = l.groupby(['ps','l']).v.mean().unstack().reindex(m.index); four = Q.reindex(columns=[1, 2, 3, 4]).mean(axis=1, skipna=False); three = Q.reindex(columns=[1, 2, 3]).mean(axis=1, skipna=False)
    return four, (f.reindex(m.index)+3*three)/4

def fall(P, a, B):
    """Unconfirmed California wells: share whose later mean as reported, or any later result, was at least 2.0 ng/L."""
    x, D, late, m, _ = P['T'][a]; Dz = P['C'][a][1]; k = np.isfinite(D); w = P['w']; d0 = w.ps.map(m.date); g = (w.date-d0).dt.days; top = w[g.between(30, 1095)&w[a].notna()].groupby('ps')[a].max().reindex(m.index).values; first = x.y1.values >= AT; W = V.boot(m.PWSID.values, B); o = {}
    for nm, d in (('below 4 ng/L as zero', Dz), ('as reported', D)):
        u = k&first&(d == 0); f = lambda c: q((u&c).sum()/u.sum(), W@(u&c)/np.maximum(W@u, 1e-9)); o[nm] = dict(n=int(u.sum()), mean_at_least_2=f(late >= 2-1e-9), any_at_least_2=f(top >= 2-1e-9), median_later_mean=float(np.median(late[u])))
    return o

def gaps(t, S, cfg):
    """National: days to the later samples by source, and the comparison of sources at equal first concentrations with later samples five to seven months after the first."""
    from src.data import KEY
    O = {}
    for a, (x, y, m, Y) in S.items():
        z = t[t[a].notna()].copy(); z['ep'] = z[KEY].agg('|'.join, axis=1); z = z[z.ep.isin(x.index)]; g = (z.date-z.ep.map(m.date)).dt.days; assert (g >= 0).all(); z = z.assign(g=g)[g >= cfg['min_gap_days']]; assert z.groupby('ep').size().reindex(x.index).equals(m.n_later.rename(None)) or (z.groupby('ep').size().reindex(x.index).values == m.n_later.values).all()
        mean = z.groupby('ep').g.mean().reindex(x.index).values; f = x.y1.values >= cfg['exceed_at']; w = m.water.values; band = np.digitize(x.y1.values, B2); W = V.boot(m.PWSID.values, cfg['boot']); I = np.ones((1, len(f))); r = {}
        for s, n in (('GW','groundwater'), ('SW','surface water')): v = mean[f&(w == s)]; l = z[z.ep.isin(x.index[f&(w == s)])]; r[n] = dict(sites=len(v), median=float(np.median(v)), q1=float(np.percentile(v, 25)), q3=float(np.percentile(v, 75)), later_samples=len(l), share_150_to_213=float(l.g.between(150, 213).mean()))
        h = z[z.g.between(150, 213)]; one = (h[a] < cfg['exceed_at']).groupby(h.ep).mean().reindex(x.index).values; ok = f&np.isfinite(one); v = np.nan_to_num(one)
        def std(M, i):
            tot = M[:, f].sum(1); n = np.array([M[:, i&(band == b)].sum(1) for b in range(5)]); c = np.array([M[:, i&(band == b)]@v[i&(band == b)] for b in range(5)]); h_ = np.where(n > 0, np.array([M[:, f&(band == b)].sum(1) for b in range(5)])/tot, 0.); return (h_*c/np.maximum(n, 1e-12)).sum(0)/h_.sum(0)
        G = {n: ok&(w == s) for s, n in (('GW','groundwater'), ('SW','surface water'))}; E = {n: (std(I, i)[0], std(W, i)) for n, i in G.items()}; r['later sample after five to seven months, same first concentrations'] = dict(sites={n: int(i.sum()) for n, i in G.items()}, smallest_band=int(min((i&(band == b)).sum() for i in G.values() for b in range(5))), **{n: q(*e) for n, e in E.items()}, difference=q(E['surface water'][0]-E['groundwater'][0], E['surface water'][1]-E['groundwater'][1])); O[a] = r
    return O

def symmetry(S, cfg):
    O = {}
    for a, (x, y, m, Y) in S.items():
        i = m.n_later.values == 1; f, D = x.y1.values >= cfg['exceed_at'], y.D.values == 1; W = V.boot(m.PWSID.values, cfg['boot']); c, l, h = i&f&~D, i&~f&D, i&(x.y1.values > 12); O[a] = dict(sites=int(i.sum()), first_over=int((i&f).sum()), later_over=int((i&D).sum()), contradicted=int(c.sum()), missed=int(l.sum()), missed_minus_contradicted=q(l.sum()-c.sum(), W@l-W@c), share_contradicted=float(c.sum()/(i&f).sum()), share_missed=float(l.sum()/(i&D).sum()), above_12=dict(n=int(h.sum()), below=int((h&~D).sum()), share=q((h&~D).sum()/h.sum(), W@(h&~D)/np.maximum(W@h, 1e-9)), none_reported=int((h&(y.late_mean.values == 0)).sum())))
    return O

def x14(S, cfg, out):
    from src import data
    B = cfg['boot']; O = {}; W = dict(california=X.frames(california.load()[0])['wells'], states=states.load(), france=france.load()); G = {g: dict(V.points(w), w=w) for g, w in W.items()}; zero = {g: dict(P, D={a: P['C'][a][1] == 1 for a in A}) for g, P in G.items()}
    # 1. between and within systems
    ix = S['PFOS'][0].index.intersection(S['PFOA'][0].index); Z = {a: (S[a][0].loc[ix], S[a][1].D.loc[ix].values == 1) for a in A}; bs = (Z['PFOS'][0].y1.values > 0)|(Z['PFOA'][0].y1.values > 0); an = bs|(Z['PFOS'][0].co_n.values > 0)|(Z['PFOA'][0].co_n.values > 0); D = {a: Z[a][1] for a in A}; D['either'] = D['PFOS']|D['PFOA']; O['systems'] = {'national': split(bs, an, D, S['PFOS'][2].PWSID.loc[ix].values, B)}; O['systems, below 4 ng/L as zero'] = {}
    for k, H in (('systems', G), ('systems, below 4 ng/L as zero', zero)):
        for g, P in H.items(): i = P['k']; D = {a: P['D'][a][i] for a in A}; D['either'] = D['PFOS']|D['PFOA']; O[k][g] = split(P['R']['base'][i], P['R']['any5'][i], D, P['meta'].PWSID.values[i], B)
    # 2. values below 4 ng/L as zero
    O['rules, below 4 ng/L as zero'] = {g: V.plain(P, P['k'], B) for g, P in zero.items()}; m = G['california']['meta']; r = california.load_records(); r = r[r.a.isin(A)]; O['four quarters'] = {}
    for a in A:
        x = G['california']['T'][a][0]; e = {}
        for nm, z in (('below 4 ng/L as zero', True), ('as reported', False)):
            for k, v in zip(('next four quarters', 'first sample and next three quarters'), quarters4(r, m, a, z)): e[f'{k}, {nm}'] = X.x1(x, (v >= AT).astype(float).where(v.notna()).values, m.PWSID.values, B)
        O['four quarters'][a] = e
    O['fall'] = {a: fall(G['california'], a, B) for a in A}; O['gaps'] = gaps(data.load()[0], S, cfg); O['symmetry'] = symmetry(S, cfg)
    (out/'x_within.json').write_text(json.dumps(O, indent=1, allow_nan=False))
