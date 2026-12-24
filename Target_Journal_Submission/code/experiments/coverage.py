"""Protocol 10 (exploratory): PFAS not measured in the first sample, weights for the trigger comparison, concentration mix, reporting limits, raw and treated water, and overlap with the national data."""
import json, os, numpy as np, pandas as pd
from joblib import Parallel, delayed
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from src import stats, california, states, france, limits, data
from src.data import PFAS
from . import external as X
from .trigger import LEVEL, HI
A = ('PFOS','PFOA'); AT = X.AT; JOBS = int(os.environ.get('JOBS', 3)); NEW = ['PFBA','PFPeA','PFPeS','6:2 FTS']; EIGHT = [p for p in PFAS if p not in (*NEW, 'HFPO-DA')]; NINE = EIGHT+['HFPO-DA']; ELEVEN = [p for p in PFAS if p not in ('6:2 FTS','HFPO-DA')]
near = lambda v, l: v >= l-1e-9
q = lambda v, b: dict(est=float(v), ci=stats.ci(b[np.isfinite(b)]))

def points(w):
    """First sample, rules and outcomes for every point of one data set; outcomes are empty without a later sample."""
    T, C = {a: X.table(w, a, False) for a in A}, {a: X.table(w, a, True) for a in A}; m = T['PFOS'][3]; f = w[w.PFOS.notna()&w.PFOA.notna()].sort_values(['ps','date']).drop_duplicates('ps').set_index('ps').loc[m.index, PFAS]; v = f.fillna(0.); c = v.copy()
    for p, l in california.MRL.items(): c[p] = v[p].where(v[p] >= l, 0.)
    over = (c.PFOS >= AT)|(c.PFOA >= AT); base = (c.PFOS > 0)|(c.PFOA > 0); any5 = (c > 0).any(axis=1); hi = near(sum(v[p]/d for p, d in HI.items()), .5); tr = np.any([near(v[p], l) for p, l in LEVEL.items()], axis=0)|hi
    R = {k: np.asarray(z, bool) for k, z in dict(over=over, base=base, any5=any5, trigger=tr, any=tr|(v > 0).any(axis=1)).items()}; D = {a: T[a][1] for a in A}; k = np.isfinite(D['PFOS'])&np.isfinite(D['PFOA'])
    return dict(meta=m, f=f, R=R, D={a: D[a] == 1 for a in A}, k=k, T=T, C=C)
def score(P, i, W, wt=None, W2=None):
    """Table 2, the stronger baseline and G1 on the points i. W: bootstrap counts for these points; W2 replaces W times wt where weights are estimated anew in every sample."""
    n = int(i.sum()); w = np.ones(n) if wt is None else wt; I = w[None]; V = W*w if W2 is None else W2; R = {k: v[i] for k, v in P['R'].items()}; D = {a: P['D'][a][i] for a in A}; D['either'] = D['PFOS']|D['PFOA']; o = dict(points=n, systems=int(P['meta'].PWSID[i].nunique()), followup={k: float((I@v)[0]/I.sum()) for k, v in R.items()})
    ms = lambda V, d, f: V@(d&~f)/np.maximum(V@d, 1e-9); rnd = lambda V, d, b, f: ms(V, d, b)*(1-V@(f&~b)/np.maximum(V@~b, 1e-9))
    for a, d in D.items():
        F = {k: (lambda V, k=k: ms(V, d, R[k])) for k in R}; F['random5'] = lambda V: rnd(V, d, R['base'], R['any5']); F['random'] = lambda V: rnd(V, d, R['trigger'], R['any']); E = {k: (f(I)[0], f(V)) for k, f in F.items()}; z = lambda a_, b_: q(E[a_][0]-E[b_][0], E[a_][1]-E[b_][1])
        o[a] = dict(later=int(d.sum()), missed_by_trigger=int((d&~R['trigger']).sum()), miss={k: q(*e) for k, e in E.items()}, any5_minus_random=z('any5','random5'), any5_minus_trigger=z('any5','trigger'), G1=z('any','random'), extra=int((R['any']&~R['trigger']).sum()), found=int((R['any']&~R['trigger']&d).sum()))
    return o
def shares(P, i, B, native=False):
    """Row of Table 1 (results at UCMR 5 limits) for the points i."""
    o = {}
    for a in A: x, D, _, m, _ = P['T' if native else 'C'][a]; r = X.x1(x[i], D[i], m.PWSID.values[i], B); o[a] = {k: None if isinstance(v, list) and not np.isfinite(v).all() else v for k, v in r.items()}      # no interval where a bootstrap sample can hold no case
    return o
