"""Descriptive statistics of the four data sets, and confidence intervals for the share of later exceedances by index concentration (Fig. 1b)."""
import json, numpy as np, pandas as pd
from src import stats, california, states, france
from .external import frames
BAND = ['Not detected','4.0','>4-6','>6-8','>8-12','>12']
def _summary(pid, unit, date, first, n_later):
    d = first[first > 0]; q = lambda v, p: float(np.percentile(v, p))
    return dict(points=len(first), systems=int(pd.Series(unit).nunique()), first_from=str(pd.Series(date).min().date()), first_to=str(pd.Series(date).max().date()), later_median=float(np.median(n_later)), later_min=int(np.min(n_later)), later_max=int(np.max(n_later)), detected=len(d), median=q(d, 50), q1=q(d, 25), q3=q(d, 75), max=float(d.max()))
def irregular(w):
    """First sample with both compounds and the number of sampling dates 30 days to 36 months later, as reported by the laboratories."""
    w = w[w.PFOS.notna()&w.PFOA.notna()].sort_values(['ps','date']); f = w.drop_duplicates('ps').set_index('ps'); d = (w.date-w.ps.map(f.date)).dt.days; n = w[(d >= 30)&(d <= 1095)].groupby('ps').size(); f = f.loc[n.index]
    return {a: _summary(f.index, f.PWSID.values, f.date.values, f[a].values, n.values) for a in ('PFOS','PFOA')}
def x8(S, cfg, out):
    O = {'national': {}, 'bands': {}, 'later_samples': {}}
    for a, (x, y, m, Y) in S.items():
        O['national'][a] = _summary(x.index, m.PWSID.values, m.date.values, x.y1.values, m.n_later.values); D = y.D.values == 1; b = np.digitize(x.y1.values, [1e-9, cfg['exceed_at'], 6+1e-9, 8+1e-9, 12+1e-9]); W = np.array(list(stats.boot_weights(m.PWSID.values, cfg['boot'])))
        O['bands'][a] = [dict(band=n, n=int((b == i).sum()), later=int(D[b == i].sum()), share=float(D[b == i].mean()), ci=stats.ci(W[:, b == i]@D[b == i]/W[:, b == i].sum(1))) for i, n in enumerate(BAND)]
        f = x.y1.values >= cfg['exceed_at']; n = np.minimum(m.n_later.values, 3); sh = lambda z, d: dict(est=float((z&d).sum()/d.sum()), ci=stats.ci((W@(z&d))/np.maximum(W@d, 1e-9)))
        O['later_samples'][a] = [dict(later=int(i), n=int((n == i).sum()), surface=float((m.water.values[n == i] == 'SW').mean()), first_over=int((f&(n == i)).sum()), unconfirmed=sh(~D, f&(n == i)), later_over=int((D&(n == i)).sum()), missed=sh(~f, D&(n == i))) for i in (1, 2, 3)]
    O['california'] = irregular(frames(california.load()[0])['wells']); O['states'] = irregular(states.load()); O['france'] = irregular(france.load())
    (out/'x_describe.json').write_text(json.dumps(O, indent=1))
