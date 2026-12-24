"""Consistency of the manuscript with results and journal limits."""
import json, re
import pandas as pd
from pathlib import Path
R = Path(__file__).resolve().parents[2]
M = Path(__file__).resolve().parents[2]/'manuscript'; T = (M/'Final_Manuscript_text.md').read_text()
def test_no_unfilled_values(): assert '{{' not in T and 'nan' not in T.lower().split()
def test_no_typed_results():
    """Decimals in the Results template must come from result files, apart from the regulatory limit and the stated error size."""
    t = (M/'manuscript.md').read_text(); r = t[t.index('# Results'):t.index('# Discussion')]; r = re.sub(r'\{\{\w+\}\}|width=[\d.]+in', '', r); assert set(re.findall(r'\d+\.\d+', r)) <= {'4.0', '4.05', '0.2'}
def test_limits():
    a = re.search(r'# Abstract\n\n(.*?)\n\n#', T, re.S).group(1); assert len(a.split()) <= 150; assert len(re.search(r'# (.*?) \{', T).group(1).split()) <= 15; assert len(re.findall(r'^\d+\\\. ', T, re.M)) <= 60
def test_figures_cited():
    for i in range(1, 9): assert f'(Fig. {i}' in T or f', Fig. {i}' in T or f'Fig. {i}' in T.split('**Fig. ')[0] or T.count(f'Fig. {i}') >= 2
    assert 'Table 1' in T
def test_headline_values():
    v = json.loads((M/'values.json').read_text()); e = json.loads((M.parent/'results/e1_summary.json').read_text())
    for a in ('PFOS', 'PFOA'): assert v[f'unc_{a}'] == f"{100*e[a]['unconfirmed']:.0f}" and v[f'mis_{a}'] == f"{100*e[a]['missed']:.0f}"


def test_every_planned_test_is_listed():
    t = pd.read_csv(R/'tables/Table_S18.csv'); assert len(t) == 28 and t['Adjusted P'].between(0, 1).all()
    x = json.loads((R/'results/x_confirmatory.json').read_text()); q = t[(t.Data == 'California')&t.Comparison.str.startswith('Any-PFAS')].set_index('Compound')['Adjusted P']
    assert all(abs(q[a]-x[a]['wells']['C1']['p_holm']) < 6e-4 for a in ('PFOS','PFOA')) and '## Statistics and reproducibility' in (R/'manuscript/Final_Manuscript_text.md').read_text()


def test_federal_trigger_is_reported():
    """The rule in force does better where laboratories report lower; the paper must say so in the abstract and discussion."""
    x = json.loads((R/'results/x_trigger.json').read_text()); a = T[T.index('# Abstract'):T.index('# Introduction')]; d = T[T.index('# Discussion'):T.index('# Methods')]
    assert all(x['california'][t]['u5_minus_trigger']['ci'][0] > 0 and x[g][t]['G1']['p_holm'] > .05 for t in ('PFOS','PFOA') for g in ('california','france')); assert 'trigger levels missed fewer' in a and 'no confirmed benefit' in a and 'could not confirm that other PFAS add' in d


def test_treatment_does_not_explain():
    x = json.loads((R/'results/x_treatment.json').read_text())
    for t in ('PFOS','PFOA'): r = x[t]; assert r['never']['n']+r['always']['n']+r['changed']['n'] == r['all']['n'] and abs(r['never']['unconfirmed']['est']-r['all']['unconfirmed']['est']) < .025
    assert 'Treatment did not explain the disagreement' in T and '## Treatment' in T


def test_later_samples_and_proposal():
    x = json.loads((R/'results/x_describe.json').read_text())['later_samples']; g = json.loads((R/'results/x_trigger.json').read_text())
    for t in ('PFOS','PFOA'): assert sum(r['n'] for r in x[t]) == json.loads((R/'results/e1_summary.json').read_text())[t]['eps']
    d = max(g[k][t]['miss']['PFOA and PFOS triggers only']['est']-g[k][t]['miss']['federal trigger']['est'] for k in g for t in ('PFOS','PFOA')); assert f'at most {100*d:.1f} percentage points' in T
    assert '(usually one)' in T and 'Supplementary Table 20' in T
