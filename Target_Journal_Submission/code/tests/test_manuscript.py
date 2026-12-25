"""Consistency of the manuscript with results and journal limits."""
import json, re
import pandas as pd
from pathlib import Path
R = Path(__file__).resolve().parents[2]
M = Path(__file__).resolve().parents[2]/'manuscript'; T = (M/'Final_Manuscript_text.md').read_text()
def supplement():
    """Plain text of the supplement, for facts that are stated there and not in the main text."""
    from docx import Document; return '\n'.join(p.text for p in Document(R/'supplementary/Supplementary_Information.docx').paragraphs)
def test_no_unfilled_values(): assert '{{' not in T and 'nan' not in T.lower().split()
def test_no_typed_results():
    """Decimals in the Results template must come from result files, apart from the regulatory limit and the stated error size."""
    t = (M/'manuscript.md').read_text(); u = re.sub(r'\{\{\w+\}\}', '', t[t.index('# Abstract'):t.index('# Data availability')]); assert set(re.findall(r'\d+,\d{3}(?:,\d{3})*', u)) <= {'3,300', '10,000', '1,000', '2,000', '3,000', '8,800', '1,534'} and not re.search(r'\b\d+ (?:sampling )?events', u)      # system sizes, settings and numbers of cited studies
    r = t[t.index('# Results'):t.index('# Discussion')]; r = re.sub(r'\{\{\w+\}\}|width=[\d.]+in', '', r); assert set(re.findall(r'\d+\.\d+', r)) <= {'4.0', '4.05', '0.2', '0.1'}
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
    assert order(r'Supplementary Figs?\. (\d+(?:(?:, | and )\d+)*)') == list(range(1, 8)) and order(r'Supplementary Tables? (\d+(?:(?:, | and |–)\d+)*)') == list(range(1, 30))
    assert all((R/f'figures/Figure_{k}.png').exists() for k in (1, 2, 3, 4, *[f'S{i}' for i in range(1, 8)])) and all((R/f'tables/Table_{k}.csv').exists() for k in (1, 2, *[f'S{i}' for i in range(1, 30)]))
    assert len(list((R/'figures').glob('*.png'))) == 11 and len(list((R/'tables').glob('*.csv'))) == 31
def test_headline_values():
    v = json.loads((M/'values.json').read_text()); e = json.loads((M.parent/'results/e1_summary.json').read_text())
    for a in ('PFOS', 'PFOA'): assert v[f'unc_{a}'] == f"{100*e[a]['unconfirmed']:.0f}" and v[f'mis_{a}'] == f"{100*e[a]['missed']:.0f}"


def test_every_planned_test_is_listed():
    t = pd.read_csv(R/'tables/Table_S28.csv'); assert len(t) == 28 and t['Adjusted P'].between(0, 1).all()
    x = json.loads((R/'results/x_confirmatory.json').read_text()); q = t[(t.Data == 'California')&t.Comparison.str.startswith('Any-PFAS')].set_index('Compound')['Adjusted P']
    assert all(abs(q[a]-x[a]['wells']['C1']['p_holm']) < 6e-4 for a in ('PFOS','PFOA')) and '## Statistics and reproducibility' in (R/'manuscript/Final_Manuscript_text.md').read_text()


def test_federal_trigger_is_reported():
    """The rule in force does better where laboratories report lower; the paper must say so in the abstract and discussion."""
    x = json.loads((R/'results/x_trigger.json').read_text()); a = T[T.index('# Abstract'):T.index('# Introduction')]; d = T[T.index('# Discussion'):T.index('# Methods')]
    assert all(x['california'][t]['u5_minus_trigger']['ci'][0] > 0 and x[g][t]['G1']['p_holm'] > .05 for t in ('PFOS','PFOA') for g in ('california','france')); assert 'the federal 2 ng/L trigger missed fewer in California' in a and 'so the question is unresolved' in T and 'In California, at similar workload, our results thus support the federal trigger levels' in d and 'in the five states with more follow-up. In France the difference was unclear' in d and 'Whether other PFAS add to them is unresolved: the planned test did not confirm a benefit' in d and 'no confirmed benefit' not in T


def test_treatment_does_not_explain():
    x = json.loads((R/'results/x_treatment.json').read_text())
    for t in ('PFOS','PFOA'): r = x[t]; assert r['never']['n']+r['always']['n']+r['changed']['n'] == r['all']['n'] and abs(r['never']['unconfirmed']['est']-r['all']['unconfirmed']['est']) < .025
    assert 'Treatment did not explain the disagreement' in T and 'a sample was counted as treated when' in T


def test_later_samples_and_proposal():
    x = json.loads((R/'results/x_describe.json').read_text())['later_samples']; g = json.loads((R/'results/x_trigger.json').read_text())
    for t in ('PFOS','PFOA'): assert sum(r['n'] for r in x[t]) == json.loads((R/'results/e1_summary.json').read_text())[t]['eps']
    d = max(g[k][t]['miss']['PFOA and PFOS triggers only']['est']-g[k][t]['miss']['federal trigger']['est'] for k in g for t in ('PFOS','PFOA')); assert f'at most {100*d:.1f} percentage points' in T and 'proposed to remove the trigger levels' in T
    assert 'usually by one sample' in T[:T.index('# Introduction')] and 'had only one later sample' in T and pd.read_csv(R/'tables/Table_S1.csv').columns[1] == 'Later samples'


