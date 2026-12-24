"""Consistency of the manuscript with results and journal limits."""
import json, re
import pandas as pd
from pathlib import Path
R = Path(__file__).resolve().parents[2]
M = Path(__file__).resolve().parents[2]/'manuscript'; T = (M/'Final_Manuscript_text.md').read_text()
def test_no_unfilled_values(): assert '{{' not in T and 'nan' not in T.lower().split()
def test_no_typed_results():
    """Decimals in the Results template must come from result files, apart from the regulatory limit and the stated error size."""
    t = (M/'manuscript.md').read_text(); u = re.sub(r'\{\{\w+\}\}', '', t[t.index('# Abstract'):t.index('# Data availability')]); assert set(re.findall(r'\d+,\d{3}(?:,\d{3})*', u)) <= {'3,300', '10,000', '1,000', '2,000', '3,000', '8,800', '1,534'} and not re.search(r'\b\d+ (?:sampling )?events', u)      # system sizes, settings and numbers of cited studies
    r = t[t.index('# Results'):t.index('# Discussion')]; r = re.sub(r'\{\{\w+\}\}|width=[\d.]+in', '', r); assert set(re.findall(r'\d+\.\d+', r)) <= {'4.0', '4.05', '0.2'}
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
    assert order(r'Supplementary Fig\. (\d+)') == list(range(1, 8)) and order(r'Supplementary Tables? (\d+(?:(?:, | and |–)\d+)*)') == list(range(1, 27))
    assert all((R/f'figures/Figure_{k}.png').exists() for k in (1, 2, 3, 4, *[f'S{i}' for i in range(1, 8)])) and all((R/f'tables/Table_{k}.csv').exists() for k in (1, 2, *[f'S{i}' for i in range(1, 27)]))
    assert len(list((R/'figures').glob('*.png'))) == 11 and len(list((R/'tables').glob('*.csv'))) == 28
def test_headline_values():
    v = json.loads((M/'values.json').read_text()); e = json.loads((M.parent/'results/e1_summary.json').read_text())
    for a in ('PFOS', 'PFOA'): assert v[f'unc_{a}'] == f"{100*e[a]['unconfirmed']:.0f}" and v[f'mis_{a}'] == f"{100*e[a]['missed']:.0f}"


def test_every_planned_test_is_listed():
    t = pd.read_csv(R/'tables/Table_S26.csv'); assert len(t) == 28 and t['Adjusted P'].between(0, 1).all()
    x = json.loads((R/'results/x_confirmatory.json').read_text()); q = t[(t.Data == 'California')&t.Comparison.str.startswith('Any-PFAS')].set_index('Compound')['Adjusted P']
    assert all(abs(q[a]-x[a]['wells']['C1']['p_holm']) < 6e-4 for a in ('PFOS','PFOA')) and '## Statistics and reproducibility' in (R/'manuscript/Final_Manuscript_text.md').read_text()


def test_federal_trigger_is_reported():
    """The rule in force does better where laboratories report lower; the paper must say so in the abstract and discussion."""
    x = json.loads((R/'results/x_trigger.json').read_text()); a = T[T.index('# Abstract'):T.index('# Introduction')]; d = T[T.index('# Discussion'):T.index('# Methods')]
    assert all(x['california'][t]['u5_minus_trigger']['ci'][0] > 0 and x[g][t]['G1']['p_holm'] > .05 for t in ('PFOS','PFOA') for g in ('california','france')); assert 'trigger levels missed fewer' in a and 'gains from other PFAS remain unresolved' in a and 'Whether other PFAS add to them is unresolved: the planned test did not confirm a benefit' in d and 'no confirmed benefit' not in T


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
    for s in ('brought no improvement', 'This gain did not transfer', 'did not pass its planned test', 'were not clear', 'not confirmed as a prompt', 'Averaging more recent samples did not help', 'No concentration gave a safe lower cut-off', 'clear only in Massachusetts', 'remained hard to foresee', 'but not for PFOA', 'miss rates exceeded the target', 'slower laboratory drift could contribute', 'date and method cannot be separated', 'so this says nothing about the cause', 'it made no difference'): assert s in r, s
