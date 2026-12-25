"""All experiments. Every function writes machine-readable output to results/."""
import json, os, time, numpy as np, pandas as pd
JOBS = int(os.environ.get('JOBS', 4))      # parallel processes; does not change results
from joblib import Parallel, delayed
from src import data, features, stats
from src.models import MODELS, fit_predict, cre_scores
from src.risk import threshold, evaluate
from src.features import add_geo
P = Parallel(n_jobs=JOBS)
def setup(cfg):
    t, h = data.load(); S = {}
    for a in cfg['targets']:
        x, y, m = features.make(t, h, a, cfg); q = t[t[a].notna()].copy(); q['ep'] = q[data.KEY].agg('|'.join, axis=1); q = q[q.ep.isin(x.index)].sort_values(['ep','date','SampleEventCode'])
        q['r'] = q.groupby('ep').cumcount(); d0 = q.groupby('ep').date.transform('first'); q = q[(q.r == 0)|((q.date-d0).dt.days >= cfg['min_gap_days'])]
        Y = q.pivot(index='ep', columns='r', values=a).reindex(x.index).values; S[a] = (x, y, m, Y)
    return S
def gfolds(unit, k, seed):
    u = np.unique(unit); f = np.random.default_rng(seed).permutation(len(u))%k; return f[np.searchsorted(u, unit)]
def wj(o, out, name): (out/name).write_text(json.dumps(o, indent=1, default=float))
def e1(S, cfg, out):
    R = []
    for a, (x, y, m, Y) in S.items():
        band = pd.cut(x.y1, [-1, 0, 4.05, 6, 8, 12, 1e9], labels=['ND','4.0','>4-6','>6-8','>8-12','>12'])
        G = {'all': {'all': np.ones(len(x), bool)}, 'band': {b: (band == b).values for b in band.cat.categories}, 'water': {w: (m.water == w).values for w in ['GW','SW','GU','MX']}, 'size': {s: (m.Size == s).values for s in 'SL'}, 'n_later': {str(k): (m.n_later == k).values for k in (1, 2, 3)}}
        for g, d in G.items():
            for l, i in d.items():
                f = (x.y1 >= cfg['exceed_at']).values[i]; D = y.D.values[i] == 1
                R.append(dict(target=a, group=g, level=l, n=int(i.sum()), index_over=int(f.sum()), later_over=int(D.sum()), over_not_confirmed=int((f&~D).sum()), missed=int((~f&D).sum()), later_trigger=int(y['T'].values[i].sum())))
    r = pd.DataFrame(R); r.to_csv(out/'e1_disagreement.csv', index=False)
    B = {}
    for a, (x, y, m, Y) in S.items():
        f = (x.y1 >= cfg['exceed_at']).values; D = y.D.values == 1; b = [((w*(f&~D)).sum()/(w*f).sum(), (w*(~f&D)).sum()/(w*D).sum()) for w in stats.boot_weights(m.PWSID.values, cfg['boot'])]
        B[a] = dict(systems=int(m.PWSID.nunique()), eps=len(x), no_repeat=int(m.attrs['n_no_repeat']), unconfirmed=float((f&~D).sum()/f.sum()), unconfirmed_ci=stats.ci([q[0] for q in b]), missed=float((~f&D).sum()/D.sum()), missed_ci=stats.ci([q[1] for q in b]))
    wj(B, out, 'e1_summary.json')
VAR = {'full': (), '-CRE': ('cre',), '-co-PFAS': ('co',), '-siblings': ('sib',), '-geography': ('geo',), '-UCMR3 history': ('hist',), '-survey': ('survey',), '-context': ('context',), '-CRE -co-PFAS': ('cre','co'), '-co-PFAS -siblings': ('co','sib'), '-siblings -geography': ('sib','geo'), 'index result only': ('cre','co','sib','geo','hist','survey','context')}
def _cv(a, S, cfg, s, k, names, oc):
    x, y, m, Y = S[a]; f = gfolds(m.PWSID.values, cfg['folds'], s); tr, te = np.flatnonzero(f != k), np.flatnonzero(f == k); return a, oc, s, te, fit_predict(names, x, m, Y, y[oc].values, tr, te, s, cfg, outcome=oc)