def test_rule_is_reported_with_workload_and_stronger_baseline():
    """The abstract gives the workload and the random comparison with the gain, and the exploratory baseline is labelled so."""
    b = json.loads((R/'results/x_baseline.json').read_text()); n = b['national']; a = T[T.index('# Abstract'):T.index('# Introduction')]; r = lambda k: [f"{100*n[t]['miss'][k]['est']:.0f}" for t in ('PFOA','PFOS')]
    assert f"from {r('over')[0]}% to {'–'.join(r('any'))}% but doubled visits; as many partly random visits left {'–'.join(r('random'))}%" in a and 1.9 < n['followup']['any']/n['followup']['over'] < 2.2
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
    d = T[T.index('# Discussion'):T.index('# Methods')]; assert "starts with quarterly sampling unless all its results are below the trigger levels, which 'less than 4 ng/L' does not show" in d and 'does not fill a gap in the federal rule' in d and 'whatever the first one shows' in d
def test_negative_results_stay_in_the_main_text():
    r = T[T.index('# Results'):T.index('# Discussion')]
    for s in ('brought no improvement', 'This gain was not confirmed elsewhere', 'did not pass its planned test', 'neither compound showed a clear difference', 'not confirmed as a prompt', 'averaging more recent samples did not help', 'No concentration gave a safe lower cut-off', 'clear only in Massachusetts', 'remained hard to foresee', 'but not for PFOA', 'miss rates exceeded all three targets', 'slower laboratory drift could contribute', 'date and method cannot be separated'): assert s in r, s
    assert 'it made no difference' in supplement() and 'so this says nothing about the cause' in supplement()      # low results and a tenth of the wells followed up
def test_like_for_like_models_and_weighting():
    """The transfer claim rests on the restricted national models; weighted misses are given for both sources; no result is called 'next year'."""
    m = json.loads((R/'results/e14_matched_models.json').read_text()); c, f = (json.loads((R/f'results/{k}.json').read_text()) for k in ('x_confirmatory','x_france')); r = T[T.index('# Results'):T.index('# Discussion')]; S11 = pd.read_csv(R/'tables/Table_S13.csv', dtype=str).set_index(['Compound','Data'])
    for t in ('PFOS','PFOA'):
        for k in ('as in California','as in France'): assert m[t][k]['minus_rule']['ci'][1] < 0
        for n, o in (('California wells, weighted', c[t]['wells_ipw']), ('France, weighted', f[t]['weighted'])): q = S11.loc[(t, n)]; assert o['C1']['ci'][1] < 0 and q['Missed: any PFAS'] == f"{100*o['miss_any']['est']:.1f}" and q['Missed: plus random'] == f"{100*o['miss_random']:.1f}"
    g = [-100*m[t][k]['minus_rule']['est'] for t in m for k in ('as in California','as in France')]; assert f"{min(g):.1f} to {max(g):.1f} fewer with only the predictors available in California or France" in r and 'kept the advantage but raised the misses' in r and 'next year' not in T and 'probably understate the misses' in r and 'a weaker baseline' in r and 'This rule beat random visits in California, France and, less clearly, five states' in T[:T.index('# Introduction')]
def test_batches():
    """Same-day results against results weeks apart: large changes, median well, the confounding of date and method, and the withdrawn arguments."""
    b = json.loads((R/'results/x_batches.json').read_text()); r = T[T.index('# Results'):T.index('# Discussion')]; assert (R/'supplementary/PROTOCOL_8_batches_and_matched_models.md').exists()
    K = ('same day, one analysis date','same day, two analysis dates','1 to 45 days apart'); a, d = T[T.index('# Abstract'):T.index('# Introduction')], T[T.index('# Discussion'):T.index('# Methods')]; s2 = (R/'tables/Table_S15.csv').read_text()
    for t in ('PFOS','PFOA'):
        q = b[t]['typical']['primary']; assert q['45 days minus two dates']['large_wells']['ci'][0] > 0 and f"{100*q[K[2]]['top5_share']:.0f}%" in r and f"{100*q[K[1]]['two_methods']/b[t]['primary']['n'][K[1]]['pairs']:.0f}%" in r and f"{100*q[K[2]]['large_wells']['est']:.0f}% of pairs" in r and all(f"{100*q[k]['median_sd']['est']:.1f} (" in s2 and f"{100*q[k]['large_wells']['est']:.1f} (" in s2 for k in K)
    assert b['PFOS']['typical']['primary']['45 days minus two dates']['median_sd']['ci'][0] < 0 and 'date and method cannot be separated' in r and all(f"{min(v):.0f} to {max(v):.0f}% {w}" in r for v, w in (([100*b[t]['typical']['primary'][k]['median_sd']['est'] for t in ('PFOS','PFOA')], w) for k, w in zip(K, ('with one', 'within a day with two analysis dates', 'over weeks')))) and all(f"{100*b[t]['typical']['primary'][K[2]]['large_pairs']:.0f}% of all pairs" in r for t in ('PFOS','PFOA')) and 'averaged over wells' in s2.splitlines()[0] and 'came from a minority' in r and 'minority of wells' in d and 'Fig. 4a' in d and 'the two parts are not one series' in r and 'Two methods (%)' in s2
    assert 'ame-day' not in a and 'A plausible cause is' in d and not re.search(r'agreed within about a tenth|suggesting the water', T)
    assert b['together']['same day, two analysis dates']['ci'][0] > 0 and 'but not between same-day results' not in T