boot = lambda u, B: np.array(list(stats.boot_weights(np.asarray(u), B)))
def plain(P, i, B): return score(P, i, boot(P['meta'].PWSID[i], B))

def design(P, end, panel):
    m, v = P['meta'], P['f'].fillna(0.); av = (end-m.date).dt.days.clip(upper=1095).values; oth = v.drop(columns=['PFOS','PFOA']); y = m.date.dt.year; b = lambda s: [(s > 0)&(s < 2), (s >= 2)&(s < AT), (s >= AT)&(s <= 12), s > 12]
    Z = [*b(v.PFOS), *b(v.PFOA), (oth > 0).any(axis=1), (oth > 0).sum(axis=1), np.log1p(oth.sum(axis=1)), P['f'][panel].notna().all(axis=1), pd.to_numeric(m['pop'], errors='coerce') > 10000, np.log(np.maximum(av, 1)), *[y == k for k in sorted(y.unique())[1:]]]; return np.column_stack([np.asarray(z, float) for z in Z]), av >= 30
def chance(Z, r, n, cap=True):
    """Inverse chance of a later sample, from a logistic model with counts n; zero where there is none."""
    s = StandardScaler().fit(Z, sample_weight=n); L = LogisticRegression(max_iter=1000).fit(s.transform(Z), r, sample_weight=n); w = 1/L.predict_proba(s.transform(Z))[:, 1]; return np.where(r, np.minimum(w, np.quantile(np.repeat(w[r], n[r].astype(int)), .99)) if cap else w, 0.)
def weighted(P, i, end, panel, B, cap=True):
    """Weights estimated on all points i (with or without a later sample) and anew in every bootstrap sample."""
    Z, ok = design(P, end, panel); i = i&ok; Z, r, u = Z[i], P['k'][i], P['meta'].PWSID.values[i]; w = chance(Z, r, np.ones(len(r)), cap)[r]; W = Parallel(n_jobs=JOBS)(delayed(lambda n: (n*chance(Z, r, n, cap))[r].astype(np.float32))(n) for n in stats.boot_weights(u, B)); j = i&P['k']
    o = score(P, j, None, w/w.mean(), np.array(W, float)); o.update(population=int(i.sum()), resampled=float(r.mean()), largest_weight=float(w.max()/w.mean()), effective_n=float(w.sum()**2/(w**2).sum())); return o

BAND = [5, 6, 8, 12]
def mix(S, G, cfg):
    """Shares of first exceedances not confirmed, averaged over five concentration bands with the national band shares."""
    O = {}; B = cfg['boot']
    for a in A:
        x, y, m, _ = S[a]; e = x.y1.values >= cfg['exceed_at']; d = e, y.D.values == 0, np.digitize(x.y1.values, BAND), boot(m.PWSID.values, B), (m.water == 'GW').values; ref = lambda V: np.array([V[:, e&(d[2] == b)].sum(1) for b in range(5)])
        def std(V, f, un, bd, R):
            n = np.array([V[:, f&(bd == b)].sum(1) for b in range(5)]); c = np.array([V[:, f&un&(bd == b)].sum(1) for b in range(5)]); h = np.where(n > 0, R, 0.); return (h*c/np.maximum(n, 1e-12)).sum(0)/h.sum(0)
        I = np.ones((1, len(e))); ref0, refB = ref(I), ref(d[3]); nat = (I[:, e&d[1]].sum()/e.sum(), d[3][:, e&d[1]].sum(1)/d[3][:, e].sum(1)); r = dict(national=dict(n=int(e.sum()), above12=float((d[2] == 4)[e].mean()), crude=q(*nat)))
        def row(f, un, bd, V):
            I = np.ones((1, len(f))); c = (I[:, f&un].sum()/f.sum(), V[:, f&un].sum(1)/V[:, f].sum(1)); s = (std(I, f, un, bd, ref0)[0], std(V, f, un, bd, refB)); return dict(n=int(f.sum()), smallest_band=int(min((f&(bd == b)).sum() for b in range(5))), above12=float((bd == 4)[f].mean()), crude=q(*c), standardized=q(*s), crude_minus_national=q(c[0]-nat[0], c[1]-nat[1]), standardized_minus_national=q(s[0]-nat[0], s[1]-nat[1]))
        r['national groundwater'] = row(e&d[4], d[1], d[2], d[3])
        for k, (g, P) in enumerate(G.items(), 1): z, D, _, mm, _ = P['C'][a]; i = np.isfinite(D); r[g] = row(z.y1.values[i] >= AT, D[i] == 0, np.digitize(z.y1.values[i], BAND), np.array(list(stats.boot_weights(mm.PWSID.values[i], B, seed=k))))
        O[a] = r
    return O
