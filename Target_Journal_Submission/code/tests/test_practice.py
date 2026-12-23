"""Use in practice: table cells and local calibration."""
import numpy as np, pandas as pd
from experiments import practice as P
def test_cells_follow_the_protocol(): x = pd.DataFrame(dict(y1=[0, 5, 6, 6.1, 12, 12.1, 0], co_n=[0, 1, 2, 3, 0, 5, 3])); assert P.cell(x).tolist() == [0, 4, 4, 8, 6, 11, 2]
def test_local_calibration_controls_the_mean():
    r = np.random.default_rng(1); u = np.repeat(np.arange(400), 5); d = r.random(2000) < .15; s = d*.8+r.normal(size=2000); o = P.local(s, d, u, R=100); assert o['results'] and all(v['miss'] <= v['target']+.02 for v in o['results'])
