"""Every reader accounts for each record: a value it cannot read must be counted, not dropped in silence. Small made-up files with one unreadable value go through the real readers."""
import json, zipfile, pandas as pd, pytest
from src import counts, data, california, france, states
C = lambda p: json.loads((p/counts.F).read_text())
def total(g, bad, n): assert g['records'] == n == sum(g['became'].values()) and g['became'].get(f'not readable: {bad}') == 1, g
def tsv(p, member, head, rows, sep='\t'):
    with zipfile.ZipFile(p, 'w') as z:
        for m, h, r in ([(member, head, rows)] if isinstance(member, str) else zip(member, head, rows)): z.writestr(m, '\n'.join(sep.join(map(str, x)) for x in [h, *r])+'\n')
def test_france(tmp_path, monkeypatch):
    monkeypatch.setattr(france, 'FILES', {2025: 'x'}); L = [('p1', '6561', '<0,002'), ('p1', '5347', '0,005'), ('p1', '8847', '<SEUIL'), ('p1', '6830', 'TRACES'), ('p1', '6025', 'ILLISIBLE'), ('p2', '8847', 'ILLISIBLE'), ('p2', '6561', '0,004'), ('p2', '5347', '<0,010')]
    tsv(tmp_path/'dis-2025.zip', ('DIS_RESULT.txt','DIS_PLV.txt'), (['referenceprel','cdparametre','rqana','cdunitereference','libmajparametre'], ['referenceprel','cddept','cdreseau','cdreseauamont','dateprel','ugelib']), ([(p, a, f'"{v}"', '133', 'PERFLUORO PFAS') for p, a, v in L], [('p1', '001', 'r', 'u', '2025-01-01', 'X'), ('p2', '001', 'r', 'u', '2025-06-01', 'X')]), ',')
    w = france.build(tmp_path, tmp_path); g = C(tmp_path); total(g['France, single PFAS'], 'ILLISIBLE', 6); total(g['France, sum of 20 PFAS'], 'ILLISIBLE', 2); assert g['France, single PFAS']['became']['left out: traces, not quantified'] == 1 and g['France, single PFAS']['became']['left out: limit above 4 ng/L'] == 1
    r = w[w.date == '2025-01-01'].iloc[0]; assert r.sum20 == 0 and r.PFOS == 0 and r.PFOA == 5; q, n = france.with_traces(france.load(tmp_path), tmp_path); assert n == 1 and (q.PFHxS == 0).sum() == 1
def test_california(tmp_path, monkeypatch):
    H = [*california.USE, 'Sample Time', 'Analysis Date', 'Method']; k = {v: n for n, v in california.NAME.items()}; k.update({v: n for n, v in california.CHEM.items()}); R = []
    for a, d, v, nd, u in (('PFOS', '01-01-2024', '5', 'N', 'NG/L'), ('PFOA', '01-01-2024', '', 'Y', 'NG/L'), ('PFOA', '03-01-2024', 'ILLEGIBLE', 'N', 'NG/L'), ('PFOS', '03-01-2024', '6', 'N', 'UG/L'), ('nitrate', '01-01-2024', '2', 'N', 'MG/L'), ('nitrate', '03-01-2024', 'ILLEGIBLE', 'N', 'MG/L')):
        r = dict.fromkeys(H, ''); r.update({'Water System Number': 'CA1', 'PS Code': 'CA1_1', 'Sampling Point Name': 'WELL 1', 'Facility Type': 'WL', 'Sample Date': d, 'Analysis Date': d, 'Lab Name': 'L', 'Analyte Name': k[a], 'Units of Measure': u, 'Less Than Reporting Level': nd, 'Reporting Level': '2', 'Result': v}); R.append([r[h] for h in H])
    monkeypatch.setattr(california, 'SHA', {'A': ''}); tsv(tmp_path/'A.zip', 'a.txt', H, R); california.build(tmp_path, tmp_path); california.build_records(tmp_path, tmp_path); g = C(tmp_path); total(g['California, PFAS'], 'ILLEGIBLE', 4); total(g['California, single PFOS and PFOA results'], 'ILLEGIBLE', 4); assert g['California, PFAS']['became']['left out: other unit'] == 1
    california.build_chemistry(tmp_path, tmp_path); total(C(tmp_path)['California wells, other constituents (non-detects not used)'], 'ILLEGIBLE', 2)
