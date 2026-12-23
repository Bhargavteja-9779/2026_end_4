"""Use in practice (supplementary/PROTOCOL_4_use_in_practice.md): a table, local calibration, nitrate as a prompt."""
import json, numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from src import features, stats
from src.risk import threshold, evaluate
from experiments.external import PORT, A, AT, table, national, gb, lr, lz, top
from experiments.france import NOFR, PF, _co
BAND, NUM = ['Not detected','Up to 6','>6 to 12','>12'], ['0','1 or 2','3 or more']
def cell(x): y, n = x.y1.values, x.co_n.values; return np.where(y <= 0, 0, np.where(y <= 6, 1, np.where(y <= 12, 2, 3)))*3+np.where(n <= 0, 0, np.where(n <= 2, 1, 2))
def rates(x, y): c = cell(x); n, k = np.bincount(c, minlength=12), np.bincount(c, np.asarray(y, float), minlength=12); return n, k, (k+.5)/(n+1)
def _q(e, v): return dict(est=float(e), ci=stats.ci(v), p=stats.boot_p(v))
def hand_table(sc, bs, tb, d, u, B):
    f = d.astype(float); V = np.array([[stats.wap(f, s, w) for s in (tb, bs, sc)] for w in stats.boot_weights(u, B)]); e = [stats.wap(f, s, np.ones(len(d))) for s in (tb, bs, sc)]; W = np.array(list(stats.boot_weights(u, B)))
    return dict(ap_table=_q(e[0], V[:, 0]), ap_index=float(e[1]), ap_model=float(e[2]), T1=_q(e[0]-e[1], V[:, 0]-V[:, 1]), minus_model=_q(e[0]-e[2], V[:, 0]-V[:, 2]), observed_expected=dict(est=float(d.sum()/tb.sum()), ci=stats.ci(W@d/(W@tb))))
def local(sc, d, u, R=500):
    P = np.unique(u[d]); cu, k = np.unique(u, return_inverse=True); out = []
    for n in (10, 20, 40, 80):
        if len(P)-n < 20: continue
        for al in (.1, .2):
            r = []
            for s in range(R): c = np.isin(cu, np.random.default_rng(s).choice(P, n, replace=False))[k]; e = evaluate(sc[~c], d[~c], u[~c], threshold(sc[c], d[c], u[c], al)); r.append((e['miss_unit'], e['followup']))
            r = np.array(r); out.append(dict(systems=n, target=al, miss=float(r[:, 0].mean()), miss_range=np.percentile(r[:, 0], [5, 95]).tolist(), workload=float(r[:, 1].mean())))
    return dict(systems_with_exceedance=len(P), results=out)
def prompt(w, chem, a, cfg):
    z = w[w[a].notna()].sort_values(['date','ps']); c = chem.loc[chem.nitrate.notna(), ['ps','date','nitrate']].sort_values('date'); z = pd.merge_asof(z, c, on='date', by='ps', direction='nearest', tolerance=pd.Timedelta(days=14)).sort_values(['ps','date']); n = z.groupby('ps').shift(-1); lag = (n.date-z.date).dt.days
    k = lag.between(30, 730)&(z[a] > 0)&n[a].notna()&z.nitrate.notna()&n.nitrate.notna(); y0, y1, u = z[a][k].values, n[a][k].values, z.PWSID[k].values; E = (y0 >= AT) != (y1 >= AT); X = np.column_stack([np.abs(np.log(y0/AT)), y0 >= AT, np.log(lag[k])]).astype(float); N = np.abs(np.log(n.nitrate[k]/z.nitrate[k])).values[:, None]; S = {'without': np.zeros(len(E)), 'with': np.zeros(len(E))}; un, g = np.unique(u, return_inverse=True)
    for s in cfg['seeds']:
        f = (np.random.default_rng(s).permutation(len(un))%5)[g]
        for i in range(5):
            for nm, M in (('without', X), ('with', np.hstack([X, N]))): S[nm][f == i] += make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(M[f != i], E[f != i]).predict_proba(M[f == i])[:, 1]/len(cfg['seeds'])
    e = E.astype(float); T = {nm: top(v, int(.2*len(E))) for nm, v in S.items()}; V = []; H = []
    for q in stats.boot_weights(u, cfg['boot']): V.append(stats.wap(e, S['with'], q)-stats.wap(e, S['without'], q)); H.append(((q*E*T['with']).sum()-(q*E*T['without']).sum())/(q*E).sum())
    ap = {nm: float(average_precision_score(E, v)) for nm, v in S.items()}; return dict(pairs=len(E), events=int(E.sum()), wells=int(z.ps[k].nunique()), systems=len(un), ap=ap, N1=_q(ap['with']-ap['without'], np.array(V)), found_top20={nm: float((E&t).sum()/E.sum()) for nm, t in T.items()}, found_diff=_q((E&T['with']).sum()/E.sum()-(E&T['without']).sum()/E.sum(), np.array(H)))
def practice(ca, fr, chem, t, h, cfg, out):
    O = {'cells': dict(first=BAND, others=NUM)}; fr = fr.copy(); fr.loc[:, NOFR] = np.nan
    for a in A:
        xa, ya, ma = features.make(t, h, a, cfg); Y = ya.D.values; n, k, p = rates(xa, Y); o = dict(national=dict(n=n.tolist(), rate=p.tolist())); Xc, Yc, Uc = national(t, h, a, cfg); pc = rates(Xc, Yc)[2]; Xf = _co(xa, a)[PF]
        for nm, w, X_, Y_, P_, ix in (('california', ca, Xc, Yc, pc, Xc), ('france', fr, Xf, Y, p, xa)):
            x, D, _, m, _ = table(w, a, True); r = np.isfinite(D); x, d, u = x[r], D[r] == 1, m.PWSID.values[r]; sc = np.mean([gb(X_, Y_, s, cfg).predict_proba(x[X_.columns].values.astype(float))[:, 1] for s in cfg['seeds']], 0); c = cell(x); nn, kk = np.bincount(c, minlength=12), np.bincount(c, d.astype(float), minlength=12)
            o[nm] = dict(**hand_table(sc, lr(ix, Y_).predict_proba(lz(x))[:, 1], P_[c], d, u, cfg['boot']), n=nn.tolist(), later=kk.tolist(), local=local(sc, d, u))
        o['nitrate'] = prompt(ca, chem, a, cfg); O[a] = o
    K = [(a, g) for a in A for g in ('california','france')]
    for (a, g), v in zip(K, stats.holm([O[a][g]['T1']['p'] for a, g in K])): O[a][g]['T1']['p_holm'] = float(v)
    for a, v in zip(A, stats.holm([O[a]['nitrate']['N1']['p'] for a in A])): O[a]['nitrate']['N1']['p_holm'] = float(v)
    (out/'x_practice.json').write_text(json.dumps(O, indent=1))