def test_prior_work_and_novelty():
    """The closest precedent, the overlapping deposit and EPA's assumption are stated; the novelty claim does not rest on risk control."""
    i, d = T[T.index('# Introduction'):T.index('# Results')], T[T.index('# Discussion'):T.index('# Methods')]
    for s in ('closest precedent concerns arsenic', 'overlaps directly with our first question', "EPA's simulations treat entry-point concentrations as constant", 'no study has measured nationally', 'warned about random variation in a single annual measurement', 'data from a second base led them to judge monthly sampling not useful'): assert s in i, s
    assert 'miss rate is controlled' not in i and 'variability built into EPA' not in d and 'The idea is not new' in d and 'already starts quarterly monitoring of all of them' in d
    assert not pd.read_csv(R/'tables/Table_2.csv').astype(str).apply(lambda c: c.str.contains('this study')).any().any()
def test_corrections_after_review_4():
    """French values below the threshold, the weighted comparison and the direction test are reported with their old values."""
    f, o, m = (json.loads((R/f'results/{k}.json').read_text()) for k in ('x_france','correction_before','x_mechanism')); o = o['before protocol 9']; d = supplement(); assert 'before and after these and smaller corrections are in Supplementary Table 29' in T[T.index('## Departures from the protocols'):]
    n = pd.read_csv(R/'tables/Table_S29.csv', dtype=str); n = n[n['Why here'] == 'Correction']; assert n['Either compound'].str.startswith(f"{o['french_limit']['first_over']}, 59%; {f['french_limit']['first_over']}, 60%").any() and n.Result.str.contains('SEUIL’').any() and 'values before and after corrections' in d and len(n) == 6 and 'counting traces as non-detects changed no conclusion' in T and (R/'supplementary/PROTOCOL_9_corrections_after_review_4.md').exists()
    assert all(abs(x['weighted']['followup_model']-x['weighted']['followup_any']) < .005 for x in (f['PFOS'], f['PFOA'])) and 'both more often than chance' not in T and all(m[t]['direction']['p'] < .01 for t in ('PFOS','PFOA'))
def test_unmeasured_pfas_and_weights():
    """Protocol 10: PFAS that were not measured are disclosed, the wording on other PFAS follows the rule fixed in the protocol, and concentrations replace the source of the water as explanation."""
    x, g, c = (json.loads((R/f'results/{k}.json').read_text()) for k in ('x_coverage','x_trigger','x_confirmatory')); r, d, m = T[T.index('# Results'):T.index('# Discussion')], T[T.index('# Discussion'):T.index('# Methods')], T[T.index('# Methods'):]; assert (R/'supplementary/PROTOCOL_10_measured_compounds_and_weights.md').exists()
    M = x['measured']; assert 'PFAS that were not measured counted as not detected' in r and 'was not measured in the first sample counted as not detected' in m and all(f"{100*M[k]['four_missing']:.0f}%" in m for k in ('california','states')) and 'PFAS that was not measured counts as not detected' in T[T.index('**Table 2.'):]
    for k in ('california','states','france'):
        for t in ('PFOS','PFOA','either'): assert abs(x['planned'][k][t]['G1']['est']-g[k][t]['G1']['est']) < 1e-12 and x['planned'][k][t]['later'] == g[k][t]['later'] and x['complete'][k]['points'] < x['planned'][k]['points']
    f = {k: [x[v][k][t]['G1']['ci'][1] < 0 for v in ('planned','weighted','complete','complete, weighted') for t in ('PFOS','PFOA','either')] for k in ('california','france')}; assert all(any(v) and not all(v) for v in f.values()) and 'but not after weighting, so the question is unresolved' in r and 'a substitute for a low reporting limit' not in r
    a = x['mix']; assert a['PFOS']['california']['standardized_minus_national']['ci'][1] < 0 < a['PFOA']['california']['standardized_minus_national']['ci'][1] and 'groundwater changed less' not in d and 'higher first concentrations explain a large part' in d and 'with higher concentrations' in T[:T.index('# Introduction')]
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
    assert 'about a quarter of that of random' not in T and 'the rule changes the order of sampling, not its cost' in d and 'which we did not price and which may cost more' in d and 'Method 537.1' in m and 'one is often contradicted' in supplement()
    p = json.loads((R/'results/x_practice.json').read_text())['PFOS']['france']['local']; w = next(x['workload'] for x in p['results'] if x['systems'] == 20 and x['target'] == .1); f = pd.read_csv(R/'results/x_france_risk.csv'); f = f[(f.target == 'PFOS')&(f.alpha == .1)].followup.mean(); n = json.loads((R/'results/x_france.json').read_text())['PFOS']['censored']['systems']
    assert f'raised follow-up from {100*f:.0f}% to {100*w:.0f}% of sites' in r and 'about one in twelve' in supplement() and round(n/p['systems_with_exceedance']) == 12 and 'about half of all sites' in d and 'retrained with our code' in d
