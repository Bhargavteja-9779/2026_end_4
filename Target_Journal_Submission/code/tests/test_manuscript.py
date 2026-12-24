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
def test_numbered_in_order_of_citation():
    """Main and supplementary figures and tables are all cited, first in the order of their numbers, and each has a file."""
    t = re.sub(r'!\[.*?\]\(.*?\)|^\*\*Table .*?$|^\|.*?$', '', T[T.index('# Introduction'):], flags=re.M); one = lambda s: [int(v) for v in re.findall(r'\d+', s)]
    def order(p):
        o = []
        for g in re.findall(p, t):
            for v in one(g): o += [] if v in o else [v]
        return o
    assert order(r'(?<!Supplementary )Fig\. (\d+)') == [1, 2, 3, 4] and order(r'(?<!Supplementary )Table (\d+)') == [1, 2]
    assert order(r'Supplementary Fig\. (\d+)') == list(range(1, 8)) and order(r'Supplementary Tables? (\d+(?:(?:, | and |–)\d+)*)') == list(range(1, 25))
    assert all((R/f'figures/Figure_{k}.png').exists() for k in (1, 2, 3, 4, *[f'S{i}' for i in range(1, 8)])) and all((R/f'tables/Table_{k}.csv').exists() for k in (1, 2, *[f'S{i}' for i in range(1, 25)]))
    assert len(list((R/'figures').glob('*.png'))) == 11 and len(list((R/'tables').glob('*.csv'))) == 26
def test_headline_values():
    v = json.loads((M/'values.json').read_text()); e = json.loads((M.parent/'results/e1_summary.json').read_text())
    for a in ('PFOS', 'PFOA'): assert v[f'unc_{a}'] == f"{100*e[a]['unconfirmed']:.0f}" and v[f'mis_{a}'] == f"{100*e[a]['missed']:.0f}"


def test_every_planned_test_is_listed():
    t = pd.read_csv(R/'tables/Table_S24.csv'); assert len(t) == 28 and t['Adjusted P'].between(0, 1).all()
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
    d = max(g[k][t]['miss']['PFOA and PFOS triggers only']['est']-g[k][t]['miss']['federal trigger']['est'] for k in g for t in ('PFOS','PFOA')); assert f'at most {100*d:.1f} percentage points' in T and 'proposed to remove the trigger levels' in T
    assert '(usually one)' in T and 'had only one later sample' in T and pd.read_csv(R/'tables/Table_S1.csv').columns[1] == 'Later samples'


def test_rule_is_reported_with_workload_and_stronger_baseline():
    """The abstract gives the workload and the random comparison with the gain, and the exploratory baseline is labelled so."""
    b = json.loads((R/'results/x_baseline.json').read_text()); n = b['national']; a = T[T.index('# Abstract'):T.index('# Introduction')]; r = lambda k: [f"{100*n[t]['miss'][k]['est']:.0f}" for t in ('PFOA','PFOS')]
    assert f"from {r('over')[0]}% to {'–'.join(r('any'))}% but doubled the workload" in a and f"random follow-up left {'–'.join(r('random'))}%" in a and 1.9 < n['followup']['any']/n['followup']['over'] < 2.2
    assert not re.search(r'halv(ed|ing) ', T) and 'exploratory comparison' in T and (R/'supplementary/PROTOCOL_7_baseline_and_later_results.md').exists()
def test_stronger_baseline_agrees_with_other_stages():
    b, x, e = (json.loads((R/f'results/{f}.json').read_text()) for f in ('x_baseline', 'x_trigger', 'e9_errors'))
    for t in ('PFOS','PFOA'):
        for g in ('california','france','states'):
            for k, n in (('baseline','PFOA or PFOS at UCMR 5 limits'), ('any','any PFAS at UCMR 5 limits')): assert abs(b[g][t]['miss'][k]['est']-x[g][t]['miss'][n]['est']) < 1e-12
            assert b[g][t]['miss']['any']['est'] < b[g][t]['miss']['random']['est'] < b[g][t]['miss']['baseline']['est']
        u = b['unconfirmed'][t]; q = sum(v['none_reported'] for v in u.values()); m = sum(v['n'] for v in u.values()); assert m == e[t]['unconfirmed_n'] and abs(q/m-e[t]['unconfirmed_later_zero']) < 1e-12
