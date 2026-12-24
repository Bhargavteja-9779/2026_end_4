"""External validation on California wells (supplementary/PROTOCOL_2_external.md). Models are trained only on national data without California systems."""
import json, os, numpy as np, pandas as pd
JOBS = int(os.environ.get('JOBS', 4))      # parallel processes; does not change results
from joblib import Parallel, delayed
from lightgbm import LGBMClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from src import california, features, stats
from src.data import PFAS
from src.risk import threshold, evaluate
from experiments.batches import wmed
PORT = ['y1','y1_det','co_n','co_max','co_sum']+[f'c_{p}' for p in PFAS]+['sib_n','sib_max','sib_mean','sib_frac','gw','large','sin','cos']
A = ('PFOS','PFOA'); AT = 4.05; TG = (.05, .1, .2)

def table(w, target, censor, horizon=1095, gap=30, at=AT):
    """Index features and quarter-averaged later outcome for one target. Points without a later sample are kept with D = NaN."""
    w = w[w.PFOS.notna()&w.PFOA.notna()].sort_values(['ps','date']).copy()
    if censor:
        for p, r in california.MRL.items(): w[p] = w[p].where(w[p].isna()|(w[p] >= r), 0.)
    w['d0'] = w.groupby('ps').date.transform('first'); f = w.drop_duplicates('ps').set_index('ps'); d = (w.date-w.d0).dt.days
    l = w[(d >= gap)&(d <= horizon)].assign(q=lambda z: z.date.dt.to_period('Q')); q = l.groupby(['ps','q'])[target].mean(); late = q.groupby('ps').mean().reindex(f.index)
    x = pd.DataFrame(index=f.index); x['y1'] = f[target]; x['y1_det'] = (x.y1 > 0).astype(int); C = f[[p for p in PFAS if p != target]].fillna(0)
    x['co_n'], x['co_max'], x['co_sum'] = (C > 0).sum(axis=1), C.max(axis=1), C.sum(axis=1)
    for p in PFAS: x[f'c_{p}'] = 0. if p == target else C[p]
    r = {}
    for _, g in f.sort_values('date').groupby('PWSID', sort=False):
        dt, v, e = g.date.values, g[target].values, g.index; k = np.searchsorted(dt, dt, side='right')
        for i in range(len(g)): m = np.delete(v[:k[i]], i); r[e[i]] = (len(m), m.max(), m.mean(), (m > 0).mean()) if len(m) else (0, 0., 0., 0.)
    x[['sib_n','sib_max','sib_mean','sib_frac']] = pd.DataFrame.from_dict(r, orient='index').reindex(x.index).values
    x['gw'] = f.typ.isin(['WL','SP']).astype(int); x['large'] = (pd.to_numeric(f['pop'], errors='coerce') > 10000).astype(int); y = 2*np.pi*f.date.dt.dayofyear/365.25; x['sin'], x['cos'] = np.sin(y), np.cos(y)
    D = (late >= at).astype(float).where(late.notna()); return x, D.values, late.values, f[['PWSID','date','pop','typ']], q.groupby('ps').size().reindex(f.index).fillna(0).values

def national(t, h, target, cfg):
    x, y, m = features.make(t, h, target, cfg); k = (m.State != 'CA').values; return x.loc[k, PORT], y.D.values[k], m.PWSID.values[k]
gb = lambda x, y, s, cfg: LGBMClassifier(random_state=s, n_jobs=1, verbose=-1, **cfg['lgbm']).fit(x.values.astype(float), y)
lz = lambda x: np.column_stack([np.log1p(x.y1), x.y1_det]).astype(float)
lr = lambda x, y: make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(lz(x), y)
def top(s, k, seed=0): f = np.zeros(len(s), bool); f[np.lexsort((np.random.default_rng(seed).random(len(s)), -s))[:k]] = True; return f