def test_run_time():
    L = [json.loads(f.read_text()) for f in (R/'results/experiment_logs').glob('*.json')]; g = next(x['seconds'] for x in json.loads((R/'results/e10_runtime.json').read_text())['runtime'] if x['model'] == 'gbm')
    assert len(L) == 30 and {x['mode'] for x in L} == {'full'}
    import pytest
    if {(x.get('processor'), x['cores'], x['jobs']) for x in L} != {('Intel(R) Xeon(R) Processor @ 2.10GHz', 4, 3)}: pytest.skip('logs are not those of the run described in the paper; times on other hardware may differ')
    assert 25 < sum(x['seconds'] for x in L)/60 < 40 and .5 < g < 1.5 and 'about half an hour with three processes on four CPU cores' in T and 'about a second' in T
def test_rule_is_defined_with_its_limits():
    """The 13 PFAS and their limits in the text are those in the code and, where the raw file is present, those in UCMR 5, which used Method 533 for all of them."""
    import zipfile, pytest; from src.california import MRL; from src.data import PFAS, RAW; s = T[T.index('The any-PFAS rule follows up a site if'):]; s = s[s.index(': ')+2:s.index('. ')]
    g = {p: int(re.search(r'\((\d) ng/L\)', q).group(1)) for q in s.split('; ') for p in re.split(r', | and ', q[:q.index(' (')])}; assert g == MRL and set(g) == set(PFAS) and 'every PFAS in the laboratory report' not in T
    if not (RAW/'ucmr5.zip').exists(): pytest.skip('raw UCMR 5 file not present')
    d = pd.read_csv(zipfile.ZipFile(RAW/'ucmr5.zip').open('UCMR5_All.txt'), sep='\t', dtype=str, encoding='latin1', usecols=['Contaminant','MRL','MethodID'], nrows=300000); d = d[d.Contaminant.isin(PFAS)].drop_duplicates(); assert set(d.MethodID) == {'EPA 533'} and {k: round(1000*float(v)) for k, v in zip(d.Contaminant, d.MRL)} == MRL and len(d) == 13
def test_terms_and_labels():
    """Round 7: one word for sampling locations, percentage points for differences, first sample throughout, and labels of the figures."""
    t = T[T.index('# Introduction'):T.index('# Data availability')]+supplement(); t = re.sub(r'percentage points|entry points? to the distribution|entry points? that reached|sampling points?( name| elsewhere)?|points for PFOS and PFOA are shifted', '', t)
    assert not re.search(r'[Ii]ndex (sample|result)|sibling', t) and not re.search(r'(?<!entry )\bpoints\b', t), re.findall(r'.{30}\bpoints\b.{20}', t)
    f = (R/'code/src/figures.py').read_text(); assert 'Wrong decisions' not in f and 'Day 0' not in f and 'Decisions that differed (%)' in f and 'Any PFAS, or detecting sibling' not in f
    assert all(not re.search(r'points\b', c.replace('percentage points', '')) and c not in ('Points','Entry points','Target') for i in ('1', '2', *[f'S{k}' for k in range(1, 30)]) for c in pd.read_csv(R/f'tables/Table_{i}.csv').columns if i not in ('S18','S22','S23','S25','S4'))
def test_two_sets_of_rates_are_explained():
    """Round 7: the rule has other percentages in Table 2 than in the planned tests, and the text says why."""
    r = T[T.index('## The rule beat random follow-up in California and France, less clearly in five states'):T.index('## Results change between dates')]; assert 'Unlike in Table 2, later results were also censored at UCMR 5 limits' in r and 'compound in question only, a weaker baseline' in r
def test_every_protocol_is_in_the_table():
    d = pd.read_csv(R/'tables/Table_S26.csv', dtype=str, keep_default_na=False); f = list((R/'supplementary').glob('PROTOCOL*.md')); assert len(d) == len(f) == 11 and list(d.Status[:3]) == ['Planned']*3 and all(d.Status[6:] == 'Exploratory')
    for k in range(2, 12): h = next(x for x in f if x.name.startswith(f'PROTOCOL_{k}_')).read_text(); assert f'Date: {d.Date[k-1]} December 2026' in h