def _ab(a, S, cfg, s, k, v):
    x, y, m, Y = S[a]; f = gfolds(m.PWSID.values, cfg['folds'], s); tr, te = np.flatnonzero(f != k), np.flatnonzero(f == k); return a, v, s, te, fit_predict(['cre_gb'], x, m, Y, y.D.values, tr, te, s, cfg, drop=VAR[v])['cre_gb']
def _boot_table(y, cl, Pm, ref, B):
    W = list(stats.boot_weights(cl, B)); full = {k: stats.wap(y, v, np.ones(len(y))) for k, v in Pm.items()}
    bs = {k: np.array([stats.wap(y, v, w) for w in W]) for k, v in Pm.items()}; o = [k for k in Pm if k != ref]; p = stats.holm([stats.boot_p(bs[ref]-bs[k]) for k in o]); r = {}
    for k in Pm: r[k] = dict(ap=full[k], ap_ci=stats.ci(bs[k]))
    for k, q in zip(o, p): r[k].update(diff=full[ref]-full[k], diff_ci=stats.ci(bs[ref]-bs[k]), p_holm=float(q))
    return r
def e2(S, cfg, out):
    J = P(delayed(_cv)(a, S, cfg, s, k, MODELS if oc == 'D' else ['logit_index','logit_full','gbm','cre','cre_gb'], oc) for a in S for oc in 'DT' for s in cfg['seeds'] for k in range(cfg['folds'])); O = {}; R = []
    for a, oc, s, te, p in J:
        for k, v in p.items(): O.setdefault((a, oc, k), {}).setdefault(s, np.empty(len(S[a][0])))[te] = v
    for (a, oc, k), d in O.items():
        for s, v in d.items(): R.append(dict(target=a, outcome=oc, model=k, seed=s, **stats.metrics(S[a][1][oc].values, v)))
    pd.DataFrame(R).to_csv(out/'raw_results.csv', index=False); keys = [(a, oc) for a in S for oc in 'DT']; mean = {k: np.mean(list(d.values()), 0) for k, d in O.items()}
    T = P(delayed(_boot_table)(S[a][1][oc].values, S[a][2].PWSID.values, {k[2]: v for k, v in mean.items() if k[:2] == (a, oc)}, 'cre_gb', cfg['boot']) for a, oc in keys)
    wj({f'{a}|{oc}': t for (a, oc), t in zip(keys, T)}, out, 'e2_statistics.json')
    for a in S: pd.DataFrame({'y': S[a][1].D.values, 'pws': S[a][2].PWSID.values, 'y1': S[a][0].y1.values, **{k[2]: v for k, v in mean.items() if k[:2] == (a, 'D')}}, index=S[a][0].index).round(6).to_csv(out/f'oof_{a}.csv.gz')
    amb = {}
    for a in S:
        i = S[a][0].y1.values <= 0; amb[a] = {k[2]: stats.metrics(S[a][1].D.values[i], v[i]) for k, v in mean.items() if k[:2] == (a, 'D') and k[2] not in ('index_over_mcl','target_detect')}; amb[a]['n'] = int(i.sum()); amb[a]['pos'] = int(S[a][1].D.values[i].sum())
    wj(amb, out, 'e2_nondetect_stratum.json')
def e3(S, cfg, out):
    J = P(delayed(_ab)(a, S, cfg, s, k, v) for a in S for v in VAR for s in cfg['seeds'] for k in range(cfg['folds'])); O = {}
    for a, v, s, te, p in J: O.setdefault((a, v), {}).setdefault(s, np.empty(len(S[a][0])))[te] = p
    T = P(delayed(_boot_table)(S[a][1].D.values, S[a][2].PWSID.values, {v: np.mean(list(O[a, v].values()), 0) for v in VAR}, 'full', cfg['boot']) for a in S); wj(dict(zip(S, T)), out, 'e3_ablation.json')
