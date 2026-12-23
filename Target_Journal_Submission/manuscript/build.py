"""Fill manuscript.md from results/, number citations, write Final_Manuscript.docx and Supplementary_Information.docx."""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np, pandas as pd
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Inches, RGBColor
H = Path(__file__).resolve().parent; R = H.parent; RES, TAB = R/'results', R/'tables'; J = lambda f: json.loads((RES/f).read_text())
T = ('PFOS','PFOA'); p0 = lambda v: f'{100*v:.0f}'; p1 = lambda v: f'{100*v:.1f}'; a3 = lambda v: f'{v:.3f}'
sg = lambda v, k: ('−' if v < 0 else '')+f'{abs(v):.{k}f}'; rng = lambda c, f: f'{f(c[0])} to {f(c[1])}'
lst = lambda v: ', '.join(v[:-1])+' and '+v[-1]
def values():
    V = {}; e1, e2, e3, e9, e11 = J('e1_summary.json'), J('e2_statistics.json'), J('e3_ablation.json'), J('e9_errors.json'), J('e11_matched_workload.json'); d = pd.read_csv(RES/'e1_disagreement.csv', keep_default_na=False); nd = J('e2_nondetect_stratum.json'); e8 = pd.DataFrame(J('e8_trigger.json')); e4 = pd.read_csv(RES/'e4_risk_control.csv'); g5 = pd.read_csv(RES/'e5_region.csv'); s5 = pd.read_csv(RES/'e5_state_risk.csv'); e6 = pd.read_csv(RES/'e6_temporal.csv'); e7 = pd.read_csv(RES/'e7_robustness.csv')
    V['n_ep'], V['n_sys'] = f"{e1['PFOS']['eps']:,}", f"{e1['PFOS']['systems']:,}"; one = 0
    for t in T:
        S = lambda k, v: V.__setitem__(f'{k}_{t}', v); q = d[d.target == t].set_index(['group','level']); z = lambda g, l: q.loc[(g, l)]; A = z('all','all'); E = e11[t]; I = e2[t+'|D']; X = e9[t]
        S('unc', p0(e1[t]['unconfirmed'])); S('unc_ci', rng(e1[t]['unconfirmed_ci'], p0)); S('mis', p0(e1[t]['missed'])); S('mis_ci', rng(e1[t]['missed_ci'], p0)); S('io', f'{int(A.index_over):,}'); S('lo', f'{int(A.later_over):,}'); S('excl', e1[t]['no_repeat'])
        S('sys_unc', p0(X['system_level']['unconfirmed'])); r = lambda l: int(z('band', l).later_over)/int(z('band', l).n); S('b46', p0(r('>4-6'))); S('b12', p0(r('>12'))); S('bnd', p1(r('ND'))); S('ndpos', int(z('band','ND').later_over)); S('z', p0(X['unconfirmed_later_zero'])); S('fc', f"{X['median_abs_fold_change']:.2f}")
        y = [v['unconfirmed'] for v in X['four_sample_symmetry'].values()]; S('sym', f'{p0(min(y))}–{p0(max(y))}'); y = [v['unconfirmed'] for v in X['threshold_sensitivity'].values()]; S('thr', f'{p0(min(y))}–{p0(max(y))}'); S('prev', p1(A.later_over/A.n))
        for k, m in dict(li='logit_index', gb='gbm', rf='rf').items(): S('ap_'+k, a3(I[m]['ap']))
        S('d_cre', sg(I['gbm']['diff'], 4)); S('d_cre_ci', rng(I['gbm']['diff_ci'], lambda v: sg(v, 4)))
        assert max((v['ap'], k) for k, v in I.items() if k != 'cre_gb')[1] == 'rf'; S('d_rf', sg(I['rf']['diff'], 4)); S('d_rf_ci', rng(I['rf']['diff_ci'], lambda v: sg(v, 4)))
        for k, m in dict(creco='-CRE -co-PFAS', sibgeo='-siblings -geography', idx='index result only').items(): S('ab_'+k, a3(e3[t][m]['diff']))
        S('nd_ap', a3(nd[t]['gbm']['ap'])); S('nd_auc', f"{nd[t]['gbm']['auroc']:.2f}"); S('r1_fu', p1(E['index_over_mcl']['followup'])); P = E['any_pfas']; S('any_fu', p0(P['followup'])); S('any_miss', p0(P['miss'])); S('any_ci', rng(P['miss_ci'], p0)); S('gbm_miss', p0(P['gbm']['miss'])); S('gd', p1(-P['gbm']['diff'])); S('gd_ci', rng(sorted(-np.array(P['gbm']['diff_ci'])), p1)); Q = E['any_pfas_or_sibling']; S('sib_miss', p0(Q['miss'])); S('sib_fu', p0(Q['followup']))
        c = e4[(e4.target == t)&(e4.model == 'gbm')].groupby('alpha')[['miss_unit','followup']].mean(); S('crc_m', lst([p1(v) for v in c.miss_unit])); S('crc_f', lst([p0(v) for v in c.followup]))
        s = s5[(s5.target == t)&(s5.model == 'gbm')&(s5.pos > 0)].assign(m=lambda x: x.missed/x.pos)
        for u, k in (('system','sys'), ('state','st')): m = s[s.unit == u].groupby(['alpha','seed']).m.mean().groupby('alpha').mean(); S('st_'+k, lst([p1(v) for v in m])); V[f'_st_{k}_{t}'] = list(m)
        pl = s[s.unit == 'system'].groupby('alpha')[['missed','pos']].sum(); assert all((pl.missed/pl.pos).values <= pl.index.values); S('st_pool', lst([p1(v) for v in pl.missed/pl.pos])); fo = s5[(s5.target == t)&(s5.model == 'gbm')&(s5.alpha == .1)].groupby('unit')[['followed','n']].sum(); S('st_fsys', p0(fo.followed['system']/fo.n['system'])); S('st_fst', p0(fo.followed['state']/fo.n['state']))
        w = e6[(e6.target == t)&(e6.model == 'gbm')]; S('t_ap', a3(w.ap.mean())); m = [w[f'miss_{a}'].mean() for a in (.05, .1, .2)]; S('t_m', lst([p1(v) for v in m])); assert m[1] <= .1 and m[2] <= .2 and m[0] < .06; S('t_r', f"{p0(w['miss_0.1'].min())}–{p0(w['miss_0.1'].max())}")
        k = e7[(e7.target == t)&(e7.model == 'gbm')].groupby(['kind','level']).ap.mean(); S('rb_base', a3(k['train_fraction', 1.])); S('rb_err', a3(k['lab_error_cv', .2])); S('rb_q', a3(k['train_fraction', .25])); S('rb_mrl', a3(k['reporting_limit', 8.]))
        b = e8[e8.target == t].set_index(['rule','samples']); S('tr1', f"{b.loc[('any>=12', 1)].expected_ep:.0f}"); S('tr4', f"{b.loc[('any>=12', 4)].expected_ep:.0f}"); f2 = lambda v: f'{v:.2f}'; f1 = lambda v: f'{v:.1f}'; S('trg', f1(b.loc[('any>=12', 4)].ratio)); S('trg_ci', rng(b.loc[('any>=12', 4)].ratio_ci, f1)); S('trp', f"{100*(b.loc[('any>=12', 4)].ratio-1):.0f}"); S('trm', f2(b.loc[('mean>=12', 4)].ratio)); S('trm_ci', rng(b.loc[('mean>=12', 4)].ratio_ci, f2)); S('n4', f"{int(b.loc[('any>=12', 4)].n_ep):,}")
        x12 = J('e12_rule_checks.json')[t]; G = x12['groups']; assert all(v['diff_ci'][1] < 0 for v in G.values()); S('rnd', p0(G['all']['miss_random'])); S('rd', p1(-G['all']['diff'])); S('rd_ci', rng(sorted(-np.array(G['all']['diff_ci'])), p1)); S('pfbs', f"{x12['single']['PFBS']['relative']:.0f}")
        s13 = J('e13_source_water.json')[t]; S('gw', p0(s13['mean_outcome']['gw'])); S('sw', p0(s13['mean_outcome']['sw'])); S('sw1', p1(s13['single_later_standardised']['diff'])); S('sw1_ci', rng(s13['single_later_standardised']['diff_ci'], lambda v: p1(v).replace('-', '−')))
        S('err_np', p0(X['share_missed']['no PFAS detected in index sample'])); S('err_low', p0(X['share_missed']['later mean 4-6 ng/L'])); S('cau_low', p0(X['share_caught']['later mean 4-6 ng/L'])); assert X['share_missed']['index non-detect'] == 1.0
    q = d[(d.target == 'PFOS')].set_index(['group','level']).n; V['one_later'] = p0(q['n_later','1']/q['all','all']); W = g5.pivot_table(index=['target','region'], columns='model', values='ap'); V['reg_better'], V['reg_total'] = int((W.gbm > W.logit_index).sum()), len(W); V['reg_min'], V['reg_max'] = f'{W.gbm.min():.2f}', f'{W.gbm.max():.2f}'
    rt = {v['model']: v['seconds'] for v in J('e10_runtime.json')['runtime']}; V['rf_sec'] = f"{rt['rf']:.0f}"; assert rt['gbm'] < 1 and 5 < rt['rf']/rt['gbm'] < 7.5
    assert V['sib_fu_PFOS'] == V['sib_fu_PFOA'] and V['any_fu_PFOS'] == V['any_fu_PFOA']
    Z = J('e13_source_water.json'); assert all(Z[t]['mean_outcome']['diff_ci'][0] > 0 for t in T) and Z['PFOS']['single_later_standardised']['diff_ci'][0] > 0 > Z['PFOA']['single_later_standardised']['diff_ci'][0]
    V['st_n'] = sum(m > a for t in T for m, a in zip(V[f'_st_sys_{t}'], (.05, .1, .2))); assert all(m <= a for t in T for m, a in zip(V[f'_st_st_{t}'], (.05, .1, .2)))
    V.update(external(V)); return V