def test_like_for_like_models_and_weighting():
    """The transfer claim rests on the restricted national models; weighted misses are given for both sources; no result is called 'next year'."""
    m = json.loads((R/'results/e14_matched_models.json').read_text()); c, f = (json.loads((R/f'results/{k}.json').read_text()) for k in ('x_confirmatory','x_france')); r = T[T.index('# Results'):T.index('# Discussion')]
    for t in ('PFOS','PFOA'):
        for k in ('as in California','as in France'): assert m[t][k]['minus_rule']['ci'][1] < 0 and f"{-100*m[t][k]['minus_rule']['est']:.1f}" in r
        for o in (c[t]['wells_ipw'], f[t]['weighted']): assert f"{100*o['miss_any']['est']:.1f}%" in r and f"{100*o['miss_random']:.1f}%" in r
    assert 'the restricted model' in r and 'next year' not in T and 'probably understate the misses' in r and 'weaker random baseline' in T[:T.index('# Introduction')]
def test_batches():
    """Same-day results against results weeks apart: large changes, median well, the confounding of date and method, and the withdrawn arguments."""
    b = json.loads((R/'results/x_batches.json').read_text()); r = T[T.index('# Results'):T.index('# Discussion')]; assert (R/'supplementary/PROTOCOL_8_batches_and_matched_models.md').exists()
    K = ('same day, one analysis date','same day, two analysis dates','1 to 45 days apart'); a, d = T[T.index('# Abstract'):T.index('# Introduction')], T[T.index('# Discussion'):T.index('# Methods')]; s2 = (R/'tables/Table_S13.csv').read_text()
    for t in ('PFOS','PFOA'):
        q = b[t]['typical']['primary']; assert q['45 days minus two dates']['large_wells']['ci'][0] > 0 and f"{100*q[K[2]]['top5_share']:.0f}%" in r and f"{100*q[K[1]]['two_methods']/b[t]['primary']['n'][K[1]]['pairs']:.0f}%" in r and all(f"{100*q[k]['median_sd']['est']:.1f}%" in r and f"{100*q[k]['large_wells']['est']:.0f}%" in r for k in K)
    assert b['PFOS']['typical']['primary']['45 days minus two dates']['median_sd']['ci'][0] < 0 and 'date and method cannot be separated' in r and 'varied no more over weeks' in r and 'came from a minority' in r and 'minority of wells' in d and 'Two methods (%)' in s2
    assert 'ame-day' not in a and 'nitrate changes' in a and 'A plausible cause is' in d and not re.search(r'agreed within about a tenth|suggesting the water', T)
    assert b['together']['same day, two analysis dates']['ci'][0] > 0 and 'but not between same-day results' not in T
def test_prior_work_and_novelty():
    """The closest precedent, the overlapping deposit and EPA's assumption are stated; the novelty claim does not rest on risk control."""
    i, d = T[T.index('# Introduction'):T.index('# Results')], T[T.index('# Discussion'):T.index('# Methods')]
    for s in ('closest precedent concerns arsenic', 'overlaps directly with our first question', "EPA's simulations treat entry-point concentrations as constant", 'no study has measured nationally', 'judged monthly sampling of little use'): assert s in i, s
    assert 'miss rate is controlled' not in i and 'variability built into EPA' not in d and 'The idea is not new' in d and '40 CFR 141.24' in d
    assert not pd.read_csv(R/'tables/Table_2.csv').astype(str).apply(lambda c: c.str.contains('this study')).any().any()