RM = ['any_pfas','logit_index','logit_full','gbm','cre','cre_gb']
def _crc(a, S, cfg, s, k):
    x, y, m, Y = S[a]; f = gfolds(m.PWSID.values, cfg['folds'], 100+s); te = np.flatnonzero(f == k); ca = np.flatnonzero(f == (k+1)%cfg['folds']); tr = np.flatnonzero((f != k)&(f != (k+1)%cfg['folds']))
    p = fit_predict(RM, x, m, Y, y.D.values, tr, np.r_[ca, te], s, cfg); R = []; n = len(ca); u = m.PWSID.values
    for q in RM:
        for al in cfg['alphas']: t = threshold(p[q][:n], y.D.values[ca], u[ca], al); R.append(dict(target=a, model=q, seed=s, fold=k, alpha=al, **evaluate(p[q][n:], y.D.values[te], u[te], t)))
    for q, sc in (('rule: index > 4', x.y1.values >= cfg['exceed_at']), ('rule: any target detection', x.y1.values > 0)): R.append(dict(target=a, model=q, seed=s, fold=k, alpha=np.nan, **evaluate(sc[te].astype(float), y.D.values[te], u[te], .5)))
    return R
def e4(S, cfg, out): pd.DataFrame(sum(P(delayed(_crc)(a, S, cfg, s, k) for a in S for s in cfg['seeds'] for k in range(cfg['folds'])), [])).to_csv(out/'e4_risk_control.csv', index=False)
def _region(a, S, cfg, r, names):
    x, y, m, Y = S[a]; te = np.flatnonzero((m.Region == r).values); tr = np.flatnonzero((m.Region != r).values); yy = y.D.values
    if yy[te].sum() < 10: return []
    p = fit_predict(names, x, m, Y, yy, tr, te, 0, cfg); return [dict(target=a, region=r, model=k, n=len(te), pos=int(yy[te].sum()), **stats.metrics(yy[te], v)) for k, v in p.items()]
def _state(a, S, cfg, k, s=0, K=10):
    x, y, m, Y = S[a]; st = m.State.values; f = gfolds(st, K, 7+s); te, tr = np.flatnonzero(f == k), np.flatnonzero(f != k); yy = y.D.values; N = ['logit_full','gbm','cre_gb']; oof = {q: np.full(len(x), np.nan) for q in N}; g = gfolds(st[tr], 5, 50+s)
    for j in range(5):
        c = tr[g == j]; p = fit_predict(N, x, m, Y, yy, tr[g != j], c, s, cfg)
        for q in N: oof[q][c] = p[q]
    p = fit_predict(N, x, m, Y, yy, tr, te, s, cfg); R = []
    for q in N:
        for unit, u in (('system', m.PWSID.values), ('state', st)):
            for al in cfg['alphas']:
                t = threshold(oof[q][tr], yy[tr], u[tr], al); fl = p[q] >= t
                for z in np.unique(st[te]):
                    i = st[te] == z; pos = i&(yy[te] == 1); R.append(dict(target=a, model=q, unit=unit, alpha=al, seed=s, state=z, n=int(i.sum()), pos=int(pos.sum()), missed=int((pos&~fl).sum()), followed=int((i&fl).sum())))
    return R
def e5(S, cfg, out):
    N = ['logit_index','logit_full','rf','gbm','cre','cre_gb']; pd.DataFrame(sum(P(delayed(_region)(a, S, cfg, r, N) for a in S for r in sorted(S[a][2].Region.unique())), [])).to_csv(out/'e5_region.csv', index=False)
    pd.DataFrame(sum(P(delayed(_state)(a, S, cfg, k, s) for a in S for s in cfg['seeds'][:3] for k in range(10)), [])).to_csv(out/'e5_state_risk.csv', index=False)