def external(V):
    U = {}; c, s, x, q, o = J('x_confirmatory.json'), J('x_states.json'), J('x_estimates.json'), J('x_extra.json'), J('x_population.json'); mil = lambda k: f"{o[k]['people']/1e6:.1f}"; pt = lambda v: sg(100*v, 1); d3 = lambda v: 'less than 0.001' if v < .001 else f'{v:.3f}'; rk = pd.read_csv(RES/'x_risk_transport.csv')
    U.update(pop_later=f"{o['later']['people']/1e6:.0f}", pop_miss=mil('missed_mcl'), pop_any=mil('missed_any'), sys_miss=o['missed_mcl']['systems'], sys_later=f"{o['later']['systems']:,}"); v = o['visits_either']; rd = lambda z: f"{round(z, -2):,.0f}"
    U.update(v_first=f"{v['first_over']:,}", v_extra=f"{v['extra']:,}", v_found=v['found'], v_per=f"{v['per_found']:.0f}", v_per_ci=rng(v['ci'], lambda z: f'{z:.0f}'), v_rnd=f"{v['random_per_found']:.0f}", v_cost=rd(309*v['per_found']), v_cost_rnd=rd(309*v['random_per_found'])); assert .2 < v['per_found']/v['random_per_found'] < .3 and v['extra'] > v['first_over']
    w = c['PFOS']['wells']; U.update(cw_n=f"{w['n']:,}", cw_sys=f"{w['systems']:,}", pt_n=f"{c['PFOS']['points']['n']:,}", rs_t=p0(c['PFOS']['resampled']['target detected']['share']), rs_n=p0(c['PFOS']['resampled']['none detected']['share']), f_n=f"{s['PFOS']['all']['n']:,}", k_n=f"{x['PFOS']['X4']['n']:,}"); z = [s[t][k]['pos'] for t in T for k in ('MI','IL','VT')]; U.update(f_minpos=min(z), f_maxpos=max(z))
    assert len({d3(c[t]['wells']['C1']['p_holm']) for t in T}) == 1; U['c1_p'] = d3(c['PFOS']['wells']['C1']['p_holm'])
    assert p0(x['PFOS']['X5']['check_above']) == p0(x['PFOA']['X5']['check_above'])
    for t in T:
        S = lambda k, v: U.__setitem__(f'{k}_{t}', v); w, y, f, e, h = c[t]['wells'], x[t], s[t]['all'], c[t]['points'], q[t]
        S('cw_unc', p0(y['X1']['national limits']['unconfirmed'])); S('cw_mis', p0(y['X1']['national limits']['missed'])); S('ca_any', p1(w['miss_any']['est'])); S('ca_rnd', p1(w['miss_random'])); S('c1', pt(w['C1']['est'])); S('c1_ci', rng(w['C1']['ci'], pt)); S('c3', pt(w['C3']['est'])); S('c3_ci', rng(w['C3']['ci'], pt)); S('ca_gb', a3(w['ap_model']['est'])); S('ca_li', a3(w['ap_index']['est'])); S('c2_p', d3(w['C2']['p_holm']))
        assert w['C1']['ci'][1] < 0 and c[t]['wells_ipw']['C1']['ci'][1] < 0 and e['C1']['ci'][1] < 0 and f['C1']['ci'][1] < 0 and w['C2']['ci'][0] > 0 and w['C3']['ci'][0] < 0 < w['C3']['ci'][1] and f['C3']['ci'][0] < 0 < f['C3']['ci'][1] and e['C2']['ci'][0] < 0 < e['C2']['ci'][1] and s[t]['MA']['C1']['ci'][1] < 0 and all(s[t][k]['C1']['ci'][1] >= 0 for k in ('NJ','VT','MI','IL'))
        assert t == 'PFOA' or p0(f['X1 national limits']['unconfirmed']) == V['unc_PFOS']; S('f_unc', p0(f['X1 national limits']['unconfirmed'])); S('f1', pt(f['C1']['est'])); S('f1_ci', rng(f['C1']['ci'], pt)); g = rk[(rk.target == t)&(rk.kind == 'national')].groupby('alpha')[['miss_unit','followup']].mean(); S('rt_m', lst([p1(v) for v in g.miss_unit])); S('rt_f', p0(g.followup[.1])); b = y['X3']['by_lag']; S('sd0', p0(y['X3']['same_day']['sd_log_excluding_identical'])); S('sd1', p0(b[0]['sd_log'])); S('sd9', p0(b[-1]['sd_log'])); assert p0(b[0]['sd_log']) == p0(x['PFOA']['X3']['by_lag'][0]['sd_log']) == p0(x['PFOA']['X3']['by_lag_same_lab'][0]['sd_log']) and p0(b[-1]['sd_log']) == p0(x['PFOA']['X3']['by_lag'][-1]['sd_log']); C = {k['band']: k['rate'] for k in y['curve']}; S('b34', p0(C['3-4'])); S('b45', p0(C['>4-5'])); assert C['ND'] < .01
        r = y['X2']; S('rl_n', p1(r['native']['miss']['0.2'])); S('rl_c', p1(r['national limits']['miss']['0.2'])); assert r['diff_miss']['0.2']['ci'][1] < 0 and r['diff_miss']['0.1']['ci'][0] < 0 < r['diff_miss']['0.1']['ci'][1]; r = y['X5']; S('lo_n', r['found'][0]); S('lo_c', p0(r['check_below'])); S('up', f"{r['upper'][0]:.2f}"); S('up_c', p0(r['check_above'])); S('sdl', p0(y['X3']['by_lag_same_lab'][0]['sd_log']))
        k = y['X4']['by_k']; S('k1', p1(k['1']['wrong'])); S('k4', p1(k['4']['wrong'])); l = y['X4']['four_minus_one']['ci']; assert l[0] < 0 < l[1]; l = h['samples_five_states']['last_minus_first']['ci']; assert l[0] < 0 < l[1]; k = h['samples_national']; S('n1', p1(k['by_k']['1']['wrong'])); S('n2', p1(k['by_k']['2']['wrong'])); assert k['last_minus_first']['ci'][1] < 0 and k['by_k']['2']['missed'] > k['by_k']['1']['missed'] and k['by_k']['2']['unconfirmed'] < k['by_k']['1']['unconfirmed']
        r = h['trigger_wells']['any']['4']; f1 = lambda v: f'{v:.1f}'; f2 = lambda v: f'{v:.2f}'; S('tw', f2(r['ratio'])); S('tw_ci', rng(r['ci'], f2)); S('twp', p0(r['ratio']-1)); N, D = h['shap']['target not detected'], h['shap']['target detected']; S('sh_d', p0(D['index result'])); S('sh_n', p0(N['index result'])); S('sh_o', p0(N['other PFAS']+N['other entry points']))
    return U
