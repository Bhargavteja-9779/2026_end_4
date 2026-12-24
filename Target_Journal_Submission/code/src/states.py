"""Other states' PFAS results compiled by EPA (PFAS Analytic Tools, "Drinking Water (State) Data"). EPA offers this file only through a button, so the raw export is not downloaded here."""
import sys, numpy as np, pandas as pd
from .data import PROC, PFAS
from . import counts
URL = 'https://awsedap.epa.gov/public/extensions/PFAS_Metadata/PFAS_Metadata.html'      # button "Drinking Water (State) Data", exported 23 December 2026
KEEP = ['NJ','MA','VT','MI','IL']                                                      # states that report non-detects and have at least 200 repeatedly sampled points
NAME = {'PFHXS': 'PFHxS', 'PFHXA': 'PFHxA', 'PFPEA': 'PFPeA', 'PFHPA': 'PFHpA', 'PFPES': 'PFPeS'}
def build(csv, out=PROC):
    t = pd.read_csv(csv, dtype=str); t['State'] = t.State.str.strip(); t = t[t.State.isin(KEEP)]; t['a'] = t.Contaminant.replace(NAME); t = t[t.a.isin(PFAS)].reset_index(drop=True)
    t['v'] = pd.to_numeric(t['Concentration (ng/L)'], errors='coerce'); x = t['Reporting Level'].fillna('').str.strip(); nd = t.v.isna()&((t.Detected == 'No')|x.str.startswith('<')); r = x.str.extract(r'([\d.E-]+)\s*(UG/L)?'); t['rl'] = pd.to_numeric(r[0], errors='coerce')*np.where(r[1].notna(), 1000, 1)
    t['date'] = pd.to_datetime(t['Sample Date'], format='mixed', errors='coerce'); L = counts.label(t['Concentration (ng/L)'], nd, [(t.v.isna()&~nd&t['Concentration (ng/L)'].isin(['-','']), 'neither concentration nor limit'), (t.a.isin(['PFOS','PFOA'])&nd&(t.rl > 4), 'limit above 4 ng/L'), (t.date.isna(), 'no date'), (t['Sample Point ID'].isna()|t['Sample Point ID'].isin(['MULT','-']), 'no single sampling point'), (t['Sample Type'] == 'FB', 'field blank')]); counts.save('Five states', L, out)
    t['v'] = t.v.fillna(0); t = t[L.isin([counts.NUM, counts.ND])].copy(); t['ps'] = t.PWSID+'|'+t['Sample Point ID']; k = ['ps','date']
    m = t.groupby(k).agg(PWSID=('PWSID','first'), State=('State','first'), pop=('Population Served','first'), typ=('Sample Type','first')); w = m.join(t.pivot_table(index=k, columns='a', values='v', aggfunc='mean').reindex(columns=PFAS).round(4)).reset_index(); w['typ'] = 'mixed'; w.to_csv(out/'states_points.csv.gz', index=False); return w
def load(out=PROC): return pd.read_csv(out/'states_points.csv.gz', parse_dates=['date'], dtype={'PWSID': str, 'ps': str, 'pop': str})
if __name__ == '__main__': w = build(sys.argv[1]); print(w.shape, w.State.value_counts().to_dict(), w.groupby('State').ps.nunique().to_dict())
