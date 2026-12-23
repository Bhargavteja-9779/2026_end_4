"""Download UCMR 3/5 and build compact entry-point-by-event tables."""
import hashlib, io, urllib.request, zipfile
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]
RAW, PROC = ROOT/'data/raw', ROOT/'data/processed'
SRC = {'ucmr5': ('https://www.epa.gov/system/files/other-files/2023-08/ucmr5-occurrence-data.zip',
                 '313c88a247ab41c7e0c5da9487241a96f1cb03418c79db50261d6e4e74158f2a'),
       'ucmr3': ('https://www.epa.gov/system/files/other-files/2024-04/ucmr3-occurrence-data.zip',
                 'ac915f673cb8a13bd35c874b681811e91f64ba7822201af655a85d51e8e88bca')}
PFAS = ['PFOS','PFOA','PFHxS','PFBS','PFHxA','PFPeA','PFBA','PFHpA','PFNA','6:2 FTS','HFPO-DA','PFPeS','PFDA']
KEY = ['PWSID','FacilityID','SamplePointID']

def fetch(name, raw=RAW):
    raw.mkdir(parents=True, exist_ok=True); url, sha = SRC[name]; p = raw/f'{name}.zip'
    if not p.exists(): p.write_bytes(urllib.request.urlopen(url, timeout=120).read())
    got = hashlib.sha256(p.read_bytes()).hexdigest()
    if got != sha: print(f'WARNING {name}: checksum differs from the analysed release ({got})')
    return zipfile.ZipFile(p)

def _read(z, member, **k):
    return pd.read_csv(io.BytesIO(z.read(member)), sep='\t', encoding='latin1', dtype=str, keep_default_na=False, na_values=[''], **k)      # one facility is called 'NA'

def events(d):
    """One row per entry point and collection date; repeated results of one date are averaged. In 150 events some PFAS were collected on another date; they must not share a row, or later results would enter the index sample."""
    idx = KEY+['date']; w = d.pivot_table(index=idx, columns='Contaminant', values='v', aggfunc='mean').round(6)
    m = d[d.Contaminant.isin(PFAS)].groupby(idx).agg(SampleEventCode=('SampleEventCode','min'), Size=('Size','first'), water=('FacilityWaterType','first'), Region=('Region','first'), State=('State','first'))
    return m.join(w, how='inner').reset_index()
def build(raw=RAW, out=PROC):
    out.mkdir(parents=True, exist_ok=True); z = fetch('ucmr5', raw)
    use = KEY+['Size','FacilityWaterType','CollectionDate','Contaminant','AnalyticalResultValue','SampleEventCode','Region','State']
    d = _read(z, 'UCMR5_All.txt', usecols=use); d = d[d.Contaminant.isin(PFAS+['lithium'])].copy()
    d['v'] = pd.to_numeric(d.AnalyticalResultValue).fillna(0)*1000          # ng/L; non-detect = 0
    d['date'] = pd.to_datetime(d.CollectionDate, format='mixed')
    idx = KEY+['SampleEventCode']; t = events(d)
    a = _read(z, 'UCMR5_AddtlDataElem.txt')
    a = a[a.AdditionalDataElement.isin(['PFASOccurrence','PotentialPFASSources','PFASTreatment','TreatmentInformation'])]
    g = a.groupby(idx+['AdditionalDataElement']).Response.agg(lambda s: '|'.join(sorted(set(s.dropna())))).unstack()
    t = t.merge(g.reset_index(), on=idx, how='left')
    zc = _read(z, 'UCMR5_ZIPCodes.txt').groupby('PWSID').ZIPCODE.min().str[:3].rename('zip3')
    t = t.merge(zc.reset_index(), on='PWSID', how='left')
    t.to_csv(out/'ucmr5_events.csv.gz', index=False)
    u = _read(fetch('ucmr3', raw), 'UCMR3_All.txt', usecols=['PWSID','Contaminant','AnalyticalResultValue'])
    u = u[u.Contaminant.isin(['PFOS','PFOA','PFHxS','PFBS','PFHpA','PFNA'])]
    u['v'] = pd.to_numeric(u.AnalyticalResultValue)*1000
    h = u.groupby('PWSID').agg(u3_max=('v','max'), u3_det=('v','count')).fillna(0).reset_index(); h.to_csv(out/'ucmr3_pws.csv.gz', index=False)
    return t, h

def load(out=PROC):
    k = dict(dtype={c: str for c in KEY+['Region','State','zip3','PWSID']})
    if not (out/'ucmr5_events.csv.gz').exists(): build()
    t = pd.read_csv(out/'ucmr5_events.csv.gz', parse_dates=['date'], keep_default_na=False, na_values=[''], **k)
    return t, pd.read_csv(out/'ucmr3_pws.csv.gz', dtype={'PWSID': str})
if __name__ == '__main__':
    t, h = build(); print(t.shape, h.shape)
