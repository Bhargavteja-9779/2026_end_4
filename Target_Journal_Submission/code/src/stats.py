import numpy as np
from sklearn.metrics import average_precision_score, roc_auc_score, brier_score_loss
from sklearn.linear_model import LogisticRegression
def wap(y, s, w):
    """Weighted average precision with tied scores grouped."""
    o = np.argsort(-s, kind='mergesort'); s, y, w = s[o], y[o], w[o]; e = np.r_[np.flatnonzero(np.diff(s)), len(s)-1]
    tp = np.cumsum(w*y)[e]; al = np.cumsum(w)[e]; r = tp/tp[-1]; return float(np.sum(np.diff(np.r_[0, r])*tp/np.maximum(al, 1e-12)))
def metrics(y, p):
    p = np.asarray(p, float); q = np.clip(p, 1e-6, 1-1e-6); r = dict(ap=average_precision_score(y, p), auroc=roc_auc_score(y, p), brier=brier_score_loss(y, np.clip(p, 0, 1)))
    if len(np.unique(p)) > 2:
        l = LogisticRegression(alpha=1e-6).fit(np.log(q/(1-q))[:, None], y); r['cal_slope'] = float(l.coef_[0, 0])
    return r
def boot_weights(cluster, B, seed=0):
    u, k = np.unique(cluster, return_inverse=True); r = np.random.default_rng(seed)
    for _ in range(B): yield np.bincount(r.integers(0, len(u), len(u)), minlength=len(u))[k].astype(float)
def ci(a): return [float(np.percentile(a, 2.5)), float(np.percentile(a, 97.5))]
def boot_p(d):
    d = np.asarray(d); return float(min(1, 2*(1+min((d <= 0).sum(), (d >= 0).sum()))/(len(d)+1)))
def holm(p):
    p = np.asarray(p, float); o = np.argsort(p); a = np.maximum.accumulate((len(p)-np.arange(len(p)))*p[o]); r = np.empty(len(p)); r[o] = np.minimum(a, 1); return r
