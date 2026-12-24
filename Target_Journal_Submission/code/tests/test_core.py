import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import json, numpy as np, pandas as pd, pytest
from scipy.optimize import check_grad
from src.cre import CRE, LMRL
from src.risk import threshold, evaluate
from src import data, features
CFG = json.loads((Path(__file__).resolve().parents[1]/'config/default.json').read_text())
def sim(n=6000, seed=1):
    r = np.random.default_rng(seed); X = np.column_stack([np.ones(n), r.standard_normal(n)]); z = X@[0.3, .8]+1.1*r.standard_normal(n); z = z[:, None]+.4*r.standard_normal((n, 4))
    c = np.exp(z); return X, np.where(c < 4, 0, c)
def test_cre_recovers_parameters():
    X, Y = sim(); m = CRE().fit(X, Y, max_neg=10**6); assert np.allclose(m.p, [.3, .8, np.log(1.1), np.log(.4)], atol=.15)
def test_cre_gradient():
    X, Y = sim(200); m = CRE(); M = np.ones_like(Y, bool); C = Y <= 0; Z = np.where(C, LMRL, np.log(np.where(C, 1, Y))); p = np.array([.1, .5, .1, -.5])
    f = lambda p: m._ll(p, X, Z, C, M)[0].sum()
    def g(p): _, a, b, c = m._ll(p, X, Z, C, M); return np.r_[X.T@a, b.sum(), c.sum()]
    num = np.array([(f(p+1e-5*e)-f(p-1e-5*e))/2e-5 for e in np.eye(4)]); assert np.allclose(num, g(p), rtol=1e-4, atol=1e-3)
def test_cre_prediction_calibrated():
    X, Y = sim(20000, 3); m = CRE().fit(X[:10000], Y[:10000]); D, T = m.predict(X[10000:], Y[10000:, 0], np.full(10000, 3))
    late = Y[10000:, 1:]; assert abs(D.mean()-(late.mean(1) >= 4.05).mean()) < .015; assert abs(T.mean()-(late.max(1) >= 12).mean()) < .015
def test_crc_controls_risk():
    r = np.random.default_rng(0); out = []
    for _ in range(300):
        s = r.normal(1, 1, 400); u = np.arange(400)//2; t = threshold(s[:200], np.ones(200), u[:200], .1); out.append(evaluate(s[200:], np.ones(200), u[200:], t)['miss_unit'])
    assert .06 < np.mean(out) <= .105
def test_no_future_information():
    t, h = data.load(); t = t[t.PWSID.isin(sorted(t.PWSID.unique())[:400])]; x, y, m = features.make(t, h, 'PFOS', CFG)
    u = t.copy(); u['k'] = u[data.KEY].agg('|'.join, axis=1); d0 = u.date.where(u.PFOS.notna()).groupby(u.k).transform('min'); c = data.PFAS+['lithium']; late = u.date > d0; u.loc[late, c] = u.loc[late, c].where(u.loc[late, c].isna(), 999.); assert late.sum() > 100      # by date, not by row
    x2, _, _ = features.make(u.drop(columns='k'), h, 'PFOS', CFG); pd.testing.assert_frame_equal(x, x2)
def test_geo_rates_ignore_test_fold():
    t, h = data.load(); t = t[t.State.isin(['NJ','PA'])]; x, y, m = features.make(t, h, 'PFOS', CFG); tr = np.arange(0, len(x), 2); te = np.setdiff1d(np.arange(len(x)), tr)
    a = features.add_geo(x, m, tr); x2 = x.copy(); x2.iloc[te, x2.columns.get_loc('y1_det')] = 1; b = features.add_geo(x2, m, tr); assert np.allclose(a.state_rate, b.state_rate) and np.allclose(a.zip_rate, b.zip_rate)

def test_results_of_another_date_do_not_enter_the_sample():
    k = dict(PWSID='A', FacilityID='1', SamplePointID='1', SampleEventCode='SE1', Size='S', FacilityWaterType='GW', Region='1', State='MA'); d = pd.DataFrame([dict(k, Contaminant='PFOS', v=0., date=pd.Timestamp('2024-01-01')), dict(k, Contaminant='PFBS', v=9., date=pd.Timestamp('2024-06-01'))]); t = data.events(d).sort_values('date'); assert len(t) == 2 and np.isnan(t.PFBS.iloc[0]) and t.PFOS.iloc[0] == 0
def test_deleting_later_samples_changes_no_model_input():
    """The number of later samples and rates from later dates must not reach a prediction: delete all but the last later sample of every entry point, and every sample of other dates for the rates."""
    from src.models import cre_scores, fit_predict
    t, h = data.load(); t = t[t.State.isin(['NJ','PA','CA'])]; x, y, m = features.make(t, h, 'PFOS', CFG); q = t[t.PFOS.notna()].copy(); k = q[data.KEY].agg('|'.join, axis=1); d0, d1 = q.groupby(k).date.transform('min'), q.groupby(k).date.transform('max'); u = q[(q.date == d0)|(q.date == d1)]; assert len(q)-len(u) > 500
    x2, _, m2 = features.make(u, h, 'PFOS', CFG); assert (m2.n_later.max() == 1) and m.n_later.max() == 3; pd.testing.assert_frame_equal(x, x2); assert not {'n_later','n_sched'}&{c for b in features.BLOCKS.values() for c in b}
    tr = np.arange(len(x)); pd.testing.assert_frame_equal(features.add_geo(x, m, tr), features.add_geo(x2, m2, tr))
    Y = np.column_stack([x.y1.values, y.late_mean.values]); P = cre_scores(x, Y, tr, tr[:50], 0, CFG)[0]; assert np.allclose(P, cre_scores(x2, Y, tr, tr[:50], 0, CFG)[0])
    a, c = (fit_predict(['gbm'], z, w, Y, y.D.values, tr, tr[:50], 0, CFG)['gbm'] for z, w in ((x, m), (x2, m2))); assert np.allclose(a, c)
def test_rates_use_only_earlier_first_samples():
    t, h = data.load(); t = t[t.State.isin(['NJ','PA'])]; x, y, m = features.make(t, h, 'PFOS', CFG); tr = np.arange(len(x)); a = features.add_geo(x, m, tr); c = m.date.sort_values().iloc[len(m)//2]; early = np.flatnonzero((m.date <= c).values); b = features.add_geo(x, m, early); assert 100 < len(early) < len(x)-100
    for r in ('state_rate','zip_rate'): assert np.allclose(a[r].values[early], b[r].values[early]) and not np.allclose(a[r], features.add_geo(x, m, tr, dated=False)[r])
