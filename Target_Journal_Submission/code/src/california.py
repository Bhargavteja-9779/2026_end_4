"""California drinking-water PFAS results (State Water Board, Division of Drinking Water): compact point-by-date table."""
import hashlib, io, re, urllib.request, zipfile
import numpy as np, pandas as pd
from .data import RAW, PROC, PFAS
from . import counts, limits
BASE = 'https://www.waterboards.ca.gov/drinking_water/certlic/drinkingwater/documents/edtlibrary/'
SHA = {'SDWIS3': 'a7ef7913fa70d12bfd0559dccd6f144d64df63b8e0e601abaf9c381b6e6b748a', 'SDWIS4': '14a2f83751fa771fd4577a7d1a3964a52c7d392618a4ca66151f910225db2378', 'SDWIS5': '3fc0b16c8e06b46a314d5b4a429b23208c61629fbf9afcf81e61703ef9d12a1c'}
NAME = {'PERFLUOROCTANE SULFONIC ACID (PFOS)': 'PFOS', 'PERFLUOROCTANOIC ACID (PFOA)': 'PFOA', 'PERFLUOROHEXANE SULFONIC ACID (PFHxS)': 'PFHxS', 'PERFLUOROBUTANE SULFONIC ACID (PFBS)': 'PFBS', 'PERFLUOROHEXANOIC ACID (PFHXA)': 'PFHxA', 'PERFLUOROPENTANOIC ACID (PFPEA)': 'PFPeA', 'PERFLUOROBUTANOIC ACID (PFBA)': 'PFBA', 'PERFLUOROHEPTANOIC ACID (PFHPA)': 'PFHpA', 'PERFLUORONONANOIC ACID (PFNA)': 'PFNA', 'PERFLUOROOCTANE SULFONIC ACID 6:2 FTS': '6:2 FTS', 'HFPO-DA': 'HFPO-DA', 'PERFLUOROPENTANESULFONIC ACID (PFPES)': 'PFPeS', 'PERFLUORODECANOIC ACID (PFDA)': 'PFDA'}
MRL = {'PFOS': 4, 'PFOA': 4, 'PFHxS': 3, 'PFBS': 3, 'PFHxA': 3, 'PFPeA': 3, 'PFBA': 5, 'PFHpA': 3, 'PFNA': 4, '6:2 FTS': 5, 'HFPO-DA': 5, 'PFPeS': 4, 'PFDA': 3}      # UCMR 5 minimum reporting levels, ng/L
PROCESS = r'EFF|INF|VESSEL|LEAD|\bLAG\b|GAC|\bIX|MIDP|PORT|TRAIN|COMB|TREAT|TRT|BLEND|\bRO\b|\bPRE\b|\bPOST\b|\bBED\b|%|PFAS|AFTER|TANK|PLANT'
USE = ['Water System Number','Federal Water System Classification','Population Served','PS Code','Sampling Point Name','Facility Type','Sample Date','Lab Name','Analyte Name','Units of Measure','Less Than Reporting Level','Reporting Level','Result']

def _lines(z):
    keep = tuple(k.encode() for k in NAME); f = z.open(z.namelist()[0]); yield next(f)
    for l in f:
        if any(k in l for k in keep): yield l
def _value(t):
    """Concentration (non-detects 0) and what became of each record."""
    nd = t['Less Than Reporting Level'] == 'Y'; v = pd.to_numeric(t.Result, errors='coerce').where(~nd, 0.); far = nd&t.a.isin(['PFOS','PFOA'])&(pd.to_numeric(t['Reporting Level'], errors='coerce') > 4)
    return v, counts.label(t.Result, nd, [(v < 0, 'negative'), (far, 'limit above 4 ng/L'), (t['Units of Measure'].str.upper() != 'NG/L', 'other unit')])
def build(raw=RAW, out=PROC):
    raw.mkdir(parents=True, exist_ok=True); D = []
    for n, sha in SHA.items():
        p = raw/f'{n}.zip'
        if not p.exists(): urllib.request.urlretrieve(BASE+n+'.zip', p)
        if hashlib.sha256(p.read_bytes()).hexdigest() != sha: print(f'WARNING {n}: checksum differs from the analysed release; the State updates this file')
        D.append(pd.read_csv(io.BytesIO(b''.join(_lines(zipfile.ZipFile(p)))), sep='\t', dtype=str, quoting=3, encoding='latin1', usecols=USE))
    t = pd.concat(D, ignore_index=True).apply(lambda s: s.str.strip()); t = t[t['Analyte Name'].isin(NAME)]; t['a'] = t['Analyte Name'].map(NAME); t['v'], L = _value(t); counts.save('California, PFAS', L, out); limits.save('california', t['PS Code'], pd.to_datetime(t['Sample Date'], format='%m-%d-%Y'), t.a, L != counts.NUM, t['Reporting Level'], L, out)
    t = t[L.isin([counts.NUM, counts.ND])].copy(); t['date'] = pd.to_datetime(t['Sample Date'], format='%m-%d-%Y'); t['rl'] = pd.to_numeric(t['Reporting Level'], errors='coerce').replace(0, np.nan)
    k = ['PS Code','date']; dup = t[t.a.isin(['PFOS','PFOA'])]; dup = dup[dup.duplicated(k+['a'], keep=False)][k+['a','v','rl','Lab Name','Facility Type']]
    m = t.groupby(k).agg(PWSID=('Water System Number','first'), cls=('Federal Water System Classification','first'), pop=('Population Served','first'), name=('Sampling Point Name','first'), typ=('Facility Type','first'), lab=('Lab Name', lambda z: z.iloc[0] if z.nunique() == 1 else ''))
    m['lab'] = m.lab.fillna('').map({v: i for i, v in enumerate(sorted(set(m.lab.fillna(''))-{''}), 1)}).fillna(0).astype(int)      # laboratory code, 0 when unknown or mixed
    w = t.pivot_table(index=k, columns='a', values='v', aggfunc='mean').reindex(columns=PFAS); w = m.join(w.round(4)).reset_index().rename(columns={'PS Code': 'ps'}); w['process'] = w.name.fillna('').str.upper().str.contains(PROCESS).astype(int)
    w.to_csv(out/'california_points.csv.gz', index=False); dup.rename(columns={'PS Code': 'ps','Lab Name': 'lab','Facility Type': 'typ'}).to_csv(out/'california_duplicates.csv.gz', index=False); return w, dup