def e6(S, cfg, out, cut='2024-06-30'):
    t, _ = data.load(); R = []; c = pd.Timestamp(cut)
    for a, (x, y, m, Y) in S.items():
        q = t[t[a].notna()]; last = q.assign(ep=q[data.KEY].agg('|'.join, axis=1)).groupby('ep').date.max().reindex(x.index); te = np.flatnonzero((m.date > c).values); own = set(m.PWSID.values[te]); tr = np.flatnonzero((last <= c).values & ~m.PWSID.isin(own).values)
        yy = y.D.values; u = m.PWSID.values
        for s in cfg['seeds']:
            g = gfolds(u[tr], 5, s); fi, ca = tr[g > 0], tr[g == 0]; N = ['logit_index','logit_full','rf','gbm','cre','cre_gb']; pr = fit_predict(N, x, m, Y, yy, fi, np.r_[ca, te], s, cfg); n = len(ca)
            for k, v in pr.items():
                b = dict(target=a, model=k, seed=s, n_train=len(fi), n_test=len(te), pos_test=int(yy[te].sum()), **stats.metrics(yy[te], v[n:])); 
                for al in cfg['alphas']: e = evaluate(v[n:], yy[te], u[te], threshold(v[:n], yy[ca], u[ca], al)); b[f'miss_{al}'], b[f'follow_{al}'] = e['miss_unit'], e['followup']
                R.append(b)
    pd.DataFrame(R).to_csv(out/'e6_temporal.csv', index=False)
def _sib(x, first, lv):
    """First results of other entry points of the system dated on or before that of the entry point, censored at lv."""
    s = first.sort_values('date'); r = {}
    for _, q in s.groupby('PWSID', sort=False):
        dt, v, e = q.date.values, np.where(q.y1.values < lv, 0., q.y1.values), q.index; k = np.searchsorted(dt, dt, side='right')
        for i in range(len(q)): w = np.delete(v[:k[i]], i); r[e[i]] = (len(w), w.max(), w.mean(), (w > 0).mean()) if len(w) else (0, 0., 0., 0.)
    return pd.DataFrame.from_dict(r, orient='index', columns=['sib_n','sib_max','sib_mean','sib_frac']).reindex(x.index)
def _rob(a, S, cfg, s, k, kind, lv, first=None):
    x, y, m, Y = S[a]; f = gfolds(m.PWSID.values, cfg['folds'], s); te = np.flatnonzero(f == k); tr = np.flatnonzero(f != k); r = np.random.default_rng(1000*s+k); xt = None; cc = ['y1','co_max','co_sum']+[c for c in x if c.startswith('c_')]
    if kind == 'train_fraction': u = np.unique(m.PWSID.values[tr]); tr = tr[np.isin(m.PWSID.values[tr], r.choice(u, int(lv*len(u)), replace=False))]
    elif kind == 'lab_error_cv':
        xt = x.copy().astype(float); e = r.normal(0, lv, len(x)); xt['y1'] *= np.exp(e); xt.loc[xt.y1 < 4, 'y1'] = 0; xt['y1_det'] = (xt.y1 > 0)*1.
        for c in cc[3:]: xt[c] *= np.exp(r.normal(0, lv, len(x)))
        C = xt[cc[3:]]; xt['co_max'], xt['co_sum'], xt['co_n'] = C.max(axis=1), C.sum(axis=1), (C > 0).sum(axis=1)
    elif kind == 'reporting_limit': 
        xt = x.copy().astype(float); xt.loc[xt.y1 < lv, 'y1'] = 0; xt['y1_det'] = (xt.y1 > 0)*1.
        for c in cc[3:]: xt.loc[xt[c] < lv, c] = 0
        for c, v in _sib(x, first, lv).items(): xt[c] = v      # protocol 9: earlier first results of the same system are censored too; location rates are not
        C = xt[cc[3:]]; xt['co_max'], xt['co_sum'], xt['co_n'] = C.max(axis=1), C.sum(axis=1), (C > 0).sum(axis=1)
    return a, kind, lv, s, te, fit_predict(['logit_index','logit_full','gbm','cre_gb'], x, m, Y, y.D.values, tr, te, s, cfg, xte=xt)
