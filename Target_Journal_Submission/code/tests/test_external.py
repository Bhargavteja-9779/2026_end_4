"""External validation: no information from later samples in the predictors, censoring, and training without the tested state."""
import json, numpy as np, pandas as pd
from pathlib import Path
from src import california, data
from experiments import external as X
CFG = json.loads((Path(__file__).resolve().parents[1]/'config/default.json').read_text())
def wells(n=400): w = X.frames(california.load()[0])['wells']; return w[w.PWSID.isin(sorted(w.PWSID.unique())[:n])].copy()
def test_later_samples_do_not_change_predictors():
    w = wells(); w = w[w.PFOS.notna()&w.PFOA.notna()].copy(); a = X.table(w, 'PFOS', True)[0]; d0 = w.groupby('ps').date.transform('min'); k = w.date > d0; w.loc[k, ['PFOS','PFOA','PFBS']] = 999.; b = X.table(w, 'PFOS', True)[0]; pd.testing.assert_frame_equal(a, b)
def test_censoring_uses_national_limits():
    x = X.table(wells(), 'PFOA', True)[0]; v = x.y1[x.y1 > 0]; assert v.min() >= 4 and x.c_PFBS[x.c_PFBS > 0].min() >= 3
def test_training_excludes_california():
    t, h = data.load(); _, _, u = X.national(t, h, 'PFOS', CFG); assert not any(str(k).startswith('CA') for k in u)
def test_random_comparison_is_exact():
    r = np.random.default_rng(0); n = 3000; D, tg = r.random(n) < .1, r.random(n) < .1; an = tg|(r.random(n) < .2); o = X.compare(D, tg, an, np.arange(n), 50); k = int((an&~tg).sum()); idx = np.flatnonzero(~tg); m = []
    for _ in range(400): f = tg.copy(); f[r.choice(idx, k, replace=False)] = True; m.append((D&~f).sum()/D.sum())
    assert abs(np.mean(m)-o['miss_random']) < .005
