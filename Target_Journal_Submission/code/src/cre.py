"""Censored random-effects (CRE) model.
z_ij = x_i'b + tau*u_i + sigma*e_ij, z = log(concentration), left-censored at log(MRL). Marginal likelihood by Gauss-Hermite quadrature,
analytic gradient. Predicts the later-sample decision from the index sample alone."""
import numpy as np
from scipy.optimize import minimize
from scipy.special import log_ndtr, ndtr, logsumexp
LMRL = np.log(4.0); LPHI = -0.5*np.log(2*np.pi)

def design(x):
    return np.column_stack([np.ones(len(x)), x.gw, x.large, np.log1p(x.co_n), np.log1p(x.co_max), np.log1p(x.sib_max)]).astype(float)

class CRE:
    def __init__(self, nodes=32):
        t, w = np.polynomial.hermite_e.hermegauss(nodes); self.u, self.lw = t, np.log(w/w.sum())
    def _ll(self, p, X, Z, C, M):
        k = X.shape[1]; b, tau, s = p[:k], np.exp(p[k]), np.exp(p[k+1])
        eta = (X@b)[:, None, None]+tau*self.u[None, None, :]; r = (Z[:, :, None]-eta)/s
        lc = log_ndtr(r); lp = np.where(C[:, :, None], lc, LPHI-np.log(s)-0.5*r*r)*M[:, :, None]
        hz = np.exp(LPHI-0.5*r*r-lc)
        de = np.where(C[:, :, None], -hz/s, r/s)*M[:, :, None]; ds = np.where(C[:, :, None], -hz*r, r*r-1)*M[:, :, None]
        a = lp.sum(1)+self.lw; L = logsumexp(a, axis=1); q = np.exp(a-L[:, None])
        ge = (q*de.sum(1)); return L, ge.sum(1), (ge*self.u*tau).sum(1), (q*ds.sum(1)).sum(1)
    def fit(self, X, Y, seed=0, max_neg=3000):
        """Y: n x J array, NaN = no sample, 0 = non-detect. Rows with no detection are subsampled and reweighted."""
        rng = np.random.default_rng(seed); pos = np.nansum(Y, 1) > 0; neg = np.flatnonzero(~pos)
        take = rng.choice(neg, min(max_neg, len(neg)), replace=False); i = np.r_[np.flatnonzero(pos), take]
        w = np.r_[np.ones(pos.sum()), np.full(len(take), len(neg)/max(len(take), 1))]
        X, Y = X[i], Y[i]; M = ~np.isnan(Y); C = M & (np.nan_to_num(Y) <= 0); Z = np.where(C | ~M, LMRL, np.log(np.where(M & ~C, Y, 1)))
        def f(p):
            L, g, gt, gs = self._ll(p, X, Z, C, M)
            return -(w@L)/w.sum()+1e-4*(p@p), -np.r_[X.T@(w*g), w@gt, w@gs]/w.sum()+2e-4*p
        p0 = np.zeros(X.shape[1]+2); p0[0] = -1.
        self.res = minimize(f, p0, jac=True, method='L-BFGS-B', bounds=[(-15, 15)]*X.shape[1]+[(-3, 3)]*2, options=dict(maxiter=200)); self.p = self.res.x; return self
    def _table(self, at, m, s, n=4000):
        grid = np.linspace(-12, 9, 211)
        if m == 1: return grid, ndtr((grid-np.log(at))/s)
        e = np.random.default_rng(12345).standard_normal((n, m))*s
        def g(eta):
            c = np.exp(np.minimum(eta+e, 50)); return (np.where(c < 4.0, 0, c).mean(1) >= at).mean()
        return grid, np.array([g(v) for v in grid])
    def predict(self, X, y1, n_later, at=4.05, trigger=12.0):
        k = X.shape[1]; tau, s = np.exp(self.p[k]), np.exp(self.p[k+1]); Y = np.asarray(y1, float)[:, None]
        C = Y <= 0; Z = np.where(C, LMRL, np.log(np.where(C, 1, Y))); eta = (X@self.p[:k])[:, None]+tau*self.u
        r = (Z-eta)/s; a = np.where(C, log_ndtr(r), -0.5*r*r)+self.lw; q = np.exp(a-logsumexp(a, axis=1, keepdims=True))
        D = np.zeros(len(X)); n_later = np.asarray(n_later)
        for m in np.unique(n_later):
            i = n_later == m; g, v = self._table(at, int(m), s); D[i] = (q[i]*np.interp(eta[i], g, v)).sum(1)
        T = (q*(1-ndtr((np.log(trigger)-eta)/s)**n_later[:, None])).sum(1)
        return np.clip(D, 1e-6, 1-1e-6), np.clip(T, 1e-6, 1-1e-6)