def e7(S, cfg, out):
    L = [('train_fraction', v) for v in (.05, .1, .25, .5, 1.)]+[('lab_error_cv', v) for v in (.1, .2, .3)]+[('reporting_limit', v) for v in (5., 6., 8.)]
    t, _ = data.load(); F = {a: t[t[a].notna()].sort_values(data.KEY+['date','SampleEventCode']).assign(ep=lambda z: z[data.KEY].agg('|'.join, axis=1), y1=lambda z: z[a]).drop_duplicates('ep').set_index('ep')[['PWSID','date','y1']] for a in S}
    J = P(delayed(_rob)(a, S, cfg, s, k, *l, F[a]) for a in S for l in L for s in cfg['seeds'][:3] for k in range(cfg['folds'])); O = {}; R = []
    for a, kd, lv, s, te, p in J:
        for q, v in p.items(): O.setdefault((a, kd, lv, s, q), np.empty(len(S[a][0])))[te] = v
    for (a, kd, lv, s, q), v in O.items(): R.append(dict(target=a, kind=kd, level=lv, seed=s, model=q, **stats.metrics(S[a][1].D.values, v)))
    pd.DataFrame(R).to_csv(out/'e7_robustness.csv', index=False)
def e8(S, cfg, out):
    from itertools import combinations
    R = []
    for a, (x, y, m, Y) in S.items():
        i = (~np.isnan(Y)).sum(1) == 4; Z, u = Y[i][:, :4], m.PWSID.values[i]; W = list(stats.boot_weights(u, cfg['boot'])); fr = {}
        for k in (1, 2, 3, 4):
            c = list(combinations(range(4), k)); fr['any>=12', k] = np.mean([Z[:, j].max(1) >= cfg['trigger'] for j in c], 0); fr['mean>=12', k] = np.mean([Z[:, j].mean(1) >= cfg['trigger'] for j in c], 0); fr['mean>4', k] = np.mean([Z[:, j].mean(1) >= cfg['exceed_at'] for j in c], 0)
        for (r, k), v in fr.items(): b = fr[r, 1]; R.append(dict(target=a, rule=r, samples=k, n_ep=int(i.sum()), n_pws=len(set(u)), rate=v.mean(), expected_ep=v.sum(), ci=stats.ci([(w*v).sum()/w.sum() for w in W]), ratio=v.sum()/b.sum(), ratio_ci=stats.ci([(w*v).sum()/(w*b).sum() for w in W])))
    wj(R, out, 'e8_trigger.json')
def e10(S, cfg, out):
    R = []; x, y, m, Y = S['PFOS']; f = gfolds(m.PWSID.values, 5, 0); tr, te = np.flatnonzero(f), np.flatnonzero(f == 0)
    for k in MODELS[3:]: t = time.perf_counter(); fit_predict([k], x, m, Y, y.D.values, tr, te, 0, cfg); R.append(dict(model=k, seconds=time.perf_counter()-t, n_train=len(tr), n_test=len(te)))
    _, _, c = cre_scores(add_geo(x, m, tr), Y, tr, te, 0, cfg); wj(dict(runtime=R, cre_params_PFOS=list(c.p)), out, 'e10_runtime.json')
