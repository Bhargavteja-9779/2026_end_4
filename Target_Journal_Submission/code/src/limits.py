"""Reporting limits of PFOS and PFOA by point and date, including non-detects left out because their limit is above 4 ng/L (protocol 10, part D)."""
import numpy as np, pandas as pd
from .data import PROC
FAR = 'left out: limit above 4 ng/L'
def save(name, ps, date, a, nd, rl, labels, out=PROC):
    """One row per point, date and compound. nd_limit: highest limit of a non-detect (0: not given; empty: every result is a number); limit: highest limit of any result (0: at least one not given); left_out: at least one non-detect was left out. The first two use only results that were kept."""
    t = pd.DataFrame(dict(ps=np.asarray(ps), date=np.asarray(date), a=np.asarray(a), nd=np.asarray(nd, bool), rl=pd.to_numeric(pd.Series(np.asarray(rl)), errors='coerce').fillna(0.).values, L=np.asarray(labels))); t = t[t.a.isin(['PFOS','PFOA'])&(t.L.isin(['number','non-detect'])|(t.L == FAR))]
    t['far'] = t.L == FAR; hi = lambda s: 0. if (s <= 0).any() else s.max(); k = ['ps','date','a']; g = t[~t.far]; r = t.groupby(k).far.any().rename('left_out').to_frame(); r['nd_limit'] = g[g.nd].groupby(k).rl.agg(hi); r['limit'] = g.groupby(k).rl.agg(hi); r = r.reset_index(); r['left_out'] = r.left_out.astype(int); r.round(4).to_csv(out/f'{name}_limits.csv.gz', index=False); return r
def load(name, out=PROC): return pd.read_csv(out/f'{name}_limits.csv.gz', parse_dates=['date'], dtype={'ps': str})