def first_limits(P, name):
    """Status of the first results at the 2 ng/L trigger, and points whose first sample would be earlier if non-detects with a limit above 4 ng/L had been kept."""
    L = limits.load(name); m = P['meta']; k = m[['date']].reset_index(); g = L.merge(k, on='ps', suffixes=('','_0')); s = g[g.date < g.date_0].groupby(['ps','date']).a.nunique(); early = m.index.isin(s[s == 2].index.get_level_values(0)); r = g[g.date == g.date_0].pivot(index='ps', columns='a', values=['nd_limit','limit']).reindex(m.index); return r, early
def at_limits(P, name, B):
    r, early = first_limits(P, name); k = P['k']; o = dict(non_detects={}); bad = np.zeros(len(k), bool); full = np.ones(len(k), bool)
    for a in A:
        l, v = r['nd_limit'][a].values, P['f'][a].values; nd = k&(v == 0); assert np.isfinite(l[nd]).all(); o['non_detects'][a] = dict(n=int(nd.sum()), at_most_2=int((nd&(l > 0)&(l <= 2+1e-9)).sum()), above_2=int((nd&(l > 2+1e-9)).sum()), not_given=int((nd&(l == 0)).sum())); bad |= (v < 2-1e-9)&np.isfinite(l)&((l == 0)|(l > 2+1e-9)); t = r['limit'][a].values; full &= (t > 0)&(t <= 2+1e-9)
    D = {**P['D'], 'either': P['D']['PFOS']|P['D']['PFOA']}; tr = P['R']['trigger']; o['missed_by_trigger'] = {a: dict(all=int((k&d&~tr).sum()), limit_unclear=int((k&d&~tr&bad).sum())) for a, d in D.items()}; o['unclear_points'] = int((k&bad).sum()); o['first_sample_moved'] = int((k&early).sum())
    o['limits clear'] = plain(P, k&~bad, B); o['not moved'] = dict(shares=shares(P, k&~early, B), rules=plain(P, k&~early, B)) if (k&early).any() else None
    if name == 'california': o['both limits at most 2'] = plain(P, k&full, B)
    return o

