"""France and mechanism: units, model inputs and pairing of samples."""
import numpy as np, pandas as pd
from src import france
from src.data import PROC
from experiments import france as F
def test_units_and_limits(): w = france.load(); v = w.PFOS[w.PFOS > 0]; assert .5 < v.median() < 10 and not w.duplicated(['ps','date']).any() and w[F.NOFR].isna().all().all()
def test_model_uses_only_predictors_measured_in_france(): assert not {'gw','large','c_6:2 FTS','c_HFPO-DA'}&set(F.PF)
def test_pairs_are_consecutive_and_matched_in_time():
    d = pd.to_datetime(['2024-01-01','2024-03-01','2024-06-01','2024-06-10']); w = pd.DataFrame(dict(ps='A', PWSID='S', date=d, PFOS=[5., 10., 5., 6.])); c = pd.DataFrame(dict(ps='A', date=pd.to_datetime(['2024-01-10','2024-03-05','2024-07-30']), nitrate=[2., 4., 9.])); P = F._pairs(w, c, 'PFOS', ['nitrate']); assert len(P) == 2 and np.allclose(P.d, [np.log(2), -np.log(2)]) and np.isclose(P.nitrate.iloc[0], np.log(2)) and np.isnan(P.nitrate.iloc[1])