def test_gain_within_systems():
    """Review 8: the part of the gain that is left for a utility choosing among its own sites, with every data set that does not show it."""
    w = json.loads((R/'results/x_within.json').read_text())['systems']; a, r, d = T[T.index('# Abstract'):T.index('# Introduction')], T[T.index('# Results'):T.index('# Discussion')], T[T.index('# Discussion'):T.index('# Methods')]; e = w['national']['either']; b = json.loads((R/'results/x_baseline.json').read_text())
    assert e['within']['ci'][0] > 0 and e['share_within']['est'] < .5 and abs(e['whole']['est']-e['within']['est']-e['between']['est']) < 1e-9 and f"An estimated {100-100*e['share_within']['est']:.0f}% (95% CI {100-100*e['share_within']['ci'][1]:.0f} to {100-100*e['share_within']['ci'][0]:.0f}%) of the national gain came from finding affected systems" in r and f"An estimated {100-100*e['share_within']['est']:.0f}% of the national gain" in d and not re.search('(More than half|Most) of (the|this) gain', T)
    assert w['france']['PFOA']['within']['ci'][0] < 0 and all(w['states'][t]['within']['ci'][0] <= 0 for t in ('PFOS','PFOA','either')) and 'except for PFOA alone, in France, but not in the five states' in r and 'the five states showed no clear gain' in d
    for g in w:
        for t in ('PFOS','PFOA'): assert abs(w[g][t]['whole']['est']-(b[g][t]['miss']['random']['est']-b[g][t]['miss']['any']['est'])) < 1e-9
def test_split_of_the_gain():
    """The two parts add up, and a system whose sites are all flagged adds nothing within systems."""
    import numpy as np; from experiments.within import split; n = np.zeros(8, bool); a = np.array([1,1,1,1,1,0,0,0], bool); o = split(n, a, {'x': a.copy()}, np.array(['A']*4+['B']*4), 20); r = o['x']
    assert o['mixed']['systems'] == 1 and o['mixed']['flagged'] == 1 and abs(r['whole']['est']-(5-25/8)/5) < 1e-12 and abs(r['within']['est']-(5-4-1/4)/5) < 1e-12 and abs(r['between']['est']+r['within']['est']-r['whole']['est']) < 1e-12 and r['mixed_found'] == 1 and abs(r['mixed_expected']-.25) < 1e-12
    n, a = np.zeros(12, bool), np.array([1]*4+[0]*4+[1,1,0,0], bool); y = a.copy(); y[8:] = [1,0,1,0]; o = split(n, a, {'x': y}, np.array(['A']*4+['B']*4+['C']*4), 20)['x']; assert abs(o['within']['est']) < 1e-12 and o['whole']['est'] > 0      # A is all flagged, B not at all, and in C the rule does as well as chance
def test_federal_average():
    """Review 8: Table 1 and the abstract use zero for values below 4 ng/L, the values as reported are given too, and most falls end above 2 ng/L."""
    x = json.loads((R/'results/x_within.json').read_text()); q = [x['four quarters'][t]['next four quarters, below 4 ng/L as zero'] for t in ('PFOS','PFOA')]; n = [x['four quarters'][t]['next four quarters, as reported'] for t in ('PFOS','PFOA')]; p = lambda v, k: [f"{100*u[k]:.0f}" for u in v]; a, r, m = T[T.index('# Abstract'):T.index('# Introduction')], T[T.index('# Results'):T.index('# Discussion')], T[T.index('# Methods'):]
    assert f"these shares were {'–'.join(p(q, 'unconfirmed'))}% and {'–'.join(p(q, 'missed'))}%" in a and f"With values as reported, {p(n, 'unconfirmed')[0]}% and {p(n, 'unconfirmed')[1]}% were not confirmed" in r
    assert all(x['fall'][t]['below 4 ng/L as zero']['mean_at_least_2']['ci'][0] > .5 for t in ('PFOS','PFOA')) and 'only to calculate the running annual average (40 CFR 141.903(f)(1)(iv))' in m and 'as fixed in the fifth protocol' in m
def test_late_results_are_given():
    """Results named in protocols 1 to 10 that had been left out: all in Table S28, season and trend also in the text."""
    v = {t: json.loads((R/'results/x_mechanism.json').read_text())[t]['variance'] for t in ('PFOS','PFOA')}; assert max(u['season_share'] for u in v.values()) < .001 and 'explained less than 0.1% of the variation within wells, and linear trends about a quarter' in T and 'earlier versions of this paper had left out' in T
    d = pd.read_csv(R/'tables/Table_S29.csv', dtype=str); l = d[d['Why here'] == 'Reported late']; assert set(l.Protocol) == {str(k) for k in range(1, 11)} and set(d['Why here']) == {'Reported late','Correction','Detail'} and 'Reported late' in pd.read_csv(R/'tables/Table_S26.csv').columns