STAGES = dict(e1=e1, e2=e2, e3=e3, e4=e4, e5=e5, e6=e6, e7=e7, e8=e8, e10=e10)
def e9(S, cfg, out):
    """Error analysis of gradient boosting (seed-averaged out-of-fold scores) and sensitivity of the headline rates. Needs e2."""
    O = {}
    for a, (x, y, m, Y) in S.items():
        p = pd.read_csv(out/f'oof_{a}.csv.gz', index_col=0).reindex(x.index)['gbm'].values; D = y.D.values == 1; n = D.sum(); t = np.sort(p[D])[int(np.floor(.1*n))]; f = p >= t; miss = D&~f; lm = y.late_mean.values
        feat = {'index non-detect': x.y1.values <= 0, 'no PFAS detected in index sample': (x.y1.values <= 0)&(x.co_n.values == 0), 'no detecting sibling': x.sib_max.values <= 0, 'later mean 4-6 ng/L': (lm >= cfg['exceed_at'])&(lm < 6), 'single later sample': m.n_later.values == 1, 'groundwater': (m.water == 'GW').values, 'small system': (m.Size == 'S').values}
        r = dict(followup=float(f.mean()), n_miss=int(miss.sum()), n_caught=int((D&f).sum()), share_missed={k: float(v[miss].mean()) for k, v in feat.items()}, share_caught={k: float(v[D&f].mean()) for k, v in feat.items()})
        z = pd.Series(lm[(x.y1.values >= cfg['exceed_at'])&~D]); r['unconfirmed_later_zero'] = float((z == 0).mean()); r['unconfirmed_n'] = len(z)
        S_ = {}
        for nm, thr in (('4.05', 4.05), ('5', 5.), ('6', 6.), ('8', 8.), ('12', 12.)):
            i1, l1 = x.y1.values >= thr, lm >= thr; S_[nm] = dict(index_over=int(i1.sum()), later_over=int(l1.sum()), unconfirmed=float((i1&~l1).sum()/i1.sum()), missed=float((~i1&l1).sum()/l1.sum()))
        r['threshold_sensitivity'] = S_; c = Y[(~np.isnan(Y)).sum(1) == 4][:, :4]; r['four_sample_symmetry'] = {f'sample {j+1} as index': (lambda i1, l1: dict(unconfirmed=float((i1&~l1).sum()/i1.sum()), missed=float((~i1&l1).sum()/l1.sum())))(c[:, j] >= 4.05, np.delete(c, j, 1).mean(1) >= 4.05) for j in range(4)}
        both = (Y[:, 0] > 0)&(np.nan_to_num(Y[:, 1]) > 0); d = np.log(Y[both, 1]/Y[both, 0]); r['pairs_both_detected'] = int(both.sum()); r['median_abs_fold_change'] = float(np.exp(np.median(np.abs(d)))); r['share_change_over_30pct'] = float((np.abs(Y[both, 1]/Y[both, 0]-1) > .3).mean())
        u = pd.DataFrame({'p': m.PWSID.values, 'i': x.y1.values >= 4.05, 'l': D}).groupby('p').any(); r['system_level'] = dict(index_over=int(u.i.sum()), later_over=int(u.l.sum()), unconfirmed=float((u.i&~u.l).sum()/u.i.sum()), missed=float((~u.i&u.l).sum()/u.l.sum()))
        O[a] = r
    wj(O, out, 'e9_errors.json')
STAGES['e9'] = e9
def e11(S, cfg, out):
    """Miss rate at matched follow-up workload: simple rules against boosting (seed-averaged out-of-fold scores). Added after E4; exploratory."""
    O, Cv = {}, []
    for a, (x, y, m, Y) in S.items():
        q = pd.read_csv(out/f'oof_{a}.csv.gz', index_col=0).reindex(x.index); D = y.D.values == 1; N = len(D); W = np.array(list(stats.boot_weights(m.PWSID.values, cfg['boot']))); r = {}
        rules = {'index_over_mcl': x.y1.values >= cfg['exceed_at'], 'target_detect': x.y1.values > 0, 'any_pfas': (x.y1.values > 0)|(x.co_n.values > 0), 'any_pfas_or_sibling': (x.y1.values > 0)|(x.co_n.values > 0)|(x.sib_max.values > 0)}
        miss = lambda f: (W@(D&~f))/(W@D)
        for k, f in rules.items():
            b = miss(f); r[k] = dict(followup=float(f.mean()), miss=float((D&~f).sum()/D.sum()), miss_ci=stats.ci(b))
            for g in ('gbm','logit_full'):
                s = q[g].values; h = np.zeros(N, bool); h[np.argsort(-s, kind='mergesort')[:f.sum()]] = True; c = miss(h); r[k][g] = dict(miss=float((D&~h).sum()/D.sum()), miss_ci=stats.ci(c), diff=float((D&~h).sum()/D.sum()-(D&~f).sum()/D.sum()), diff_ci=stats.ci(c-b), p=stats.boot_p(c-b))
        O[a] = r
        for g in ('gbm','logit_full','logit_index','cre'):
            o = np.argsort(-q[g].values, kind='mergesort'); c = 1-np.cumsum(D[o])/D.sum()
            for w in np.r_[np.arange(.02, .1, .005), np.arange(.1, .61, .02)]: Cv.append(dict(target=a, model=g, followup=w, miss=c[int(w*N)-1]))
    wj(O, out, 'e11_matched_workload.json'); pd.DataFrame(Cv).to_csv(out/'e11_curves.csv', index=False)