def x13(S, cfg, out):
    B = cfg['boot']; O = {}; W = dict(california=X.frames(california.load()[0])['wells'], states=states.load(), france=france.load()); G = {g: points(w) for g, w in W.items()}; t, h = data.load()
    # A. coverage and complete panels
    n0 = t[t.PFOS.notna()].sort_values('date').drop_duplicates(data.KEY); O['measured'] = {'national': dict(points=len(n0), share={p: float(n0[p].notna().mean()) for p in PFAS})}
    for g, P in G.items(): f = P['f'][P['k']]; y = P['meta'].date.dt.year[P['k']]; O['measured'][g] = dict(points=len(f), share={p: float(f[p].notna().mean()) for p in PFAS}, by_year={int(k): dict(points=len(z), share={p: float(z[p].notna().mean()) for p in PFAS}, complete=float(z[PFAS if g == 'california' else ELEVEN if g == 'france' else EIGHT].notna().all(axis=1).mean())) for k, z in f.groupby(y)}, four_missing=float((f.isna().sum(axis=1) >= 4).mean()))
    f = G['states']['f'][G['states']['k']]; O['measured']['states']['by_state'] = {k: dict(points=len(z), share={p: float(z[p].notna().mean()) for p in PFAS}, complete=float(z[EIGHT].notna().all(axis=1).mean()), only_three=float((z.notna().sum(axis=1) == 3).mean())) for k, z in f.groupby(G['states']['meta'].PWSID[G['states']['k']].str[:2])}
    full = lambda P, c: P['f'][c].notna().all(axis=1).values; ca = full(G['california'], PFAS)
    O['planned'] = {g: plain(P, P['k'], B) for g, P in G.items()}
    O['complete'] = {'california': plain(G['california'], G['california']['k']&ca, B), 'france': plain(G['france'], G['france']['k']&full(G['france'], ELEVEN), B), 'states': plain(G['states'], G['states']['k']&full(G['states'], EIGHT), B), 'states with HFPO-DA': plain(G['states'], G['states']['k']&full(G['states'], NINE), B)}
    w = W['california'].copy(); w[NEW] = np.nan; P9 = points(w); O['california, complete points, four PFAS ignored'] = plain(P9, P9['k']&ca, B); O['complete shares'] = {'california': shares(G['california'], G['california']['k']&ca, B)}; O['model, complete points'] = {}
    for a in A:
        Xn, Y, _ = X.national(t, h, a, cfg); M = [X.gb(Xn, Y, s, cfg) for s in cfg['seeds']]; L = X.lr(Xn, Y); x, D, _, m, _ = G['california']['C'][a]; r = {}
        for nm, i in (('all', np.isfinite(D)), ('complete', np.isfinite(D)&ca)): z = x[i]; r[nm] = X.compare(D[i] == 1, z.y1.values > 0, (z.y1.values > 0)|(z.co_n.values > 0), m.PWSID.values[i], B, np.mean([g.predict_proba(z[X.PORT].values.astype(float))[:, 1] for g in M], 0), L.predict_proba(X.lz(z))[:, 1])
        O['model, complete points'][a] = r
    # B. weights
    O['weighted'], O['weighted, no cap'], O['complete, weighted'] = {}, {}, {}
    for g, c in (('california', PFAS), ('france', ELEVEN)): P = G[g]; e = W[g].date.max(); al = np.ones(len(P['k']), bool); O['weighted'][g] = weighted(P, al, e, c, B); O['weighted, no cap'][g] = weighted(P, al, e, c, B, False); O['complete, weighted'][g] = weighted(P, full(P, c), e, c, B)
    # C to F
    O['mix'] = mix(S, G, cfg); O['limits'] = {g: at_limits(P, g, B) for g, P in G.items()}
    y = states.load_types(); T = {k: points(y[y.typ == k]) for k in ('raw','treated')}; o = W['states']; T['five states, types apart'] = points(pd.concat([o[o.State != 'MI'], y], ignore_index=True)); b = y.assign(p=y.ps.str.rsplit('|', n=1).str[0]); O['types'] = dict(points_with_both=int((b.groupby('p').typ.nunique() > 1).sum()), days_with_both=int((b.groupby(['p','date']).typ.nunique() > 1).sum()), points=int((o.State == 'MI').groupby(o.ps).any().sum()), **{k: dict(shares=shares(P, P['k'], B), rules=plain(P, P['k'], B)) for k, P in T.items()})
    u5 = set(t.PWSID); O['overlap'] = {g: dict(systems=int(z.nunique()), in_ucmr5=int(z.drop_duplicates().isin(u5).sum()), share_of_points=float(z.isin(u5).mean())) for g in ('california','states') for z in [G[g]['meta'].PWSID[G[g]['k']]]}; O['national'] = {}
    from .baseline import rules
    ix = S['PFOS'][0].index.intersection(S['PFOA'][0].index); st = S['PFOS'][2].State.loc[ix].values
    for nm, no in (('all', []), ('without California', ['CA']), ('without all six states', ['CA', *states.KEEP])):
        i = ~np.isin(st, no); r = {}
        for a in A: x, yy, m, _ = S[a]; j = ~m.State.isin(no).values; r[a] = X.x1(x[j], yy.D.values[j].astype(float), m.PWSID.values[j], B)
        Z = {a: (S[a][0].loc[ix][i], S[a][1].D.loc[ix].values[i] == 1) for a in A}; bs = (Z['PFOS'][0].y1.values > 0)|(Z['PFOA'][0].y1.values > 0); an = bs|(Z['PFOS'][0].co_n.values > 0)|(Z['PFOA'][0].co_n.values > 0); D = {a: Z[a][1] for a in A}; D['either'] = D['PFOS']|D['PFOA']; O['national'][nm] = dict(shares=r, rules=rules(bs, an, (Z['PFOS'][0].y1.values >= AT)|(Z['PFOA'][0].y1.values >= AT), D, S['PFOS'][2].PWSID.loc[ix].values[i], B))
    (out/'x_coverage.json').write_text(json.dumps(O, indent=1, allow_nan=False))