def test_variation_against_other_studies():
    """Review 9: well averages are compared with well or pair averages of other studies, the median well is given separately, and Wisconsin is not left out."""
    x = json.loads((R/'results/x_estimates.json').read_text()); b = [z for t in ('PFOS','PFOA') for z in x[t]['X3']['by_lag'] if z['lag'][1] <= 135]; d = T[T.index('# Discussion'):T.index('# Methods')]; v = [100*z['sd_log'] for z in b]; assert len(b) == 4
    assert f'a single result varied by {min(v):.0f} to {max(v):.0f}% within 4.5 months' in d and '18–28% in Massachusetts and 37–43% in Wisconsin at 2 to 20 ng/L' in d and all(z['median_sd'] < z['sd_log'] for z in b) and 'The median California well varied by about' in d
def test_use_of_the_language_model_is_complete():
    """Review 9: every use is named, the separate code is said to come from the same model, and nothing is said about checks by people except in a placeholder."""
    a = T[T.index('## Use of a large language model'):T.index('# Data availability')]; p, q = a.split('\n\n[', 1); c = (M/'cover_letter.md').read_text()
    for s in ('literature', 'study design', 'protocols', 'code', 'separate recalculation', 'tables and figures', 'interpreted', 'corrections', 'internal reviews', 'manuscript', 'cover letter'): assert s in p, s
    assert q.rstrip().endswith(']') and 'model versions and dates' in q and 'full responsibility' in q and not re.search(r'human|checked|verified|approved|responsib', p) and 'The same language model wrote both programs' in T and 'written by the same language model' in supplement() and 'Claude, Anthropic' in c and 'accompany the submission' not in c
def test_protocols_and_their_commits():
    """Supplementary Table 26 gives the commit that added each protocol; later text may only be a dated note at the end. Needs the version history."""
    import subprocess, pytest; d = pd.read_csv(R/'tables/Table_S26.csv', dtype=str); g = lambda *a: subprocess.run(['git', *a], cwd=R, capture_output=True, text=True); assert d.Commit.str.fullmatch('[0-9a-f]{10}').all() and d.Commit.is_unique and 'not registered with an independent service' in T
    if g('cat-file', '-e', d.Commit[0]).returncode: pytest.skip('version history not present')
    for k, c in enumerate(d.Commit, 1):
        f = R/'supplementary/PROTOCOL.md' if k == 1 else next((R/'supplementary').glob(f'PROTOCOL_{k}_*.md')); o = g('show', f'{c}:./supplementary/{f.name}'); n = g('show', '--name-status', '--format=', c, '--', f'supplementary/{f.name}').stdout; assert o.returncode == 0 and n.startswith('A') and f.read_text().startswith(o.stdout)
        r = f.read_text()[len(o.stdout):]; assert not r or (k == 1 and '**Note added on 25 December 2026' in r)
def test_input_files():
    """Checksums in the list are those in the code, files that are present agree, and the national file is dated as in the text."""
    import zipfile, pytest; from src import data, california; from src.inputs import check; d = pd.read_csv(R/'code/data/input_files.csv').set_index('File'); assert d.loc['ucmr5.zip', 'SHA-256'] == data.SRC['ucmr5'][1] and d.loc['ucmr3.zip', 'SHA-256'] == data.SRC['ucmr3'][1] and all(d.loc[f'{k}.zip', 'SHA-256'] == v for k, v in california.SHA.items()) and len(d) == 14 and d['SHA-256'].str.len().eq(64).all()
    assert 'released in August 2026, in the file dated 15 October 2026' in T and 'October 2026 release' not in T
    r = check(); assert 'DIFFERENT' not in r.values() and r['epa_states_export.csv.gz'] == 'same'
    if not (data.RAW/'ucmr5.zip').exists(): pytest.skip('raw UCMR 5 file not present')
    assert zipfile.ZipFile(data.RAW/'ucmr5.zip').getinfo('UCMR5_All.txt').date_time[:3] == (2026, 10, 15)
def test_methods_hold_the_details():
    """Review 9: settings, bands, weights and prices are in the Methods, because the journal allows no Supplementary Methods."""
    m = T[T.index('# Methods'):T.index('# Data availability')]; c = json.loads((R/'code/config/default.json').read_text()); g, f = c['lgbm'], c['rf']
    assert f"Boosting used {g['n_estimators']} trees, a learning rate of {g['learning_rate']}, {g['num_leaves']} leaves, at least {g['min_child_samples']} samples per leaf" in m and f"The forest used {f['n_estimators']} trees with at least {f['min_samples_leaf']} samples per leaf" in m
    for s in ('4.05 to 5, 5 to 6, 6 to 8, 8 to 12, and 12 ng/L or more', 'the time available for later samples', '$309 per sample', 'listed in the repository'): assert (s in m) == (s != 'listed in the repository'), s