def upto(s, w, total, seed=0):
    """Points in order of score until their summed weight reaches the total; the same as top() for equal weights."""
    o = np.lexsort((np.random.default_rng(seed).random(len(s)), -s)); f = np.zeros(len(s), bool); f[o[:np.searchsorted(np.cumsum(w[o]), total*(1-1e-12))+1]] = True; return f
def compare(D, tgt, any_, unit, B, score=None, base=None, wt=None):
    """C1 to C3 on one table with optional sampling weights."""
    wt = np.ones(len(D)) if wt is None else wt; W = np.array(list(stats.boot_weights(unit, B)))*wt; I = wt[None]; o = dict(n=len(D), systems=int(len(set(unit))), pos=int(D.sum()))
    ms = lambda V, f: V@(D&~f)/(V@D); rnd = lambda V: ms(V, tgt)*(1-(V@(any_&~tgt))/(V@~tgt)); q = lambda p, d: dict(est=float(p), ci=stats.ci(d[np.isfinite(d)]), p=stats.boot_p(d[np.isfinite(d)]))
    o.update(followup_target=float((I@tgt)[0]/I.sum()), followup_any=float((I@any_)[0]/I.sum()), miss_target=q(ms(I, tgt)[0], ms(W, tgt)), miss_any=q(ms(I, any_)[0], ms(W, any_)), miss_random=float(rnd(I)[0]), C1=q(ms(I, any_)[0]-rnd(I)[0], ms(W, any_)-rnd(W)))
    if score is not None:
        g = upto(score, wt, wt[any_].sum()); o['followup_model'] = float((I@g)[0]/I.sum()); o['miss_model'] = q(ms(I, g)[0], ms(W, g)); o['C3'] = q(ms(I, g)[0]-ms(I, any_)[0], ms(W, g)-ms(W, any_)); d = D.astype(float); P = Parallel(n_jobs=JOBS)
        a = np.array(P(delayed(lambda w: (stats.wap(d, score, w), stats.wap(d, base, w)))(w) for w in W)); a0, b0 = stats.wap(d, score, wt), stats.wap(d, base, wt); o['ap_model'], o['ap_index'], o['C2'] = q(a0, a[:, 0]), q(b0, a[:, 1]), q(a0-b0, a[:, 0]-a[:, 1])
        r = stats.metrics(d, score); o['auroc_model'], o['brier_model'], o['cal_slope'] = r['auroc'], r['brier'], r['cal_slope']; o['auroc_index'] = stats.metrics(d, base)['auroc']
    return o
def x1(x, D, unit, B, at=AT):
    k = np.isfinite(D); e, D, u = x.y1.values[k] >= at, D[k] == 1, unit[k]; W = np.array(list(stats.boot_weights(u, B)))
    return dict(n=int(k.sum()), systems=int(len(set(u))), index_over=int(e.sum()), later_over=int(D.sum()), unconfirmed=float((e&~D).sum()/e.sum()), unconfirmed_ci=stats.ci(W@(e&~D)/(W@e)), missed=float((~e&D).sum()/D.sum()), missed_ci=stats.ci(W@(~e&D)/(W@D)))
def ipw(x, D, m):
    r = np.isfinite(D); Z = np.column_stack([np.log1p(x.y1), x.y1_det, np.log1p(x.co_sum), x.co_n > 0, x.large, *[m.date.dt.year == k for k in range(2020, 2027)]]).astype(float)
    p = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(Z, r).predict_proba(Z)[:, 1]; w = 1/p[r]; w = np.minimum(w, np.quantile(w, .99)); return w/w.mean()