FIX = {'ea2024': 'US Environmental Protection Agency. *Economic Analysis for the Final Per- and Polyfluoroalkyl Substances National Primary Drinking Water Regulation*. EPA-815-R-24-001 (2024). https://www.epa.gov/system/files/documents/2024-04/pfas-npdwr_final-rule_ea.pdf.', 'cadata': 'California State Water Resources Control Board, Division of Drinking Water. Laboratory results for public water systems, 2019 to November 2026 (2026). https://www.waterboards.ca.gov/drinking_water/certlic/drinkingwater/EDTlibrary.html.', 'stdata': 'US Environmental Protection Agency. PFAS Analytic Tools: drinking water (state) data (2026). https://awsedap.epa.gov/public/extensions/PFAS_Tools/PFAS_Tools.html.', 'sdwis': 'US Environmental Protection Agency. Safe Drinking Water Information System, public water system inventory, third quarter 2026 (2026). https://echo.epa.gov/tools/data-downloads.', 'fr2024': 'US Environmental Protection Agency. PFAS National Primary Drinking Water Regulation. *Fed. Regist.* **89**, 32532–32757 (2024). https://www.federalregister.gov/documents/2024/04/26/2024-07773/pfas-national-primary-drinking-water-regulation.', 'fr2026': 'US Environmental Protection Agency. Extending the Compliance Deadline for the PFOA and PFOS Maximum Contaminant Levels. *Fed. Regist.* **91**, 29425–29448 (2026). https://www.federalregister.gov/documents/2026/05/20/2026-10086/extending-the-compliance-deadline-for-the-pfoa-and-pfos-maximum-contaminant-levels.', 'tsd': 'US Environmental Protection Agency. *Per- and Polyfluoroalkyl Substances (PFAS) Occurrence and Contaminant Background Support Document for the Final PFAS National Primary Drinking Water Regulation* (2024). https://www.epa.gov/system/files/documents/2024-04/updated-technical-support-document-on-pfas-occurrence_final508.pdf.', 'ucmr5': 'US Environmental Protection Agency. Fifth Unregulated Contaminant Monitoring Rule (UCMR 5) occurrence data, October 2026 release (2026). https://www.epa.gov/dwucmr/occurrence-data-unregulated-contaminant-monitoring-rule.', 'ucmr3': 'US Environmental Protection Agency. Third Unregulated Contaminant Monitoring Rule (UCMR 3) occurrence data (2017). https://www.epa.gov/dwucmr/occurrence-data-unregulated-contaminant-monitoring-rule.', 'crc': 'Angelopoulos, A. N., Bates, S., Fisch, A., Lei, L. & Schuster, T. Conformal risk control. Preprint at https://arxiv.org/abs/2208.02814 (2022).', 'lgbm': 'Ke, G. et al. LightGBM: a highly efficient gradient boosting decision tree. *Advances in Neural Information Processing Systems* **30** (2017). https://papers.nips.cc/paper/6907-lightgbm-a-highly-efficient-gradient-boosting-decision-tree.', 'holm': 'Holm, S. A simple sequentially rejective multiple test procedure. *Scand. J. Stat.* **6**, 65–70 (1979).', 'mashhout': 'Mashhout, H. O. Data and code for Similar counts, different sites: paired evaluation of PFAS monitoring designs across UCMR 3 and UCMR 5. *Zenodo* https://doi.org/10.5281/zenodo.25413179 (2026).', 'ghassemi': 'Ghassemi, S. A. & Hajizadegan, S. Hidden eligibility below a public reporting limit: PFOA/PFOS triennial monitoring and the censored UCMR 5 record (code and data). *Zenodo* https://doi.org/10.5281/zenodo.25014673 (2026).', 'osf': 'Jogiya, D. Analysis plan: purchased water, how sure a flag is, and agreement with state data (EPA UCMR 5 PFAS results). *Open Science Framework* https://doi.org/10.17605/osf.io/3kx7q (2026).'}
def cite(s):
    B = {**json.loads((H/'references.json').read_text()), **FIX}; O = []
    def f(m):
        n = []
        for k in re.findall(r'@([a-z0-9]+)', m.group(1)):
            if k not in O: O.append(k)
            n.append(O.index(k)+1)
        n = sorted(n); g = []
        for i in n:
            if g and i == g[-1][1]+1: g[-1][1] = i
            else: g.append([i, i])
        return '^'+','.join(str(a) if a == b else (f'{a},{b}' if b == a+1 else f'{a}–{b}') for a, b in g)+'^'
    s = re.sub(r' ?\[(@[^\]]+)\]', f, s); assert not set(O)-set(B); return s.replace('{{REFS}}', '\n\n'.join(f'{i+1}. '.replace('. ', '\\. ')+B[k].replace('?. *', '? *') for i, k in enumerate(O))), O, set(B)-set(O)