def test_share_of_equal_decisions():
    """Review 10: the overall agreement is recomputed from the counts in Supplementary Table 4, stated with its reason in the abstract, Results and Discussion, and given for every data set in Table 1."""
    x = json.loads((R/'results/x_agreement.json').read_text()); c = pd.read_csv(R/'tables/Table_S4.csv', keep_default_na=False).set_index(['target','group','level']); a, r, d = T[T.index('# Abstract'):T.index('# Introduction')], T[T.index('# Results'):T.index('# Discussion')], T[T.index('# Discussion'):T.index('# Methods')]; f = pd.read_csv(R/'tables/Table_1.csv').set_index('Data and outcome')
    for t in ('PFOS','PFOA'):
        q, o, b = c.loc[(t, 'all', 'all')], x[t]['National, all sites'], c.loc[(t, 'band')]; assert (o['sites'], o['first_only'], o['later_only']) == (q.n, q.over_not_confirmed, q.missed) and o['neither'] == q.n-q.index_over-q.missed and abs(o['same_decision']-(1-(q.over_not_confirmed+q.missed)/q.n)) < 1e-12 and b.n.sum() == q.n and b.missed.sum() == q.missed
        assert f"{100*o['same_decision']:.0f}" == '97' and f"{100*o['no_site_exceeds']:.0f}" == '94' and f"at {100*o['neither_share']:.0f}% ({t})".replace('at 93%', 'and 93%') in r and f"{100*o['differ_among_any_exceedance']:.0f}% ({t})" in r and set(f.index) == set(x[t])
        for k, v in x[t].items(): assert v['both']+v['first_only']+v['later_only']+v['neither'] == v['sites'] and f.loc[k, f'{t} same decision (%)'] == round(100*v['same_decision']) and f"{round(100*v['first_only']/(v['both']+v['first_only']))} (" in f.loc[k, f'{t} not confirmed (%)'] and f"{round(100*v['later_only']/(v['both']+v['later_only']))} (" in f.loc[k, f'{t} missed (%)']
    assert 'At 97% of 26,098 US sites' in a and 'mainly because most had no exceedance' in a and 'agreed at 97% of sites for each compound' in r and 'would have been right at 94%' in r and 'same decision at 97% of national sites, mainly because most sites had no exceedance' in d and 'says little about a first exceedance' in d and 'restate counts already saved' in T
def test_wording_after_review_10():
    """Two samples lower one error and raise the other; France is reported at equal concentrations; the closing practices are bounded; the protocols' four days are stated; Table 2 leaves France and the five states to the supplement."""
    a, r, d, m = T[T.index('# Abstract'):T.index('# Introduction')], T[T.index('# Results'):T.index('# Discussion')], T[T.index('# Discussion'):T.index('# Methods')], T[T.index('# Methods'):]; k = {t: json.loads((R/'results/x_extra.json').read_text())[t]['samples_national']['by_k'] for t in ('PFOS','PFOA')}; z = json.loads((R/'results/x_coverage.json').read_text())['mix']
    for t in k: assert f"from {100*k[t]['1']['unconfirmed']:.0f}% to {100*k[t]['2']['unconfirmed']:.0f}%" in r and f"from {100*k[t]['1']['missed']:.0f}% to {100*k[t]['2']['missed']:.0f}%" in r and k[t]['2']['missed'] > k[t]['1']['missed']
    assert 'cut unconfirmed exceedances but raised misses' in d and all(f"{100*z[t]['france']['standardized_minus_national']['est']:.0f} (" in r for t in k) and 'above all at equal concentrations' in d and 'A machine-learning gain was not confirmed elsewhere' in a and 'First results near the limit are provisional' in a and 'Treat a first result just above the limit as provisional' in d and 'sample first where other PFAS listed in Methods were detected' in d and 'Where affordable' in d and 'penalis' not in T
    assert 'written between 22 and 25 December 2026' in m and 'took four days' in m and set(pd.read_csv(R/'tables/Table_2.csv').Data) == {'National','California wells'} and set(pd.read_csv(R/'tables/Table_S11.csv').Data) == {'France','Five states'} and 'Elsewhere the result was mixed (Supplementary Table 11)' in r
def test_references():
    """Review 9: corrected entries, abbreviated journal names, no web pages in the list."""
    r = T[T.index('# References'):]
    for s in ('Barnett, A. G., van der Pols, J. C. & Dobson, A. J.', '**34**, 215–220 (2005)', 'Lin, H.-Y.', 'National Academies of Sciences, Engineering, and Medicine', 'International Conference on Learning Representations 2024', '10.5281/zenodo.25014674', '10.5281/zenodo.25413180'): assert s in r, s
    assert 'Data Finder' not in r and 'waterboards.ca.gov/pfas' not in r and not re.search(r'\*(Environmental|Journal of|International Journal)', r)
def test_codes_are_explained_with_their_tables():
    """Review 9: codes are defined in the legend of each table that uses them."""
    s = supplement(); C = {k: re.search(rf'Supplementary Table {k}\. (.*)', s).group(1) for k in (4, 18, 22, 23, 25)}; assert all(x in C[4] for x in ('ND', 'GW', 'SW', 'GU', 'MX', 'n_later')) and all('CRE-GB, CRE-informed boosting' in C[k] for k in (18, 22, 23, 25)) and all('LR-1' in C[k] for k in (18, 22, 23, 25))