def test_corrections_after_review_4():
    """French values below the threshold, the weighted comparison and the direction test are reported with their old values."""
    f, o, m = (json.loads((R/f'results/{k}.json').read_text()) for k in ('x_france','correction_before','x_mechanism')); o = o['before protocol 9']; d = T[T.index('## Departures from the protocols'):T.index('## Use of a large language model')]
    assert f"from {o['french_limit']['first_over']} to {f['french_limit']['first_over']}" in d and 'SEUIL’' in d and 'counting traces as non-detects changed no conclusion' in T and (R/'supplementary/PROTOCOL_9_corrections_after_review_4.md').exists()
    assert all(abs(x['weighted']['followup_model']-x['weighted']['followup_any']) < .005 for x in (f['PFOS'], f['PFOA'])) and 'both more often than chance' not in T and all(m[t]['direction']['p'] < .01 for t in ('PFOS','PFOA'))
def test_unmeasured_pfas_and_weights():
    """Protocol 10: PFAS that were not measured are disclosed, the wording on other PFAS follows the rule fixed in the protocol, and concentrations replace the source of the water as explanation."""
    x, g, c = (json.loads((R/f'results/{k}.json').read_text()) for k in ('x_coverage','x_trigger','x_confirmatory')); r, d, m = T[T.index('# Results'):T.index('# Discussion')], T[T.index('# Discussion'):T.index('# Methods')], T[T.index('# Methods'):]; assert (R/'supplementary/PROTOCOL_10_measured_compounds_and_weights.md').exists()
    M = x['measured']; assert 'those not measured counted as not detected' in r and 'was not measured in the first sample counted as not detected' in m and all(f"{100*M[k]['four_missing']:.0f}%" in r for k in ('california','states')) and 'PFAS that was not measured counts as not detected' in T[T.index('**Table 2.'):]
    for k in ('california','states','france'):
        for t in ('PFOS','PFOA','either'): assert abs(x['planned'][k][t]['G1']['est']-g[k][t]['G1']['est']) < 1e-12 and x['planned'][k][t]['later'] == g[k][t]['later'] and x['complete'][k]['points'] < x['planned'][k]['points']
    f = {k: [x[v][k][t]['G1']['ci'][1] < 0 for v in ('planned','weighted','complete','complete, weighted') for t in ('PFOS','PFOA','either')] for k in ('california','france')}; assert all(any(v) and not all(v) for v in f.values()) and 'leave the question unresolved in both places' in r and 'a substitute for a low reporting limit' not in r
    a = x['mix']; assert a['PFOS']['california']['standardized_minus_national']['ci'][1] < 0 < a['PFOA']['california']['standardized_minus_national']['ci'][1] and 'groundwater changed less' not in d and 'first exceedances there were higher' in d and 'with higher first exceedances' in T[:T.index('# Introduction')]
    assert 'Three separate monitoring programmes' in d and 'ndependent sources' not in T and 'EPA warns against comparisons between states' in r and 'only Michigan labels' in d
    for t in ('PFOS','PFOA'): assert abs(x['model, complete points'][t]['all']['C3']['est']-c[t]['wells']['C3']['est']) < 1e-9
def test_first_sample_limits():
    """Limits by point and date: highest limit of the non-detects, 0 where one is not given, and non-detects left out."""
    from src import limits; import tempfile; from pathlib import Path as Q; o = Q(tempfile.mkdtemp()); d = pd.to_datetime(['2020-01-01']*3+['2019-01-01']); r = limits.save('x', ['A']*4, d, ['PFOS','PFOS','PFOA','PFOS'], [True, True, False, True], [2, None, 1, 9], ['non-detect','non-detect','number',limits.FAR], o).set_index(['date','a'])
    k = pd.Timestamp('2020-01-01'); assert r.loc[(k, 'PFOS'), 'nd_limit'] == 0 and pd.isna(r.loc[(k, 'PFOA'), 'nd_limit']) and r.loc[(k, 'PFOA'), 'limit'] == 1 and r.loc[(pd.Timestamp('2019-01-01'), 'PFOS'), 'left_out'] == 1
