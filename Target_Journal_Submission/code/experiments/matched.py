"""Protocol 8, part B (exploratory): national models with the predictors of the external models, at the workload of the any-PFAS rule. Needs e2."""
import json, numpy as np, pandas as pd
from joblib import Parallel, delayed
from src import stats
from src.models import fit_predict
from experiments.external import JOBS, PORT, gb
from experiments.france import PF, _co
def _folds(u, k, s): n = np.unique(u); f = np.random.default_rng(s).permutation(len(n))%k; return f[np.searchsorted(n, u)]
def _oof(x, y, u, cfg):
    """Seed-averaged out-of-fold scores with the folds and seeds of e2."""
    def one(s, k): f = _folds(u, cfg['folds'], s); return f == k, gb(x[f != k], y[f != k], s, cfg).predict_proba(x[f == k].values.astype(float))[:, 1]
    p = np.zeros(len(y))
    for i, v in Parallel(n_jobs=JOBS)(delayed(one)(s, k) for s in cfg['seeds'] for k in range(cfg['folds'])): p[i] += v/len(cfg['seeds'])
    return p
def _undated(S, a, cfg):
    x, y, m, Y = S[a]; c = {**cfg, 'dated_rates': False}
    def one(s, k): f = _folds(m.PWSID.values, cfg['folds'], s); return f == k, fit_predict(['gbm'], x, m, Y, y.D.values, np.flatnonzero(f != k), np.flatnonzero(f == k), s, c)['gbm']
    p = np.zeros(len(y))
    for i, v in Parallel(n_jobs=JOBS)(delayed(one)(s, k) for s in cfg['seeds'] for k in range(cfg['folds'])): p[i] += v/len(cfg['seeds'])
    return p
def compare(D, rule, p, full, u, B):
    W = np.array(list(stats.boot_weights(u, B))); I = np.ones((1, len(D))); top = lambda s: np.isin(np.arange(len(D)), np.argsort(-s, kind='mergesort')[:rule.sum()]); ms = lambda V, f: V@(D&~f)/(V@D); g, h = top(p), top(full); q = lambda f: dict(est=float(f(I)[0]), ci=stats.ci(f(W))); d = D.astype(float); ap = np.array([(stats.wap(d, p, w), stats.wap(d, full, w)) for w in W])
    return dict(n=len(D), systems=int(len(set(u))), later=int(D.sum()), followup=float(rule.mean()), miss_rule=q(lambda V: ms(V, rule)), miss_model=q(lambda V: ms(V, g)), minus_rule=q(lambda V: ms(V, g)-ms(V, rule)), minus_full=q(lambda V: ms(V, g)-ms(V, h)), ap=dict(est=stats.wap(d, p, I[0]), ci=stats.ci(ap[:, 0])), ap_minus_full=dict(est=stats.wap(d, p, I[0])-stats.wap(d, full, I[0]), ci=stats.ci(ap[:, 0]-ap[:, 1])))
def e14(S, cfg, out):
    O = {}
    for a, (x, y, m, Y) in S.items():
        u, D = m.PWSID.values, y.D.values; B = cfg['boot']; full = pd.read_csv(out/f'oof_{a}.csv.gz', index_col=0).reindex(x.index)['gbm'].values; any_ = (x.y1.values > 0)|(x.co_n.values > 0); xf = _co(x, a); af = (x.y1.values > 0)|(xf.co_n.values > 0); k = (m.State != 'CA').values
        c, f = _oof(x[PORT], D, u, cfg), _oof(xf[PF], D, u, cfg); d = D == 1
        O[a] = {'all predictors': compare(d, any_, full, full, u, B), 'all predictors, undated rates': compare(d, any_, _undated(S, a, cfg), full, u, B), 'as in California': compare(d, any_, c, full, u, B), 'as in California, without California': compare(d[k], any_[k], _oof(x.loc[k, PORT], D[k], u[k], cfg), full[k], u[k], B), 'as in France': compare(d, af, f, full, u, B)}
    (out/'e14_matched_models.json').write_text(json.dumps(O, indent=1))