def test_unconfirmed_california_wells():
    """Final check: the wells whose later mean stayed at 2 ng/L or more are all California wells over all later samples, with their numbers, not those of the four quarters."""
    w, g = (json.loads((R/f'results/{k}.json').read_text()) for k in ('x_within','x_agreement')); r, d = T[T.index('# Results'):T.index('# Discussion')], T[T.index('# Discussion'):T.index('# Methods')]; f = {t: w['fall'][t]['below 4 ng/L as zero'] for t in ('PFOS','PFOA')}; s29 = pd.read_csv(R/'tables/Table_S29.csv', dtype=str); s29 = s29[(s29.Protocol == '11')]
    assert [f[t]['n'] for t in f] == [97, 128] and all(f[t]['n'] == g[t]['California wells, all later samples']['first_only'] != g[t]['California wells, each of the next four quarters']['first_only'] for t in f)
    assert f"Of all California wells whose first exceedance was not confirmed over all later samples ({f['PFOS']['n']} for PFOS, {f['PFOA']['n']} for PFOA; values below 4 ng/L as zero), {100*f['PFOS']['mean_at_least_2']['est']:.0f}% (95% CI" in r and f"and {100*f['PFOA']['mean_at_least_2']['est']:.0f}% (" in r and 'Most contradicted California wells, over all later samples, stayed at levels' in d and 'four-quarter wells' not in T
    assert len(s29) == 2 and s29.Result.str.startswith('California wells, all later samples').all() and all(s29[t].iloc[i].endswith(f"n = {w['fall'][t][k]['n']}") for t in f for i, k in enumerate(('below 4 ng/L as zero','as reported')))
def test_sampling_dates():
    """Final check: sampling events dated after the end of sampling given by EPA are counted, kept, and do not move the main shares."""
    d = json.loads((R/'results/x_dates.json').read_text()); e = json.loads((R/'results/e1_summary.json').read_text()); m = T[T.index('# Methods'):]; q = []
    for t in ('PFOS','PFOA'): a, b = d[t]['all dates'], d[t]['without events after the end']; assert a['sites'] == e[t]['eps'] and abs(a['unconfirmed']-e[t]['unconfirmed']) < 1e-12 and b['sites'] < a['sites']; q += [100*abs(a[k]-b[k]) for k in ('unconfirmed','missed','same_decision')]
    assert f"{d['events_after_end']} of {d['sampling_events']:,} sampling events, at {d['sites_with_events_after_end']} sites, carry later dates. We kept them" in m and f'changed by at most {max(q):.1f} percentage points' in m and 'EPA gives December 2025 as the end of sampling' in m and 'The check of sampling dates was added last' in m
def test_labels_after_final_check():
    """Final check: planned tests are called planned with their adjusted p values, the trigger comparison is called a description, and weak results in the five states and California are stated."""
    r, d, a = T[T.index('# Results'):T.index('# Discussion')], T[T.index('# Discussion'):T.index('# Methods')], T[T.index('# Abstract'):T.index('# Introduction')]; J = lambda k: json.loads((R/f'results/{k}.json').read_text()); c, f, p, w, v = (J(k) for k in ('x_confirmatory','x_france','x_practice','x_within','x_coverage')); h = lambda x: f"{x['p_holm']:.2f}"
    assert 'planned as a description, not a test' in r and f"adjusted p = {h(c['PFOS']['wells']['C3'])} for both" in r and f"adjusted p = {h(f['PFOA']['censored']['C2'])})" in r and f"adjusted p = {h(f['PFOS']['censored']['C3'])} and {h(f['PFOA']['censored']['C3'])}" in r and f"beat the first result alone for PFOS but not for PFOA (adjusted p = {h(p['PFOA']['california']['T1'])} and {h(p['PFOA']['france']['T1'])}" in r and r.count('n planned tests in') == 2 and 'passed its planned tests' in r
    z = lambda o: [o[t]['any5_minus_random']['ci'][1] >= 0 for t in ('PFOS','PFOA')]; assert [z(w['rules, below 4 ng/L as zero']['states']), z(v['complete']['states']), z(v['complete']['states with HFPO-DA'])] == [[True, True], [True, True], [True, False]] and 'in all three sensitivity analyses for PFOS and in two for PFOA' in r and 'though not clearly for single compounds in the five states' in d
    q = v['model, complete points']['PFOS']['complete']['C3']; assert q['ci'][0] > 0 and f"missed more for PFOS where all 13 PFAS were measured ({100*q['est']:.1f}, {100*q['ci'][0]:.1f} to {100*q['ci'][1]:.1f}; exploratory)" in r and 'did not transfer' not in T+(M/'cover_letter.md').read_text()
    x = pd.read_csv(R/'results/e5_state_risk.csv'); x = x[(x.model == 'gbm')&(x.unit == 'system')].groupby(['target','alpha'])[['missed','pos']].sum(); x = 100*x.missed/x.pos; assert f"{x['PFOS', .05]:.1f}, {x['PFOS', .1]:.1f} and {x['PFOS', .2]:.1f}% (PFOS)" in supplement()