STAGES['e11'] = e11
def e12(S, cfg, out):
    """Reviewer-driven checks of the any-PFAS rule: random extra follow-up, subgroups, less noisy outcomes, single co-occurring PFAS. Exploratory."""
    O = {}
    for a, (x, y, m, Y) in S.items():
        D = y.D.values == 1; tgt = x.y1.values > 0; any_ = tgt|(x.co_n.values > 0); W = np.array(list(stats.boot_weights(m.PWSID.values, cfg['boot']))); r = {}
        def cmp(i):
            """Any-PFAS rule against target-detected plus the same number of extra entry points drawn at random (expected value)."""
            w = W[:, i]; d, t, f = D[i], tgt[i], any_[i]; g = lambda v: (np.atleast_2d(v)@(d&~f)/(np.atleast_2d(v)@d), np.atleast_2d(v)@(d&~t)/(np.atleast_2d(v)@d)*(1-(np.atleast_2d(v)@(f&~t))/(np.atleast_2d(v)@~t)))
            p, q = g(np.ones(i.sum())); P_, Q_ = g(w); ok = np.isfinite(P_)&np.isfinite(Q_); return dict(n=int(i.sum()), pos=int(d.sum()), followup=float(f.mean()), miss_target_only=float((d&~t).sum()/d.sum()), miss_any=float(p[0]), miss_any_ci=stats.ci(P_[ok]), miss_random=float(q[0]), diff=float(p[0]-q[0]), diff_ci=stats.ci((P_-Q_)[ok]))
        G = {'all': np.ones(len(D), bool), 'three later samples': m.n_later.values == 3, 'one later sample': m.n_later.values == 1, 'groundwater': (m.water == 'GW').values, 'surface water': (m.water == 'SW').values, 'small systems': (m.Size == 'S').values, 'large systems': (m.Size == 'L').values, 'first sampled 2023': (m.date.dt.year == 2023).values, 'first sampled 2024 or later': (m.date.dt.year >= 2024).values}
        r['groups'] = {k: cmp(i) for k, i in G.items()}; nd = ~tgt; base = D[nd].mean(); r['single'] = {}
        for p in data.PFAS:
            if p == a: continue
            c = x[f'c_{p}'].values > 0; k = c&nd
            if k.sum() >= 20: r['single'][p] = dict(n_nd_with=int(k.sum()), later_rate=float(D[k].mean()), relative=float(D[k].mean()/D[nd&~c].mean()), miss_if_added=float((D&~(tgt|c)).sum()/D.sum()), followup_if_added=float((tgt|c).mean()))
        r['nd_base_rate'] = float(base); O[a] = r
    wj(O, out, 'e12_rule_checks.json')
STAGES['e12'] = e12

