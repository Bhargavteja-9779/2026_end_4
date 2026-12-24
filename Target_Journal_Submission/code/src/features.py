"""Index-sample features and later-sample outcomes. Nothing dated after the index sample enters the features."""
import numpy as np, pandas as pd
from .data import KEY, PFAS
BLOCKS = {'target':['y1','y1_det'],
 'co':['co_n','co_max','co_sum']+[f'c_{p}' for p in PFAS],
 'sib':['sib_n','sib_max','sib_mean','sib_frac'],
 'context':['gw','mx','gu','large','sin','cos','lithium'],
 'survey':['q_occ','q_src','q_trt','q_gac'],
 'hist':['u3_max','u3_det','u3_in'],
 'geo':['state_rate','zip_rate']}

def later_mean_exceeds(v, at=4.05): return np.nanmean(v, axis=1) >= at

def make(t, h, target, cfg):
    t = t[t[target].notna()].sort_values(KEY+['date','SampleEventCode']).copy()
    t['ep'] = t[KEY].agg('|'.join, axis=1); t['d0'] = t.groupby('ep').date.transform('first')
    t['r'] = t.groupby('ep').cumcount(); gap = (t.date-t.d0).dt.days
    first = t[t.r == 0].set_index('ep'); late = t[(t.r > 0) & (gap >= cfg['min_gap_days'])]
    g = late.groupby('ep')[target]; o = pd.DataFrame({'n_later': g.size(), 'late_mean': g.mean(), 'late_max': g.max(), 'late_det': g.apply(lambda s: (s > 0).sum())})
    f = first.join(o, how='inner'); n_no_repeat = len(first)-len(f)
    x = pd.DataFrame(index=f.index)
    x['y1'] = f[target]; x['y1_det'] = (f[target] > 0).astype(int)
    co = [p for p in PFAS if p != target]; C = f[co].fillna(0)
    x['co_n'] = (C > 0).sum(axis=1); x['co_max'] = C.max(axis=1); x['co_sum'] = C.sum(axis=1)
    for p in PFAS: x[f'c_{p}'] = 0. if p == target else C[p]
    # siblings: index samples at other EPs of the same system dated on or before this EP's index date
    s = first[['PWSID','date',target]].sort_values('date'); r = {}
    for _, q in s.groupby('PWSID', sort=False):
        dt, v, e = q.date.values, q[target].values, q.index
        k = np.searchsorted(dt, dt, side='right')
        for i in range(len(q)):
            m = np.delete(v[:k[i]], i); r[e[i]] = (len(m), m.max(), m.mean(), (m > 0).mean()) if len(m) else (0, 0., 0., 0.)
    x[['sib_n','sib_max','sib_mean','sib_frac']] = pd.DataFrame.from_dict(r, orient='index').reindex(x.index).values
    x['gw'], x['mx'], x['gu'] = [(f.water == w).astype(int) for w in ('GW','MX','GU')]; x['large'] = (f.Size == 'L').astype(int)
    doy = 2*np.pi*f.date.dt.dayofyear/365.25; x['sin'], x['cos'] = np.sin(doy), np.cos(doy)
    x['lithium'] = f['lithium']; x['n_sched'] = np.where(f.water == 'GW', 1, 3)      # later samples scheduled by the programme (40 CFR 141.40), used only by the CRE model; the number actually taken is not known at the index sample
    code = lambda s: s.map(lambda v: 1. if v == 'Yes' else 0. if v == 'No' else np.nan)
    x['q_occ'], x['q_src'] = code(f.PFASOccurrence), code(f.PotentialPFASSources)
    x['q_trt'] = f.PFASTreatment.map(lambda v: np.nan if pd.isna(v) else float(v != 'NMT'))
    x['q_gac'] = f.TreatmentInformation.fillna('').str.contains('GAC').astype(int)
    hh = h.set_index('PWSID').reindex(f.PWSID); x['u3_in'] = hh.u3_max.notna().astype(int).values
    x['u3_max'], x['u3_det'] = hh.u3_max.fillna(0).values, hh.u3_det.fillna(0).values
    y = pd.DataFrame({'D': (f.late_mean >= cfg['exceed_at']).astype(int), 'T': (f.late_max >= cfg['trigger']).astype(int), 'late_mean': f.late_mean, 'late_max': f.late_max}, index=f.index)
    meta = f[['PWSID','State','Region','zip3','date','water','Size','n_later']].copy(); meta['zip3'] = meta.zip3.fillna('NA')
    meta.attrs['n_no_repeat'] = n_no_repeat
    return x, y, meta

def _upto(k, d, v, kq, dq):
    """Sum and number of v over rows of the same key dated on or before each query date."""
    u, c = np.unique(np.r_[k, kq], return_inverse=True); n = len(k); D = np.r_[d, dq].astype(float); o = np.lexsort((np.r_[np.zeros(n), np.ones(len(kq))], D, c)); w, one = np.r_[v, np.zeros(len(kq))].astype(float)[o], (o < n).astype(float)
    S, N = np.cumsum(w), np.cumsum(one); b = np.r_[True, np.diff(c[o]) != 0]; g = np.cumsum(b)-1; S, N = S-(S-w)[b][g], N-(N-one)[b][g]; r = np.argsort(o)[n:]; return S[r], N[r]
def add_geo(x, meta, tr, dated=True):
    """Shrunken detection rates of index samples of TRAINING rows from other systems. dated: only index samples taken on or before that of the entry point."""
    x = x.copy(); v = x.y1_det.values.astype(float); s, z, p = (meta[c].astype(str).values for c in ('State','zip3','PWSID')); d = meta.date.values.astype('datetime64[D]').astype(int); q = d if dated else np.full(len(d), d.max()); al = np.full(len(d), '')
    def cnt(k): a, b = _upto(k[tr], d[tr], v[tr], k, q); e, f = _upto(np.char.add(np.char.add(p, '|'), k)[tr], d[tr], v[tr], np.char.add(np.char.add(p, '|'), k), q); return a-e, b-f
    a, b = _upto(al[tr], d[tr], v[tr], al, q); g0 = a/np.maximum(b, 1)
    S, N = cnt(s); x['state_rate'] = (S+20*g0)/(N+20); S, N = cnt(z); x['zip_rate'] = (S+10*x.state_rate.values)/(N+10); return x
