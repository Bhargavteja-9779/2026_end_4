"""PFAS in French distributed water (Ministry of Health, regulatory monitoring, data.gouv.fr, licence ouverte 2.0): compact point-by-date table."""
import csv, hashlib, io, re, urllib.request, zipfile
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
from .data import RAW, PROC, PFAS
BASE = 'https://static.data.gouv.fr/resources/resultats-du-controle-sanitaire-de-leau-distribuee-commune-par-commune/'
FILES = {2021: '20260720-141214', 2022: '20260717-162714', 2023: '20260717-082109', 2024: '20260709-140924', 2025: '20260710-073229', 2026: '20261201-132027'}
CODE = {'6561': 'PFOS', '5347': 'PFOA', '6830': 'PFHxS', '6025': 'PFBS', '5978': 'PFHxA', '5979': 'PFPeA', '5980': 'PFBA', '5977': 'PFHpA', '6508': 'PFNA', '8738': 'PFPeS', '6509': 'PFDA', '8847': 'sum20'}      # SANDRE codes
def _year(p):
    z = zipfile.ZipFile(p); N = z.namelist(); f = z.open([n for n in N if 'RESULT' in n][0]); h = next(f).decode('utf8').strip().split(','); ix = [h.index(k) for k in ('referenceprel','cdparametre','rqana','cdunitereference')]; pat = re.compile(b'FLUORO|PFAS'); R = []
    for l in f:
        if pat.search(l):
            r = next(csv.reader([l.decode('utf8', 'replace')]))
            if r[ix[1]] in CODE and r[ix[3]] == '133': R.append([r[i] for i in ix[:3]])      # unit 133 is micrograms per litre
    R = pd.DataFrame(R, columns=['ref','a','rq']); S = set(R.ref); P = pd.read_csv(io.TextIOWrapper(z.open([n for n in N if 'PLV' in n][0]), 'utf8', errors='replace'), dtype=str, usecols=['referenceprel','cddept','cdreseau','cdreseauamont','dateprel','ugelib']); return R, P[P.referenceprel.isin(S)]
def build(raw=RAW, out=PROC):
    raw.mkdir(parents=True, exist_ok=True); Z = []
    for y, s in FILES.items():
        p = raw/f'dis-{y}.zip'; Z.append(p)
        if not p.exists(): urllib.request.urlretrieve(f'{BASE}{s}/dis-{y}.zip', p)
        print(y, hashlib.sha256(p.read_bytes()).hexdigest())
    with ProcessPoolExecutor(4) as e: O = list(e.map(_year, Z))
    R, P = pd.concat([o[0] for o in O]), pd.concat([o[1] for o in O]).drop_duplicates('referenceprel'); t = R.rq.str.replace(',', '.').str.extract(r'^\s*(<)?\s*(\d*\.?\d+)\s*$'); R['nd'], R['x'] = t[0].notna(), 1000*pd.to_numeric(t[1]); R['a'] = R.a.map(CODE); R = R[R.x.notna()]; R = R[~(R.a.isin(['PFOS','PFOA'])&R.nd&(R.x > 4))]; R['v'] = R.x.where(~R.nd, 0.)
    P['ps'] = P.cdreseauamont.fillna('N'+P.cdreseau.fillna('')); P['PWSID'] = P.cddept+'|'+P.ugelib.fillna(P.ps); R = R.merge(P, left_on='ref', right_on='referenceprel'); k = ['ps','dateprel']; m = R.groupby(k).agg(PWSID=('PWSID','first'), State=('cddept','first')); w = m.join(R.pivot_table(index=k, columns='a', values='v', aggfunc='mean').reindex(columns=[*PFAS, 'sum20']).round(4)).reset_index().rename(columns={'dateprel': 'date'})
    u = {v: i for i, v in enumerate(sorted(w.PWSID.unique()), 1)}; w['PWSID'] = w.PWSID.map(u).map('FR{:05d}'.format); w['typ'], w['pop'] = '', np.nan; w.to_csv(out/'france_points.csv.gz', index=False); return w
def load(out=PROC):
    if not (out/'france_points.csv.gz').exists(): build()
    return pd.read_csv(out/'france_points.csv.gz', parse_dates=['date'], dtype={'PWSID': str, 'ps': str, 'State': str})
if __name__ == '__main__': w = build(); print(w.shape, w.ps.nunique(), w.PWSID.nunique())