def test_place_in_the_federal_rule():
    """40 CFR 141.902(b)(1)(vi) and (b)(2)(i): a result below 4 ng/L does not allow three-yearly monitoring."""
    i, d = T[T.index('# Introduction'):T.index('# Results')], T[T.index('# Discussion'):T.index('# Methods')]; assert 'starts with quarterly sampling' in i and 'below the trigger levels' in i and 'does not fill a gap in the federal rule' in d and 'whatever the other PFAS show' in d
def test_negative_results_stay_in_the_main_text():
    r = T[T.index('# Results'):T.index('# Discussion')]
    for s in ('brought no improvement', 'This gain did not transfer', 'did not pass its planned test', 'were not clear', 'not confirmed as a prompt', 'Averaging more recent samples did not help', 'No concentration gave a safe lower cut-off', 'clear only in Massachusetts', 'remained hard to foresee', 'but not for PFOA', 'miss rates exceeded the target', 'slower laboratory drift could contribute', 'so this says nothing about the cause', 'it made no difference'): assert s in r, s
def test_like_for_like_models_and_weighting():
    """The transfer claim rests on the restricted national models; weighted misses are given for both sources; no result is called 'next year'."""
    m = json.loads((R/'results/e14_matched_models.json').read_text()); c, f = (json.loads((R/f'results/{k}.json').read_text()) for k in ('x_confirmatory','x_france')); r = T[T.index('# Results'):T.index('# Discussion')]
    for t in ('PFOS','PFOA'):
        for k in ('as in California','as in France'): assert m[t][k]['minus_rule']['ci'][1] < 0 and f"{-100*m[t][k]['minus_rule']['est']:.1f}" in r
        for o in (c[t]['wells_ipw'], f[t]['weighted']): assert f"{100*o['miss_any']['est']:.1f}%" in r and f"{100*o['miss_random']:.1f}%" in r
    assert 'the restricted model' in r and 'next year' not in T and 'probably understate the misses' in r and 'weaker random baseline' in T[:T.index('# Introduction')]
def test_batches():
    """Same-day results analysed on two dates: variation, share left for changes between dates, and the withdrawn argument on PFOS and PFOA."""
    b = json.loads((R/'results/x_batches.json').read_text()); r = T[T.index('# Results'):T.index('# Discussion')]; assert (R/'supplementary/PROTOCOL_8_batches_and_matched_models.md').exists()
    for t in ('PFOS','PFOA'): s = b[t]['primary']['share_not_batch']; assert s['ci'][0] > .5 and f"{100*s['est']:.0f}% ({'95% CI ' if t == 'PFOS' else ''}{100*s['ci'][0]:.0f} to {100*s['ci'][1]:.0f}%)" in r
    assert b['together']['same day, two analysis dates']['ci'][0] > 0 and 'but not between same-day results' not in T
def test_prior_work_and_novelty():
    """The closest precedent, the overlapping deposit and EPA's assumption are stated; the novelty claim does not rest on risk control."""
    i, d = T[T.index('# Introduction'):T.index('# Results')], T[T.index('# Discussion'):T.index('# Methods')]
    for s in ('closest precedent concerns arsenic', 'overlaps directly with our first question', "EPA's simulations treat entry-point concentrations as constant", 'no study has measured nationally', 'judged monthly sampling of little use'): assert s in i, s
    assert 'miss rate is controlled' not in i and 'variability built into EPA' not in d and 'The idea is not new' in d and '40 CFR 141.24' in d
    assert not pd.read_csv(R/'tables/Table_2.csv').astype(str).apply(lambda c: c.str.contains('this study')).any().any()