CHEM = {'NITRATE': 'nitrate', 'CONDUCTIVITY @ 25 C UMHOS/CM': 'conductivity', 'CHLORIDE': 'chloride', 'SULFATE': 'sulfate', 'TDS': 'solids'}
def _chem(p):
    z = zipfile.ZipFile(p); f = z.open(z.namelist()[0]); h = [x.strip() for x in next(f).decode('latin1').rstrip().split('\t')]; I = [h.index(k) for k in ('PS Code','Sample Date','Analyte Name','Result','Less Than Reporting Level','Facility Type')]; O = []; keep = {k.encode() for k in CHEM}
    for l in f:
        q = l.split(b'\t')
        if len(q) > max(I) and q[I[2]].strip() in keep and q[I[5]].strip() == b'WL': O.append([q[i].decode('latin1').strip() for i in I[:5]])
        elif len(q) <= max(I) and any(k in l for k in keep): O.append(['','','','incomplete line',''])
    return pd.DataFrame(O, columns=['ps','date','a','v','nd'])
def build_chemistry(raw=RAW, out=PROC):
    """Detected nitrate, conductivity, chloride, sulfate and dissolved solids in wells with any PFOS or PFOA detection (protocols 3 and 4)."""
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as e: t = pd.concat(e.map(_chem, [raw/f'{n}.zip' for n in SHA]))
    w = load(out)[0]; w = w[(w.typ == 'WL')&(w.process == 0)]; g = w.groupby('ps')[['PFOS','PFOA']].max(); t = t.reset_index(drop=True); x = pd.to_numeric(t.v, errors='coerce'); L = counts.label(t.v, t.nd == 'Y', [(x <= 0, 'zero or negative'), (t.v == 'incomplete line', 'incomplete line')]); counts.save('California wells, other constituents (non-detects not used)', L, out); t = t.assign(v=x)[(L == counts.NUM)&t.ps.isin(g.index[(g > 0).any(axis=1)])]; t['a'] = t.a.map(CHEM); t['date'] = pd.to_datetime(t.date, format='%m-%d-%Y'); c = t.groupby(['ps','date','a']).v.mean().unstack().round(4).reset_index(); c.to_csv(out/'california_chemistry.csv.gz', index=False); return c
def build_records(raw=RAW, out=PROC):
    """Single PFOS and PFOA results of the untreated wells, not averaged by day, with sampling time, analysis date, laboratory and method (protocol 8)."""
    D = []
    for n in SHA:
        z = zipfile.ZipFile(raw/f'{n}.zip'); f = z.open(z.namelist()[0]); h = next(f); D.append(pd.read_csv(io.BytesIO(h+b''.join(l for l in f if b'(PFOS)' in l or b'(PFOA)' in l)), sep='\t', dtype=str, quoting=3, encoding='latin1', usecols=USE+['Sample Time','Analysis Date','Method']))
    t = pd.concat(D, ignore_index=True).apply(lambda s: s.str.strip()); t = t[t['Analyte Name'].isin([k for k, v in NAME.items() if v in ('PFOS','PFOA')])]; t['a'] = t['Analyte Name'].map(NAME); t['v'], L = _value(t); counts.save('California, single PFOS and PFOA results', L, out); t = t[L.isin([counts.NUM, counts.ND])]
    w = load(out)[0]; t = t[t['PS Code'].isin(w.ps[(w.typ == 'WL')&(w.process == 0)])]; L = {v: i for i, v in enumerate(sorted(t['Lab Name'].unique()), 1)}
    r = pd.DataFrame({'ps': t['PS Code'], 'PWSID': t['Water System Number'], 'date': pd.to_datetime(t['Sample Date'], format='%m-%d-%Y'), 'time': t['Sample Time'], 'analysed': pd.to_datetime(t['Analysis Date'], format='%m-%d-%Y'), 'lab': t['Lab Name'].map(L), 'method': t.Method, 'a': t.a, 'v': t.v}).sort_values(['ps','date','time','analysed','lab','method','a','v']); r.to_csv(out/'california_records.csv.gz', index=False); return r
def load_records(out=PROC):
    if not (out/'california_records.csv.gz').exists(): build_records()
    return pd.read_csv(out/'california_records.csv.gz', parse_dates=['date','analysed'], dtype={'PWSID': str, 'ps': str})
def load(out=PROC):
    if not (out/'california_points.csv.gz').exists(): build()
    return pd.read_csv(out/'california_points.csv.gz', parse_dates=['date'], dtype={'PWSID': str, 'ps': str}), pd.read_csv(out/'california_duplicates.csv.gz', parse_dates=['date'])
if __name__ == '__main__': w, d = build(); print(w.shape, d.shape, w.typ.value_counts().head(4).to_dict(), 'wells kept', w[(w.typ == 'WL')&(w.process == 0)].ps.nunique())
