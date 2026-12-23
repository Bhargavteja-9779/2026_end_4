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