ABB = {'index_over_mcl': 'Index', 'target_detect': 'Target', 'any_pfas': 'Any', 'logit_index': 'LR-1', 'logit_full': 'LR', 'rf': 'RF', 'gbm': 'GB', 'cre': 'CRE', 'cre_gb': 'CRE-GB', 'rule: any target detection': 'Target', 'rule: index > 4': 'Index'}
def md_table(csv, cols=None, names=None):
    d = pd.read_csv(csv, dtype=str, keep_default_na=False); d = d[cols] if cols else d; d.columns = names or d.columns; d = d.replace(ABB) if names else d; return '\n'.join(['| '+' | '.join(d.columns)+' |', '|'+'---|'*len(d.columns)]+['| '+re.sub(r'(?<!\w)-(?=\d)', '−', ' | '.join(r))+' |' for r in d.values.astype(str)])
def border(c, **k):
    b = c._tc.get_or_add_tcPr(); e = OxmlElement('w:tcBorders')
    for s in ('top','bottom'):
        if s in k: x = OxmlElement('w:'+s); [x.set(qn('w:'+a), v) for a, v in (('val','single'), ('sz', k[s]), ('color','444444'), ('space','0'))]; e.append(x)
    b.append(e)
def style(path, number_lines=True, size=8):
    d = Document(path); s = d.sections[0]; s.page_width, s.page_height = Inches(8.27), Inches(11.69); s.left_margin = s.right_margin = Inches(.88); s.top_margin = s.bottom_margin = Inches(1)
    for n in d.styles:
        if n.type == 1 and hasattr(n, 'font'):
            n.font.name = 'Times New Roman'; rp = n.element.get_or_add_rPr(); rf = rp.find(qn('w:rFonts')); 
            for a in list(rf.attrib): del rf.attrib[a]
            for a in ('ascii','hAnsi','eastAsia','cs'): rf.set(qn('w:'+a), 'Times New Roman')
            n.font.color.rgb = RGBColor(0, 0, 0)
    sid = {x.style_id: x for x in d.styles}
    for n, z, b, a in (('Heading 1', 14, 16, 6), ('Heading 2', 12, 12, 4), ('Normal', 12, 0, 8)):
        q = sid[n.replace(' ', '')]; q.font.size = Pt(z); q.font.italic = False; q.paragraph_format.space_before, q.paragraph_format.space_after = Pt(b), Pt(a)
        if n != 'Normal': q.font.bold = True; q.paragraph_format.keep_with_next = True
    refs = False
    for i, p in enumerate(d.paragraphs):
        t = p.text; pic = bool(p._p.findall('.//'+qn('w:drawing'))); cap = t.startswith(('Fig.','Supplementary Fig','Table','Supplementary Table'))and not p.style.style_id.startswith('Head')
        if p.style.style_id == 'Heading1' and i: refs = t == 'References'
        if i == 0: p.style = sid['Title']; p.alignment = WD_ALIGN_PARAGRAPH.LEFT; [setattr(r.font, 'size', Pt(18)) or setattr(r.font, 'bold', True) for r in p.runs]; continue
        if p.style.style_id.startswith('Head'): continue
        pf = p.paragraph_format
        if pic: pf.keep_with_next = True; pf.space_before = Pt(8); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif cap: pf.line_spacing = 1.0; pf.space_after = Pt(12); pf.keep_with_next = t.startswith(('Table','Supplementary Table')); [setattr(r.font, 'size', Pt(9.5)) or setattr(r.font, 'italic', False) for r in p.runs]
        elif refs: pf.line_spacing = 1.0; pf.space_after = Pt(4); pf.left_indent, pf.first_line_indent = Inches(.32), Inches(-.32); [setattr(r.font, 'size', Pt(10)) for r in p.runs]
        elif i > 3: pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE; pf.space_after = Pt(8)
    for t in d.tables:
        t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = True; n = len(t.rows)
        tr = t.rows[0]._tr.get_or_add_trPr(); h = OxmlElement('w:tblHeader'); h.set(qn('w:val'), 'true'); tr.append(h)
        for i, r in enumerate(t.rows):
            cs = OxmlElement('w:cantSplit'); r._tr.get_or_add_trPr().append(cs)
            for c in r.cells:
                if i == 0: border(c, top='8', bottom='6')
                elif i == n-1: border(c, bottom='8')
                for p in c.paragraphs:
                    p.paragraph_format.line_spacing = 1.0; p.paragraph_format.space_after = Pt(2); p.paragraph_format.space_before = Pt(2); p.paragraph_format.keep_with_next = i < n-1 and n < 14
                    for x in p.runs: x.font.size = Pt(size); x.font.bold = i == 0
    if number_lines: l = OxmlElement('w:lnNumType'); l.set(qn('w:countBy'), '1'); l.set(qn('w:restart'), 'continuous'); pg = s._sectPr.find(qn('w:pgMar')); pg.addnext(l)
    f = s.footer.paragraphs[0]; sup = OxmlElement('w:suppressLineNumbers'); f._p.get_or_add_pPr().append(sup); f.alignment = WD_ALIGN_PARAGRAPH.CENTER; r = f.add_run()
    for k, x in (('begin', None), (None, 'PAGE'), ('end', None)):
        e = OxmlElement('w:fldChar' if k else 'w:instrText'); (e.set(qn('w:fldCharType'), k) if k else setattr(e, 'text', x)); r._r.append(e)
    d.core_properties.author = ''; d.save(path)