def test_five_states(tmp_path):
    B = {'State': 'MI', 'PWSID': 'MI1', 'Sample Point ID': 'S', 'Sample Type': 'RT', 'Sample Date': '01/01/2020', 'Population Served': '9', 'Reporting Level': '2 NG/L'}; pd.DataFrame([dict(B, Contaminant='PFOS', Detected='Yes', **{'Concentration (ng/L)': '5'}), dict(B, Contaminant='PFOA', Detected='No', **{'Concentration (ng/L)': '-'}), dict(B, Contaminant='PFBS', Detected='Yes', **{'Concentration (ng/L)': 'ILLEGIBLE'}), dict(B, Contaminant='PFNA', Detected='Unknown', **{'Concentration (ng/L)': '-', 'Reporting Level': ''})]).to_csv(tmp_path/'e.csv', index=False)
    w = states.build(tmp_path/'e.csv', tmp_path); g = C(tmp_path)['Five states']; total(g, 'ILLEGIBLE', 4); assert g['became']['left out: neither concentration nor limit'] == 1 and w.PFBS.isna().all() and w.PFNA.isna().all() and w.PFOA.iloc[0] == 0
def test_national(tmp_path, monkeypatch):
    H = ['PWSID','FacilityID','SamplePointID','Size','FacilityWaterType','CollectionDate','Contaminant','AnalyticalResultValue','AnalyticalResultsSign','SampleEventCode','Region','State']; b = lambda c, v, s: ['A', '1', '1', 'S', 'GW', '1/1/2024', c, v, s, 'SE1', '1', 'MA']; R = [b('PFOS', '.005', '='), b('PFOA', '', '<'), b('PFBS', '', '='), b('PFNA', 'ILLEGIBLE', '=')]; P = tmp_path/'z.zip'
    tsv(P, ('UCMR5_All.txt','UCMR5_AddtlDataElem.txt','UCMR5_ZIPCodes.txt','UCMR3_All.txt'), (H, ['PWSID','FacilityID','SamplePointID','SampleEventCode','AdditionalDataElement','Response'], ['PWSID','ZIPCODE'], H), (R, [('A', '1', '1', 'SE1', 'PFASTreatment', 'NMT')], [('A', '01234')], R)); monkeypatch.setattr(data, 'fetch', lambda *_: zipfile.ZipFile(P))
    t, _ = data.build(tmp_path, tmp_path); g = C(tmp_path); total(g['UCMR 5'], 'ILLEGIBLE', 4); total(g['UCMR 3'], 'ILLEGIBLE', 4); assert g['UCMR 5']['became']['not readable: '] == 1 and t.PFOS.iloc[0] == 5 and t.PFOA.iloc[0] == 0 and 'PFBS' not in t      # an empty value without '<' is not a non-detect
def test_saved_counts():
    """The tables in use were built by readers that accounted for every record, and nothing unreadable is left."""
    g = json.loads((data.PROC/counts.F).read_text()); assert set(g) == {'UCMR 5','UCMR 3','California, PFAS','California, single PFOS and PFOA results','California wells, other constituents (non-detects not used)','Five states','France, single PFAS','France, sum of 20 PFAS'}
    for k, v in g.items(): assert v['records'] == sum(v['became'].values()) and not any(n.startswith(counts.BAD) for n in v['became']), k
def test_weighted_workload():
    """Points followed up by the model reach the summed weight of the rule; with equal weights the number is the same as before."""
    import numpy as np; from experiments.external import top, upto; r = np.random.default_rng(0); s, w, a = r.random(500), r.gamma(1, 1, 500), r.random(500) < .2; f = upto(s, w, w[a].sum()); assert w[a].sum() <= w[f].sum()+1e-9 <= w[a].sum()+w.max()+1e-6 and s[f].min() > s[~f].max(); assert (upto(s, np.ones(500), a.sum()) == top(s, a.sum())).all()
