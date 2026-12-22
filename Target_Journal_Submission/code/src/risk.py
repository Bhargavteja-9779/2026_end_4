"""Conformal risk control of the miss rate, with systems or states as exchangeable units."""
import numpy as np, pandas as pd
def threshold(score, y, unit, alpha):
    """Largest t such that (n*R(t)+1)/(n+1) <= alpha, R = unit-averaged share of true exceedances with score < t."""
    p = np.asarray(y) == 1; d = pd.DataFrame({'s': np.asarray(score)[p], 'u': np.asarray(unit)[p]}); n = d.u.nunique()
    if n == 0: return -np.inf
    d['w'] = 1/d.groupby('u').s.transform('size'); d = d.sort_values('s'); budget = alpha*(n+1)-1
    if budget < 0: return -np.inf
    s = d.groupby('s').w.sum(); c = s.cumsum(); ok = c[c <= budget+1e-12]
    return s.index[len(ok)] if len(ok) < len(s) else np.inf        # follow up when score >= t
def evaluate(score, y, unit, t):
    y = np.asarray(y); f = np.asarray(score) >= t; p = y == 1
    u = pd.DataFrame({'u': np.asarray(unit)[p], 'm': ~f[p]}).groupby('u').m.mean()
    return dict(miss_ep=float((~f[p]).mean()), miss_unit=float(u.mean()), followup=float(f.mean()), n_pos=int(p.sum()))
