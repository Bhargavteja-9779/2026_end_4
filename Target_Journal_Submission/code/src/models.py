"""Score functions. Each returns P(exceedance) or a ranking score for the test rows."""
import warnings, numpy as np
from lightgbm import LGBMClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from .cre import CRE, design
from .features import BLOCKS, add_geo
warnings.filterwarnings('ignore', message='X does not have valid feature names')
LOGF = {'y1','co_max','co_sum','sib_max','sib_mean','u3_max','lithium'}
def lin(x):
    z = x.copy()
    for c in z: z[c] = np.log1p(z[c]) if (c in LOGF or c.startswith('c_')) else z[c]
    return z.fillna(z.median(numeric_only=True)).fillna(0)
def cre_scores(x, Yall, tr, te, seed, cfg, both=False):
    X = design(x); m = CRE().fit(X[tr], Yall[tr], seed); i = np.r_[tr, te]
    D, T = m.predict(X[i], x.y1.values[i], x.n_sched.values[i], cfg['exceed_at'], cfg['trigger']); return D, T, m
MODELS = ['index_over_mcl','target_detect','any_pfas','logit_index','logit_full','rf','gbm','cre','cre_gb']
def fit_predict(names, x, meta, Yall, y, tr, te, seed, cfg, drop=(), outcome='D', xte=None):
    """xte: optional perturbed feature table used only for the test rows."""
    dt = cfg.get('dated_rates', True); x = add_geo(x, meta, tr, dt)
    if xte is not None: q = add_geo(xte, meta, tr, dt); x = x.copy(); x.iloc[te] = q.iloc[te].astype(float).values
    feats = [c for b, cs in BLOCKS.items() if b not in drop for c in cs if x[c].iloc[tr].nunique(dropna=False) > 1]
    ytr, out, n = y[tr], {}, len(tr); L = None
    if {'cre','cre_gb'} & set(names):
        D, T, _ = cre_scores(x, Yall, tr, te, seed, cfg); p = D if outcome == 'D' else T; L = np.log(p/(1-p)); out['cre'] = p[n:]
    for m in names:
        if m == 'index_over_mcl': out[m] = (x.y1.values[te] >= cfg['exceed_at']).astype(float)
        elif m == 'target_detect': out[m] = (x.y1.values[te] > 0).astype(float)
        elif m == 'any_pfas': out[m] = ((x.y1.values[te] > 0)|(x.co_n.values[te] > 0)).astype(float)
        elif m in ('logit_index','logit_full'):
            z = lin(x[feats if m == 'logit_full' else ['y1','y1_det']]).values
            out[m] = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(z[tr], ytr).predict_proba(z[te])[:, 1]
        elif m == 'rf':
            z = x[feats].fillna(-1).values; out[m] = RandomForestClassifier(random_state=seed, n_jobs=1, **cfg['rf']).fit(z[tr], ytr).predict_proba(z[te])[:, 1]
        elif m in ('gbm','cre_gb'):
            z = x[feats].values.astype(float); g = LGBMClassifier(random_state=seed, n_jobs=1, verbose=-1, **cfg['lgbm'])
            if m == 'cre_gb' and 'cre' not in drop: z = np.column_stack([z, np.r_[L][np.argsort(np.r_[tr, te])] if len(tr)+len(te) == len(x) else _place(L, tr, te, len(x))])
            out[m] = g.fit(z[tr], ytr).predict_proba(z[te])[:, 1]
    return {k: v for k, v in out.items() if k in names}
def _place(L, tr, te, n):
    a = np.full(n, np.nan); a[np.r_[tr, te]] = L; return a