def test_weights_reach_the_whole_population():
    """Inverse chances of a later sample, uncapped, restore the size of the population when the model holds the grouping variable."""
    import numpy as np; from experiments.coverage import chance; r = np.random.default_rng(0); z = r.random(4000) < .3; k = r.random(4000) < np.where(z, .8, .3); w = chance(z[:, None].astype(float), k, np.ones(4000), cap=False); assert abs(w.sum()/4000-1) < .01 and abs(w[z].sum()/z.sum()-1) < .01 and (w[~k] == 0).all()
def test_cost_and_workload():
    """Review 6: the cost range follows from the visits and EPA's two prices; the workload of local calibration and the share of units that can be used are in the text."""
    v = json.loads((R/'results/x_population.json').read_text())['visits_either']; c = v['cost']; a, b = c['without_blank'], c['blank_where_first_sample_held_PFAS']; r, d, m = T[T.index('# Results'):T.index('# Discussion')], T[T.index('# Discussion'):T.index('# Methods')], T[T.index('# Methods'):]
    assert (c['sample'], c['blank']) == (309, 273) and abs(b['rule']-582*v['per_found']) < 1e-6 and abs(b['random']-(309+273*v['detected_share'])*v['random_per_found']) < 1e-6; q = [f"${round(x, -2):,.0f}" for x in (a['rule'], b['rule'], a['random'], b['random'])]; assert f'{q[0]} to {q[1]}, against {q[2]} to {q[3]} at random' in r
    assert 'about a quarter of that of random' not in T and 'the rule changes their order, not the cost' in d and 'which we did not price and which may cost more' in d and 'Method 537.1' in m
    p = json.loads((R/'results/x_practice.json').read_text())['PFOS']['france']['local']; w = next(x['workload'] for x in p['results'] if x['systems'] == 20 and x['target'] == .1); f = pd.read_csv(R/'results/x_france_risk.csv'); f = f[(f.target == 'PFOS')&(f.alpha == .1)].followup.mean(); n = json.loads((R/'results/x_france.json').read_text())['PFOS']['censored']['systems']
    assert f'raised follow-up from {100*f:.0f}% to {100*w:.0f}% of points' in r and 'unit in twelve' in r and round(n/p['systems_with_exceedance']) == 12 and 'about half of all points' in d and 'retrained with our code' in d
def test_run_time():
    L = [json.loads(f.read_text()) for f in (R/'results/experiment_logs').glob('*.json')]; g = next(x['seconds'] for x in json.loads((R/'results/e10_runtime.json').read_text())['runtime'] if x['model'] == 'gbm')
    assert len(L) == 27 and {(x['mode'], x['cores'], x['jobs']) for x in L} == {('full', 4, 3)} and 25 < sum(x['seconds'] for x in L)/60 < 40 and .5 < g < 1.5 and 'about half an hour with three processes on four CPU cores' in T and 'about a second' in T
def test_rule_is_defined_with_its_limits():
    """The 13 PFAS and their limits in the text are those in the code and, where the raw file is present, those in UCMR 5, which used Method 533 for all of them."""
    import zipfile, pytest; from src.california import MRL; from src.data import PFAS, RAW; s = T[T.index('The any-PFAS rule counts a result at or above'):]; s = s[s.index(': ')+2:s.index('. ')]
    g = {p: int(re.search(r'\((\d) ng/L\)', q).group(1)) for q in s.split('; ') for p in re.split(r', | and ', q[:q.index(' (')])}; assert g == MRL and set(g) == set(PFAS) and 'every PFAS in the laboratory report' not in T
    if not (RAW/'ucmr5.zip').exists(): pytest.skip('raw UCMR 5 file not present')
    d = pd.read_csv(zipfile.ZipFile(RAW/'ucmr5.zip').open('UCMR5_All.txt'), sep='\t', dtype=str, encoding='latin1', usecols=['Contaminant','MRL','MethodID'], nrows=300000); d = d[d.Contaminant.isin(PFAS)].drop_duplicates(); assert set(d.MethodID) == {'EPA 533'} and {k: round(1000*float(v)) for k, v in zip(d.Contaminant, d.MRL)} == MRL and len(d) == 13