def e13(S, cfg, out):
    """Why first exceedances are confirmed less often in surface water: crude, with one later sample per entry point, and standardised to the pooled index concentrations. Exploratory."""
    O = {}
    for a, (x, y, m, Y) in S.items():
        f = x.y1.values >= cfg['exceed_at']; w = m.water.values; W = np.array(list(stats.boot_weights(m.PWSID.values, cfg['boot']))); D = y.D.values == 1
        L = np.where(np.isfinite(Y[:, 1:]), np.nan_to_num(Y[:, 1:]) < cfg['exceed_at'], np.nan); one = np.nanmean(L, axis=1)
        band = np.digitize(x.y1.values, [5, 6, 8, 12]); G = (f&(w == 'GW'), f&(w == 'SW')); wm = lambda V, v, i: V[:, i]@v[i]/np.maximum(V[:, i].sum(1), 1e-12)
        def std(V, v, i):
            r = 0; tot = V[:, f].sum(1)
            for b in range(5): r = r+V[:, f&(band == b)].sum(1)/tot*wm(V, v, i&(band == b))
            return r
        r = dict(n_gw=int(G[0].sum()), n_sw=int(G[1].sum()), median_index_gw=float(np.median(x.y1.values[G[0]])), median_index_sw=float(np.median(x.y1.values[G[1]])), min_cell=int(min((i&(band == b)).sum() for i in G for b in range(5))))
        I = np.ones((1, len(D)))
        for k, fn, v in [('mean_outcome', wm, (~D).astype(float)), ('single_later', wm, one), ('single_later_standardised', std, one)]:
            p = [float(fn(I, v, i)[0]) for i in G]; B = [fn(W, v, i) for i in G]; r[k] = dict(gw=p[0], gw_ci=stats.ci(B[0]), sw=p[1], sw_ci=stats.ci(B[1]), diff=p[1]-p[0], diff_ci=stats.ci(B[1]-B[0]))
        O[a] = r
    wj(O, out, 'e13_source_water.json')
STAGES['e13'] = e13

def _ext():
    from src import california, states; from experiments import external as X
    w, d = california.load(); return X, X.frames(w), d, states.load(), data.load()
def x1(S, cfg, out): X, W, d, s, (t, h) = _ext(); X.confirm(W, t, h, cfg, out)          # tests C1 to C4, California
def x2(S, cfg, out): X, W, d, s, (t, h) = _ext(); X.estimate(W, d, cfg, out)             # estimates X1 to X5, California
def x3(S, cfg, out): X, W, d, s, (t, h) = _ext(); X.states(s, t, h, cfg, out)            # five other states
def x4(S, cfg, out): X, W, d, s, (t, h) = _ext(); X.extra(W, s, t, h, cfg, out); X.population(t, h, cfg, out)
STAGES.update(x1=x1, x2=x2, x3=x3, x4=x4)
def x5(S, cfg, out): from src import france as F; from experiments.france import france; t, h = data.load(); france(F.load(), t, h, cfg, out)      # tests F1 to F3, France
def x6(S, cfg, out): from src import california; from src.data import PROC; from experiments.france import mechanism; X, W, d, s, _ = _ext(); mechanism(W['wells'], pd.read_csv(PROC/'california_chemistry.csv.gz', parse_dates=['date']), cfg, out)      # test M1
STAGES.update(x5=x5, x6=x6)
def x7(S, cfg, out): from src import france as F; from src.data import PROC; from experiments.practice import practice; X, W, d, s, (t, h) = _ext(); practice(W['wells'], F.load(), pd.read_csv(PROC/'california_chemistry.csv.gz', parse_dates=['date']), t, h, cfg, out)      # protocol 4
STAGES.update(x7=x7)
from experiments.describe import x8; STAGES.update(x8=x8)
from experiments.trigger import x9; STAGES.update(x9=x9)      # protocol 5
from experiments.treatment import x10; STAGES.update(x10=x10)      # protocol 6
from experiments.baseline import x11; STAGES.update(x11=x11)      # protocol 7, exploratory
from experiments.batches import x12; STAGES.update(x12=x12)      # protocol 8 A, exploratory
from experiments.matched import e14; STAGES.update(e14=e14)      # protocol 8 B, exploratory; needs e2
from experiments.coverage import x13; STAGES.update(x13=x13)      # protocol 10, exploratory
from experiments.within import x14; STAGES.update(x14=x14)      # protocol 11, exploratory
from experiments.agreement import x15; STAGES.update(x15=x15)      # restatement of saved counts after review 10; needs e1, x2, x3, x5, x8, x14
from experiments.dates import x16; STAGES.update(x16=x16)      # check of the data dates, added in the final check