def confirm(W, t, h, cfg, out):
    O = {}; C4 = []
    for a in A:
        X, Y, U = national(t, h, a, cfg); M = [gb(X, Y, s, cfg) for s in cfg['seeds']]; L = lr(X, Y); o = {'train': dict(n=len(X), systems=int(len(set(U))))}
        for nm, w in W.items():
            x, D, late, m, nq = table(w, a, True); r = np.isfinite(D); d = D[r] == 1; xr, u = x[r], m.PWSID.values[r]; sc = np.mean([g.predict_proba(xr[PORT].values.astype(float))[:, 1] for g in M], 0); bs = L.predict_proba(lz(xr))[:, 1]
            tg, an = xr.y1.values > 0, (xr.y1.values > 0)|(xr.co_n.values > 0); o[nm] = compare(d, tg, an, u, cfg['boot'], sc, bs)
            if nm == 'wells':
                o['wells_ipw'] = compare(d, tg, an, u, cfg['boot'], sc, bs, ipw(x, D, m)); T, N = x.y1.values > 0, (x.co_n.values > 0)
                o['resampled'] = {k: dict(n=int(i.sum()), share=float(r[i].mean())) for k, i in {'target detected': T, 'other PFAS only': ~T&N, 'none detected': ~T&~N}.items()}
                for s in cfg['seeds']:
                    un = np.unique(U); f = np.random.default_rng(s).permutation(len(un))%5; f = f[np.searchsorted(un, U)]; g = gb(X[f > 0], Y[f > 0], s, cfg); cs = g.predict_proba(X[f == 0].values.astype(float))[:, 1]; p = g.predict_proba(xr[PORT].values.astype(float))[:, 1]
                    for al in TG: C4.append(dict(target=a, kind='national', seed=s, alpha=al, **evaluate(p, d, u, threshold(cs, Y[f == 0], U[f == 0], al))))
                cu = np.unique(u)
                for s in range(20):
                    hlf = np.random.default_rng(s).permutation(len(cu)) < len(cu)//2; c = hlf[np.searchsorted(cu, u)]
                    for al in TG: C4.append(dict(target=a, kind='recalibrated', seed=s, alpha=al, **evaluate(sc[~c], d[~c], u[~c], threshold(sc[c], d[c], u[c], al))))
        O[a] = o
    for nm in ('wells','wells_ipw','points'):
        for c in ('C1','C2','C3'):
            if all(nm in O[a] for a in A):
                for a, p in zip(A, stats.holm([O[a][nm][c]['p'] for a in A])): O[a][nm][c]['p_holm'] = float(p)
    (out/'x_confirmatory.json').write_text(json.dumps(O, indent=1)); pd.DataFrame(C4).to_csv(out/'x_risk_transport.csv', index=False)

def _cv(x, y, u, cfg, seeds):
    P = []
    for s in seeds:
        un = np.unique(u); f = np.random.default_rng(s).permutation(len(un))%5; f = f[np.searchsorted(un, u)]; p = np.empty(len(y))
        for k in range(5): p[f == k] = gb(x[f != k], y[f != k], s, cfg).predict_proba(x[f == k].values.astype(float))[:, 1]
        P.append(p)
    return np.mean(P, 0)