def pandoc(md, out):
    (H/'_build.md').write_text(md); subprocess.run(['pandoc', '_build.md', '-f', 'markdown+tex_math_dollars+superscript-auto_identifiers', '-t', 'docx', '-o', out], cwd=H, check=True); (H/'_build.md').unlink()
def supp():
    s = ['# Supplementary Information {.title}', 'Co-occurring PFAS flag drinking water exceedances that a first sample misses']
    F = [('S1', 'Ablation of predictor groups.', 'Change in average precision when predictor groups are removed from CRE-informed boosting, with 95% confidence intervals from 2,000 system-level bootstrap samples. Values below zero mean that performance fell.'), ('S2', 'Robustness.', 'Average precision under reduced training data (a, d), added measurement error (b, e) and a raised reporting limit at prediction time (c, f). Error bars are standard deviations over three repeats.'), ('S3', 'Calibration.', 'Observed frequency of later exceedance against predicted probability in out-of-fold predictions.')]
    for k, t, c in F: s.append(f'![**Supplementary Fig. {k[1:]} {t}** {c}](../figures/Figure_{k}.png){{width=6.4in}}')
    A = [('S1', 'Method comparison with confidence intervals. AP, average precision. The secondary outcome was compared for five methods.'), ('S2', 'Mean and standard deviation over five seeds. AP, average precision; AUROC, area under the receiver operating characteristic curve. The calibration slope is not defined for fixed rules.'), ('S3', 'Conformal risk control. Miss rate averaged over systems and over entry points, and share followed up. Fixed rules have no target.'), ('S4', 'Chronological test. Means over five seeds; columns give miss rate and follow-up share at each target.'), ('S5', 'Left-out EPA regions.'), ('S6', 'Agreement between index and later samples by subgroup. Counts of entry points.'), ('S7', 'Any-PFAS rule against random follow-up of equal size, by subgroup. Miss rates in %; difference in percentage points with 95% confidence interval.'), ('S8', 'First exceedances not confirmed later, by source water. Share of index results above 4 ng/L followed by a later value at or below it, with 95% confidence intervals. The first comparison uses the mean of all later samples, the second a single later sample (averaged over those available), and the third also weights both sources to the same distribution of index concentrations in five bands.'), ('S9', 'External validation: later exceedances missed (%). Target detected, follow-up only where the target compound was detected; plus random, the same points and randomly chosen others up to the size of the any-PFAS rule; model, gradient boosting at that size. Results censored at national reporting limits.'), ('S10', 'External validation: tests. C1, any-PFAS rule minus random follow-up; C2, average precision (AP) of gradient boosting minus that of logistic regression on the index result; C3, model minus any-PFAS rule at equal workload. C1 and C3 in percentage points of later exceedances missed, with 95% confidence intervals. P values are adjusted by Holm’s method over two compounds and are given for California only; the five-state comparisons were not adjusted.'), ('S11', 'External validation: prediction. AP, average precision; AUROC, area under the receiver operating characteristic curve. Models were trained on national data without California and without the state tested.'), ('S12', 'Agreement between first and later samples in state data. Native limits are those reported by the laboratories; national limits are those of UCMR 5.'), ('S13', 'Decisions from the most recent samples against the mean of later samples. For California and the five states a sample is a sampled quarter and the comparison is the mean of the next four; for national entry points it is the mean of the last two of four samples.')]
    nm = {'S2': ['Target','Outcome','Method','AP','s.d.','AUROC','s.d. ','Brier','s.d.  ','Slope','s.d.   '], 'S3': ['Target','Method','Target miss rate','Miss (systems)','Miss (entry points)','Followed up'], 'S4': ['Target','Method','AP','AUROC','Brier','Miss 5%','Follow 5%','Miss 10%','Follow 10%','Miss 20%','Follow 20%'], 'S5': ['Target','Region','Method','n','Exceed','AP','AUROC','Brier','Slope'], 'S6': ['Target','Group','Level','n','Index over','Later over','Not confirmed','Missed','Any later ≥ 12']}
    for k, c in A: s += [f'**Supplementary Table {k[1:]}.** {c}', md_table(TAB/f'Table_{k}.csv', names=nm.get(k))]
    s.append('Methods in Supplementary Tables 2–5: Index, index result above 4 ng/L; Target, target detected; Any, any PFAS detected; LR-1 and LR, logistic regression on the index result and on all predictors; RF, random forest; GB, gradient boosting; CRE, censored random effects; CRE-GB, CRE-informed boosting. Outcome D is a later mean above 4.0 ng/L; T is any later sample at or above 12 ng/L. Supplementary Table 6: ND, not detected; GW, groundwater; SW, surface water; GU, groundwater under the influence of surface water; MX, mixed; S, systems serving 10,000 people or fewer; L, larger systems; n_later, number of later samples.')
    pandoc('\n\n'.join(s), 'Supplementary_Information.docx'); style(H/'Supplementary_Information.docx', False, 7)
