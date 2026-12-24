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
def test_all_intervals_use_the_full_number_of_bootstrap_samples():
    """The protocols promise 2,000 samples; no stage may use fewer."""
    R = Path(__file__).resolve().parents[1]; assert CFG['boot'] == 2000 and not any('min(B' in f.read_text() for f in (R/'experiments').glob('*.py')); x = json.loads((R.parent/'results/x_confirmatory.json').read_text())
    assert any(abs(o[k]['C2']['p']-2/2001) < 1e-9 for o in x.values() for k in ('wells','wells_ipw')) and not any(abs(o['wells']['C2']['p']-2/1001) < 1e-9 for o in x.values())
def test_pairs_by_analysis_date():
    from experiments import batches as T; d = pd.to_datetime; r = pd.DataFrame(dict(ps='A', PWSID='S', date=d(['2024-01-01']*3+['2024-02-01','2024-06-01']), time='09:00', analysed=d(['2024-01-05','2024-01-05','2024-01-09','2024-02-05','2024-06-05']), lab=1, method='EPA 533', PFOS=[4., 4.4, 5., 6., 7.], PFOA=[4., 4.4, 5., 6., 7.]))
    p = T.pairs(r, ['PFOS','PFOA']); assert p.c.value_counts().to_dict() == {2: 3, 1: 2, 0: 1} and p.lag.max() == 31; o = T.together(p, 20); assert abs(o['est']-1) < 1e-9; q = p.copy(); q.loc[1, ['PFOS','PFOA']] *= -1; assert abs(T.together(q, 20)['est']-1) < 1e-9