def quarters(w, a): z = w[w[a].notna()].assign(q=lambda z: z.date.dt.year*4+z.date.dt.quarter); return z.groupby(['PWSID','ps','q'])[a].mean().reset_index()
def _span(z): t = z[z.k < 8].pivot(index='ps', columns='k', values='q'); d = (t[7]-t[3]).values; return dict(median=float(np.median(d)), min=int(d.min()), max=int(d.max()), p95=float(np.percentile(d, 95)), share_four=float((d == 4).mean()))      # calendar quarters from the decision to the last of the next four sampled quarters
def estimate(W, dup, cfg, out):
    O = {}; B = cfg['boot']; w = W['wells']
    for a in A:
        o = {}; tb = {c: table(w, a, c) for c in (False, True)}; m = tb[False][3]; u = m.PWSID.values
        o['X1'] = {'native': x1(tb[False][0], tb[False][1], u, B), 'national limits': x1(tb[True][0], tb[True][1], u, B)}; z = table(w, a, False, horizon=395); o['X1']['native, 13 months'] = x1(z[0], z[1], u, B)
        q = quarters(w, a); q['k'] = q.groupby('ps').cumcount(); i0 = w.ps.map(m.date); z = quarters(w[(w.date-i0).dt.days >= 30], a); z['l'] = z.q-z.ps.map(m.date.dt.year*4+m.date.dt.quarter); Q = z[z.l.between(1, 4)].groupby('ps')[a].agg(['mean','size']); r4 = Q[Q['size'] == 4]['mean'].reindex(m.index); o['X1']['native, next four quarters'] = x1(tb[False][0], (r4 >= AT).astype(float).where(r4.notna()).values, u, B)
        # X2: same outcome (native), predictors at native or national limits
        k = np.isfinite(tb[False][1]); D = tb[False][1][k] == 1; uu = u[k]; BW = np.array(list(stats.boot_weights(uu, B))); s = {n: _cv(tb[c][0][k][PORT], D.astype(int), uu, cfg, cfg['seeds'][:3]) for n, c in (('native', False), ('national limits', True))}
        o['X2'] = {n: dict(ap=stats.metrics(D, v)['ap'], auroc=stats.metrics(D, v)['auroc'], miss={str(f): float((D&~top(v, int(f*len(D)))).sum()/D.sum()) for f in (.05, .1, .2, .3, .4)}) for n, v in s.items()}
        o['X2']['diff_miss'] = {str(f): dict(est=o['X2']['native']['miss'][str(f)]-o['X2']['national limits']['miss'][str(f)], ci=stats.ci((BW@(D&~top(s['native'], int(f*len(D))))-BW@(D&~top(s['national limits'], int(f*len(D)))))/(BW@D))) for f in (.1, .2, .3)}
        # X3: same-day pairs and pairs by lag, wells whose mean is at least 4 ng/L, both results detected
        g = w[w[a].notna()].groupby('ps')[a].mean(); hi = set(g[g >= 4].index); d = dup[(dup.a == a)&dup.ps.isin(hi)&(dup.v > 0)]; pr = []
        for ps, z in d.groupby(['ps','date']):
            v = z.v.values
            if len(v) == 2: pr.append((ps[0], np.log(v[1]/v[0]), z.lab.nunique() > 1))
        pr = pd.DataFrame(pr, columns=['ps','d','two_labs']); sd = lambda v: float(np.sqrt(np.mean(np.square(v))/2)); nz = pr[pr.d != 0]
        o['X3'] = {'same_day': dict(pairs=len(pr), identical=int((pr.d == 0).sum()), wells=int(pr.ps.nunique()), sd_log=sd(pr.d), sd_log_excluding_identical=sd(nz.d), median_abs_pct=float(100*np.median(np.exp(np.abs(nz.d))-1)))}; L = []
        for (pw, ps), z in w[w.ps.isin(hi)&(w[a] > 0)].groupby(['PWSID','ps']):
            if len(z) < 2: continue
            v, t = np.log(z[a].values), z.date.values.astype('datetime64[D]').astype(int); i, j = np.triu_indices(len(v), 1); L.append(pd.DataFrame({'pw': pw, 'ps': ps, 'lag': np.abs(t[j]-t[i]), 's': (v[j]-v[i])**2/2, 'same': (z.lab.values[i] == z.lab.values[j])&(z.lab.values[i] > 0)}))
        L = pd.concat(L); L['bin'] = pd.cut(L.lag, [0, 45, 135, 270, 450, 900, 1500, 4000]); c = L.groupby(['bin','pw','ps'], observed=True).s.mean().reset_index()
        def bs(z): e = np.array(list(stats.boot_weights(z.pw.values, B))); m_ = np.sqrt(wmed(z.s.values, np.vstack([np.ones(len(z)), e]))); return dict(sd_log=float(np.sqrt(z.s.mean())), ci=stats.ci(np.sqrt(e@z.s.values/e.sum(1))), median_sd=float(m_[0]), median_ci=stats.ci(m_[1:]))      # median well: protocol 9
        o['X3']['by_lag'] = [dict(lag=[int(b.left), int(b.right)], wells=len(z), **bs(z)) for b, z in c.groupby('bin', observed=True)]
        c = L[L.same].groupby(['bin','pw','ps'], observed=True).s.mean().reset_index(); o['X3']['by_lag_same_lab'] = [dict(lag=[int(b.left), int(b.right)], wells=len(z), **bs(z)) for b, z in c.groupby('bin', observed=True)]; o['X3']['share_pairs_same_lab'] = float(L.same.mean())
        # X4: decisions from the last k of the first four sampled quarters against the mean of the next four
        n = q.groupby('ps').size(); z = q[q.ps.isin(n[n >= 8].index)]; V = z[z.k < 8].pivot(index='ps', columns='k', values=a); sp = _span(z); pu = z.drop_duplicates('ps').set_index('ps').PWSID.reindex(V.index).values; V = V.values; T = V[:, 4:].mean(1) >= AT; E = np.array(list(stats.boot_weights(pu, B))); o['X4'] = dict(n=len(V), systems=int(len(set(pu))), pos=int(T.sum()), span_quarters=sp, by_k={})
        near = (V[:, 4:].mean(1) >= 2)&(V[:, 4:].mean(1) <= 8)
        for kk in (1, 2, 3, 4):
            f = V[:, 4-kk:4].mean(1) >= AT; o['X4']['by_k'][kk] = dict(unconfirmed=float((f&~T).sum()/f.sum()), unconfirmed_ci=stats.ci(E@(f&~T)/(E@f)), missed=float((~f&T).sum()/T.sum()), missed_ci=stats.ci(E@(~f&T)/(E@T)), wrong=float((f != T).mean()), wrong_ci=stats.ci(E@(f != T)/E.sum(1)), wrong_near=float((f != T)[near].mean()), n_near=int(near.sum()))
        e1 = V[:, 3:4].mean(1) >= AT; e4 = V[:, :4].mean(1) >= AT; o['X4']['four_minus_one'] = dict(est=float((e4 != T).mean()-(e1 != T).mean()), ci=stats.ci((E@(e4 != T)-E@(e1 != T))/E.sum(1)))
        # X5: decision bands from half of the systems, checked on the other half
        y1 = tb[False][0].y1.values[k]; un = np.unique(uu); R = []; grid = np.r_[2:20.01:.25]
        for s_ in range(100):
            c = (np.random.default_rng(s_).permutation(len(un)) < len(un)//2)[np.searchsorted(un, uu)]; det = y1 > 0; lo = [g for g in grid if (i := c&det&(y1 < g)).sum() >= 20 and D[i].mean() <= .05]; up = [g for g in grid if (i := c&(y1 >= g)).sum() >= 20 and D[i].mean() >= .95]; l_, u_ = (max(lo) if lo else np.nan), (min(up) if up else np.nan)
            R.append((l_, u_, D[~c&det&(y1 < l_)].mean() if lo else np.nan, D[~c&(y1 >= u_)].mean() if up else np.nan, (det&(y1 >= l_)&(y1 < u_)).sum()/det.sum()))
        R = np.array(R); o['X5'] = dict(lower=[float(v) for v in np.nanpercentile(R[:, 0], [50, 10, 90])], upper=[float(v) for v in np.nanpercentile(R[:, 1], [50, 10, 90])], check_below=float(np.nanmean(R[:, 2])), check_above=float(np.nanmean(R[:, 3])), share_between=float(np.nanmean(R[:, 4])), found=[int(np.isfinite(R[:, 0]).sum()), int(np.isfinite(R[:, 1]).sum())])
        b = pd.cut(y1, [-1, 0, 2, 3, 4.05, 5, 6, 8, 12, 1e9], labels=['ND','<=2','2-3','3-4','>4-5','5-6','6-8','8-12','>12'], right=True); o['curve'] = [dict(band=str(g_), n=int(len(i)), rate=float(D[i].mean()), ci=stats.ci(BW[:, i]@D[i]/np.maximum(BW[:, i].sum(1), 1))) for g_ in b.categories if len(i := np.flatnonzero(b == g_))]
        nd = y1 == 0; X = tb[False][0][k]; anyo = X.co_n.values > 0; o['nd_native'] = dict(n=int(nd.sum()), later=int(D[nd].sum()), with_other=float(D[nd&anyo].mean()), without=float(D[nd&~anyo].mean()), n_with=int((nd&anyo).sum()))
        O[a] = o
    (out/'x_estimates.json').write_text(json.dumps(O, indent=1, default=float))
def frames(w): return {'wells': w[(w.typ == 'WL')&(w.process == 0)], 'points': w[~((w.typ == 'WL')&(w.process == 0))&w.typ.isin(['WL','TP','IN','SP','CH','IG'])]}

PS = [c for c in PORT if c != 'gw']      # the source of the water is not recorded in the five states
def states(w, t, h, cfg, out):
    """C1 to C3 and X1 in five other states (secondary set of the protocol). The national model excludes California and is trained without the systems of the state tested."""
    O = {}; 
    for a in A:
        xn, yn, mn = features.make(t, h, a, cfg); O[a] = {}; Z = []
        for st in [*sorted(w.State.unique()), 'all']:
            if st != 'all':
                k = ~mn.State.isin(['CA', st]).values; x, D, late, m, nq = table(w[w.State == st], a, True); r = np.isfinite(D); xr, d, u = x[r], D[r] == 1, m.PWSID.values[r]; X, Y = xn.loc[k, PS], yn.D.values[k]
                sc = np.mean([gb(X, Y, s, cfg).predict_proba(xr[PS].values.astype(float))[:, 1] for s in cfg['seeds']], 0); bs = lr(X, Y).predict_proba(lz(xr))[:, 1]; Z.append((xr, d, u, sc, bs, table(w[w.State == st], a, False)))
            else: xr = pd.concat([z[0] for z in Z]); d, u, sc, bs = [np.concatenate([z[i] for z in Z]) for i in (1, 2, 3, 4)]
            tg, an = xr.y1.values > 0, (xr.y1.values > 0)|(xr.co_n.values > 0); o = compare(d, tg, an, u, cfg['boot'], sc, bs); o['X1 national limits'] = x1(xr, d.astype(float), u, cfg['boot'])
            if st != 'all': q = Z[-1][5]; o['X1 native'] = x1(q[0], q[1], q[3].PWSID.values, cfg['boot'])
            O[a][st] = o
    (out/'x_states.json').write_text(json.dumps(O, indent=1))

def _err(V, T, pu, B, ks):
    """Error of decisions from the last k of the first columns of V against truth T."""
    E = np.array(list(stats.boot_weights(pu, B))); n = V.shape[1]; o = dict(n=len(V), systems=int(len(set(pu))), pos=int(T.sum()), by_k={}); F = {k: V[:, n-k:].mean(1) >= AT for k in ks}
    for k, f in F.items(): o['by_k'][k] = dict(unconfirmed=float((f&~T).sum()/f.sum()), missed=float((~f&T).sum()/T.sum()), wrong=float((f != T).mean()), wrong_ci=stats.ci(E@(f != T)/E.sum(1)))
    a, b = F[ks[0]] != T, F[ks[-1]] != T; o['last_minus_first'] = dict(est=float(b.mean()-a.mean()), ci=stats.ci((E@b.astype(float)-E@a.astype(float))/E.sum(1))); return o
def extra(W, sw, t, h, cfg, out):
    """Exploratory additions: number of samples in finished water, trigger and number of samples in wells, extra visits per exceedance found, predictor contributions."""
    from itertools import combinations
    O = {}; B = cfg['boot']
    for a in A:
        o = {}; q = quarters(sw, a); q['k'] = q.groupby('ps').cumcount(); n = q.groupby('ps').size()
        z = q[q.ps.isin(n[n >= 8].index)&(q.k < 8)]; V = z.pivot(index='ps', columns='k', values=a); pu = z.drop_duplicates('ps').set_index('ps').PWSID.reindex(V.index).values; V = V.values; o['samples_five_states'] = dict(_err(V[:, :4], V[:, 4:].mean(1) >= AT, pu, B, [1, 2, 3, 4]), span_quarters=_span(z))
        x, y, m = features.make(t, h, a, cfg); u = t[t[a].notna()].copy(); u['ep'] = u[['PWSID','FacilityID','SamplePointID']].agg('|'.join, axis=1); u = u.sort_values(['ep','date']); gap = (u.date-u.groupby('ep').date.transform('first')).dt.days; u = u[(gap == 0)|(gap >= cfg['min_gap_days'])]; u['k'] = u.groupby('ep').cumcount(); c = u.groupby('ep').size(); z = u[u.ep.isin(c[c == 4].index)]; V = z.pivot(index='ep', columns='k', values=a); pu = z.drop_duplicates('ep').set_index('ep').PWSID.reindex(V.index).values; V = V.values; o['samples_national'] = _err(V[:, :2], V[:, 2:].mean(1) >= AT, pu, B, [1, 2])
        # trigger at 12 ng/L in wells with at least eight sampled quarters
        q = quarters(W['wells'], a); q['k'] = q.groupby('ps').cumcount(); n = q.groupby('ps').size(); z = q[q.ps.isin(n[n >= 8].index)&(q.k < 8)]; V = z.pivot(index='ps', columns='k', values=a); pu = z.drop_duplicates('ps').set_index('ps').PWSID.reindex(V.index).values; V = V.values; E = np.array(list(stats.boot_weights(pu, B))); r = {}
        for nm, fn in (('any', lambda v: v.max(1) >= 12), ('mean', lambda v: v.mean(1) >= 12)):
            G = {k: np.mean([fn(V[:, c]) for c in combinations(range(8), k)], 0) for k in (1, 2, 4, 8)}; r[nm] = {k: dict(expected=float(v.sum()), ratio=float(v.sum()/G[1].sum()), ci=stats.ci((E@v)/(E@G[1]))) for k, v in G.items()}
        o['trigger_wells'] = dict(n=len(V), systems=int(len(set(pu))), **r)
        # extra visits per additional exceedance found
        def visits(D, tg, an, un): ex, fd = (an&~tg), (an&~tg&D); w = np.array(list(stats.boot_weights(un, B))); return dict(extra=int(ex.sum()), found=int(fd.sum()), per_found=float(ex.sum()/fd.sum()), ci=stats.ci((w@ex)/np.maximum(w@fd, 1e-9)), per_found_random=float((~tg).sum()/(D&~tg).sum()))
        o['visits'] = {'national': visits(y.D.values == 1, x.y1.values > 0, (x.y1.values > 0)|(x.co_n.values > 0), m.PWSID.values)}
        for nm, w in (('california wells', W['wells']), ('five states', sw)): X, D, _, mm, _ = table(w, a, True); k = np.isfinite(D); o['visits'][nm] = visits(D[k] == 1, X.y1.values[k] > 0, (X.y1.values[k] > 0)|(X.co_n.values[k] > 0), mm.PWSID.values[k])
        # contributions (SHAP values of the national portable model on national data, held-out systems)
        X, Y, U = x[PORT], y.D.values, m.PWSID.values; un = np.unique(U); f = (np.random.default_rng(0).permutation(len(un))%5)[np.searchsorted(un, U)]; S = np.zeros((len(X), len(PORT)))
        for k in range(5): S[f == k] = gb(X[f != k], Y[f != k], 0, cfg).booster_.predict(X[f == k].values.astype(float), pred_contrib=True)[:, :-1]
        nd = x.y1.values == 0; g = {'index result': ['y1','y1_det'], 'other PFAS': [c for c in PORT if c.startswith('c')and c != 'cos'], 'other entry points': [c for c in PORT if c.startswith('sib')], 'context': ['gw','large','sin','cos']}; ab = {k: np.abs(S[:, [PORT.index(c) for c in v]].sum(1)) for k, v in g.items()}; T = sum(ab.values())
        o['shap'] = {nm: {k: float(v[i].sum()/T[i].sum()) for k, v in ab.items()} for nm, i in (('all', np.ones(len(X), bool)), ('target not detected', nd), ('target detected', ~nd))}
        o['shap_compound'] = {p: float(np.abs(S[nd, PORT.index(f'c_{p}')]).mean()) for p in PFAS if p != a}; O[a] = o
    (out/'x_extra.json').write_text(json.dumps(O, indent=1, default=float))

LAB, BLANK = 309, 273      # US dollars of 2022 per sample, EPA Method 537.1 and its field reagent blank: EPA, Economic Analysis of the final PFAS rule (2024), Table 5-17
def visit_cost(v):
    """Laboratory cost per point flagged that later exceeded, one sample per visit. The blank is analysed only when PFAS are detected; the second case charges it wherever the first sample held PFAS, that is on every visit of the rule and on the share of random visits with a detection."""
    f = lambda rule, rnd: dict(rule=rule*v['per_found'], random=rnd*v['random_per_found'], ratio=rule*v['per_found']/(rnd*v['random_per_found']))
    return dict(sample=LAB, blank=BLANK, without_blank=f(LAB, LAB), blank_where_first_sample_held_PFAS=f(LAB+BLANK, LAB+BLANK*v['detected_share']))
def population(t, h, cfg, out):
    """People served by systems with later exceedances, and by systems where every such entry point was missed. Whole-system populations (SDWIS, 2026 Q3); an entry point may supply only part of them."""
    from src.data import PROC
    P = pd.read_csv(PROC/'sdwis_population.csv.gz', dtype={'PWSID': str}); P = P.set_index('PWSID'); c = 'POPULATION_SERVED_COUNT' if 'POPULATION_SERVED_COUNT' in P else 'population'; O = {}; R = []
    for a in A:
        x, y, m = features.make(t, h, a, cfg); D = y.D.values == 1; tg = x.y1.values >= AT; an = (x.y1.values > 0)|(x.co_n.values > 0); R.append(pd.DataFrame({'ep': x.index, 'PWSID': m.PWSID.values, 'State': m.State.values, 'D': D, 'tg': tg, 'an': an}))
    z = pd.concat(R); both = z.groupby('PWSID').apply(lambda g: pd.Series({'later': g.D.any(), 'seen_mcl': (g.D&g.tg).any(), 'seen_any': (g.D&g.an).any()}), include_groups=False); pop = P[c].reindex(both.index)
    f = lambda i: dict(systems=int(i.sum()), people=float(pop[i].sum())); O = dict(matched=float(pop.notna().mean()), all=f(both.later|True), later=f(both.later), missed_mcl=f(both.later&~both.seen_mcl), missed_any=f(both.later&~both.seen_any))
    s = z.groupby(['State','ep']).agg(D=('D','max'), miss=('D', 'size')).reset_index()[['State','ep','D']]; k = z.assign(miss=z.D&~z.tg, ma=z.D&~z.an).groupby(['State','ep'])[['miss','ma']].max().reset_index(); s = s.merge(k); g = s.groupby('State').agg(n=('ep','size'), later=('D','sum'), missed=('miss','sum'), missed_any=('ma','sum')).reset_index(); g.to_csv(out/'x_states_map.csv', index=False)
    e = z.groupby('ep').agg(PWSID=('PWSID','first'), D=('D','max'), tg=('tg','max'), an=('an','max')); q = e.an&~e.tg; f2 = q&e.D; w = np.array(list(stats.boot_weights(e.PWSID.values, cfg['boot'])))      # one visit serves both compounds
    O['visits_either'] = dict(first_over=int(e.tg.sum()), extra=int(q.sum()), found=int(f2.sum()), per_found=float(q.sum()/f2.sum()), ci=stats.ci((w@q.values.astype(float))/np.maximum(w@f2.values.astype(float), 1e-9)), random_per_found=float((~e.tg).sum()/(~e.tg&e.D).sum()), detected_share=float(q.sum()/(~e.tg).sum()))
    O['visits_either']['cost'] = visit_cost(O['visits_either'])
    (out/'x_population.json').write_text(json.dumps(O, indent=1))