def cover():
    pandoc((H/'cover_letter.md').read_text(), 'cover_letter.docx'); style(H/'cover_letter.docx', False); d = Document(H/'cover_letter.docx')
    for p in d.paragraphs:
        p.style = {x.style_id: x for x in d.styles}['BodyText'] if any(x.style_id == 'BodyText' for x in d.styles) else p.style; p.paragraph_format.line_spacing = 1.1; p.paragraph_format.space_after = Pt(8)
        for r in p.runs: r.font.size = Pt(11); r.font.bold = False
    d.save(H/'cover_letter.docx')
def main():
    V = values(); m = (H/'manuscript.md').read_text(); t = '**Table 1. Missed exceedances under fixed rules and under gradient boosting at the same workload.** Values in brackets are 95% confidence intervals. A negative difference means that boosting missed fewer exceedances.\n\n'+md_table(TAB/'Table_1.csv'); m = m.replace('{{TABLE1}}', t)
    m = re.sub(r'\{\{(\w+)\}\}', lambda k: str(V[k.group(1)]) if k.group(1) in V else k.group(0), m); m, O, un = cite(m); m = m.replace('{{REFN}}', f"{O.index('cadata')+1} and {O.index('stdata')+1}"); assert '{{' not in m, re.findall(r'\{\{.*?\}\}', m)
    ab = re.search(r'# Abstract\n\n(.*?)\n\n#', m, re.S).group(1); n = len(ab.split()); print('abstract words', n, '| references', len(O), '| unused', un); assert n <= 150
    ti = re.search(r'# (.*?) \{', m).group(1); assert len(ti.split()) <= 15; pandoc(m, 'Final_Manuscript.docx'); style(H/'Final_Manuscript.docx'); (H/'Final_Manuscript_text.md').write_text(m); (H/'values.json').write_text(json.dumps({k: v for k, v in V.items() if k[0] != '_'}, indent=1)); supp(); cover()
    import shutil
    for f in ('Final_Manuscript','Supplementary_Information','cover_letter'): subprocess.run(['soffice','--headless','--convert-to','pdf',f'{f}.docx'], cwd=H, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for e in ('docx','pdf'): shutil.move(H/f'Supplementary_Information.{e}', R/f'supplementary/Supplementary_Information.{e}')
if __name__ == '__main__': main()
