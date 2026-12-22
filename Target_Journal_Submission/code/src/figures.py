"""Figures and tables, built only from files in results/."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
R = Path(__file__).resolve().parents[2]; RES, FIG, TAB = R/'results', R/'figures', R/'tables'
C = {'PFOS': '#257de0', 'PFOA': '#f47230'}; MC = {'gbm': '#257de0', 'logit_full': '#f47230', 'logit_index': '#00b894'}; INK, MUT = '#191919', '#666666'
N = {'index_over_mcl': 'Index result > 4 ng/L', 'target_detect': 'Target detected', 'any_pfas': 'Any PFAS detected', 'any_pfas_or_sibling': 'Any PFAS, or detecting sibling', 'logit_index': 'Logistic, index result only', 'logit_full': 'Logistic, all predictors', 'rf': 'Random forest', 'gbm': 'Gradient boosting', 'cre': 'Censored random effects (CRE)', 'cre_gb': 'CRE-informed boosting'}
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 7.5, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#bbbbbb', 'axes.labelcolor': INK, 'text.color': INK, 'xtick.color': MUT, 'ytick.color': INK, 'axes.titlesize': 8, 'axes.titleweight': 'bold', 'axes.titlelocation': 'left', 'legend.frameon': False, 'savefig.dpi': 400, 'savefig.bbox': 'tight', 'pdf.fonttype': 42})
J = lambda f: json.loads((RES/f).read_text())
def save(f, n): f.savefig(FIG/f'{n}.png'); f.savefig(FIG/f'{n}.pdf'); plt.close(f)
def fig1():
    f, ax = plt.subplots(1, 2, figsize=(7.2, 2.9), gridspec_kw=dict(width_ratios=[1.45, 1])); a = ax[0]; a.axis('off'); a.set_xlim(0, 10); a.set_ylim(0, 6); a.set_title('a) Decision tested')
    s = J('e1_summary.json')['PFOS']
    def box(x, y, w, h, t, c='#eef4fc'): a.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02,rounding_size=0.15', fc=c, ec='#9bb8dc', lw=.8)); a.text(x+w/2, y+h/2, t, ha='center', va='center', fontsize=5.9)
    ar = lambda p, q: a.annotate('', q, p, arrowprops=dict(arrowstyle='-|>', color=MUT, lw=.9))
    box(.1, 3.9, 3., 1.6, f"UCMR 5 entry points\nwith repeat samples\n(n = {s['eps']:,})"); box(3.7, 3.9, 2.7, 1.6, 'Index sample\n(first in time)'); box(7., 3.9, 2.9, 1.6, 'Later sample(s)\n≥ 30 days after')
    box(3.7, 1.9, 2.7, 1.3, 'Predictors dated\non or before the\nindex sample'); box(3.7, .1, 2.7, 1.2, 'Clear or follow up', '#fdf1e9'); box(7., .1, 2.9, 1.2, 'Outcome: later mean\nexceeds 4.0 ng/L', '#fdf1e9')
    ar((3.15, 4.7), (3.65, 4.7)); ar((6.45, 4.7), (6.95, 4.7)); ar((5.05, 3.85), (5.05, 3.25)); ar((5.05, 1.85), (5.05, 1.35)); ar((8.45, 3.85), (8.45, 1.35)); a.annotate('', (6.95, .7), (6.45, .7), arrowprops=dict(arrowstyle='<|-|>', color=MUT, lw=.9)); a.text(.1, 1.0, 'Compared on\nheld-out systems,\nstates and dates', fontsize=6.6, color=MUT, va='center')
    b = ax[1]; d = pd.read_csv(RES/'e1_disagreement.csv', keep_default_na=False); d = d[d.group == 'band']; L = ['ND','4.0','>4-6','>6-8','>8-12','>12']; x = np.arange(6)
    for i, t in enumerate(C):
        q = d[d.target == t].set_index('level').loc[L]; v = 100*q.later_over.astype(float)/q.n.astype(float); b.bar(x+(i-.5)*.36, v, .33, color=C[t], label=t)
        for xi, vi in zip(x, v): b.text(xi+(i-.5)*.36, vi+1.5, f'{vi:.0f}', ha='center', fontsize=6, color=INK)
    b.set_xticks(x, ['Not\ndetected','4.0','>4–6','>6–8','>8–12','>12']); b.set_xlabel('Index sample concentration (ng/L)'); b.set_ylabel('Later mean > 4.0 ng/L (%)'); b.set_ylim(0, 105); b.legend(loc='upper left'); b.set_title('b) Outcome by index result'); f.tight_layout(); save(f, 'Figure_1')
def fig2():
    s = J('e2_statistics.json'); f, ax = plt.subplots(1, 2, figsize=(7.2, 2.7), sharey=True); o = ['any_pfas','index_over_mcl','target_detect','logit_index','cre','logit_full','cre_gb','gbm','rf']
    for a, t, l in zip(ax, C, 'ab'):
        q = s[t+'|D']
        for i, m in enumerate(o): a.plot(q[m]['ap_ci'], [i, i], color=C[t], lw=2, solid_capstyle='round'); a.plot(q[m]['ap'], i, 'o', ms=6, color=C[t], mec='white', mew=1); a.text(q[m]['ap_ci'][1]+.012, i, f"{q[m]['ap']:.3f}", va='center', fontsize=6.5)
        a.axvline(np.mean(pd.read_csv(RES/f'oof_{t}.csv.gz').y), color=MUT, lw=.8, ls=':'); a.set_yticks(range(9), [N[m] for m in o]); a.set_xlim(0, .95); a.set_xlabel('Average precision (95% CI)'); a.set_title(f'{l}) {t}'); a.grid(axis='x', color='#eeeeee'); a.set_axisbelow(True)
    f.tight_layout(); save(f, 'Figure_2')
def fig3():
    c = pd.read_csv(RES/'e11_curves.csv'); e = J('e11_matched_workload.json'); r = pd.read_csv(RES/'e4_risk_control.csv'); f, ax = plt.subplots(1, 3, figsize=(7.2, 2.75)); mk = dict(zip(['index_over_mcl','any_pfas','any_pfas_or_sibling'], 'sDo'))
    for a, t, l in zip(ax, C, 'ab'):
        for m, k in (('gbm', '-'), ('logit_full', '--')): q = c[(c.target == t)&(c.model == m)]; a.plot(100*q.followup, 100*q.miss, k, color=MC[m], lw=1.6, label=N[m])
        for m, k in mk.items(): v = e[t][m]; a.errorbar(100*v['followup'], 100*v['miss'], yerr=100*np.abs(np.array(v['miss_ci'])-v['miss'])[:, None], fmt=k, color=INK, ms=5, mec='white', mew=.7, lw=1, label=N[m])
        a.set_xlim(0, 60); a.set_ylim(0, 40); a.set_xlabel('Entry points followed up (%)'); a.set_ylabel('Later exceedances missed (%)'); a.set_title(f'{l}) {t}'); a.grid(color='#eeeeee')
    h, L = ax[0].get_legend_handles_labels(); f.legend(h, L, loc='lower center', ncol=3, fontsize=6.6, bbox_to_anchor=(.5, -.13)); a = ax[2]; g = r[r.model == 'gbm'].groupby(['target','alpha','seed'])[['miss_unit','followup']].mean().groupby(['target','alpha']).agg(['mean','std'])
    a.plot([0, 25], [0, 25], ':', color=MUT, lw=1); a.text(14.2, 12.6, 'target', color=MUT, fontsize=6.5, rotation=45)
    for i, t in enumerate(C):
        for al in (.05, .1, .2): q = g.loc[(t, al)]; a.errorbar(100*al+(i-.5)*.9, 100*q['miss_unit','mean'], yerr=100*q['miss_unit','std'], fmt='o', color=C[t], ms=5.5, mec='white', label=t if al == .05 else None); a.annotate(f"{100*q['followup','mean']:.0f}%", (100*al+(i-.5)*.9, 100*q['miss_unit','mean']), xytext=(-4 if i == 0 else 5, 6 if i == 0 else -9), textcoords='offset points', fontsize=6, ha='right' if i == 0 else 'left')
    a.set_xlim(0, 25); a.set_ylim(0, 25); a.set_xlabel('Target miss rate (%)'); a.set_ylabel('Achieved miss rate (%)'); a.legend(loc='upper left'); a.set_title('c) Risk control'); a.grid(color='#eeeeee'); f.tight_layout(); save(f, 'Figure_3')
def fig4():
    g = pd.read_csv(RES/'e5_region.csv'); s = pd.read_csv(RES/'e5_state_risk.csv'); t6 = pd.read_csv(RES/'e6_temporal.csv'); f, ax = plt.subplots(1, 3, figsize=(7.2, 2.7)); a = ax[0]; p = g[g.model == 'gbm'].pivot(index='region', columns='target', values='ap'); b = g[g.model == 'logit_index'].pivot(index='region', columns='target', values='ap'); y = np.arange(len(p))
    for i, t in enumerate(C): a.hlines(y+(i-.5)*.3, b[t], p[t], color=C[t], lw=1, alpha=.6); a.plot(b[t], y+(i-.5)*.3, 'o', mfc='white', mec=C[t], ms=4); a.plot(p[t], y+(i-.5)*.3, 'o', color=C[t], ms=4.5, label=t)
    a.set_yticks(y, [f'Region {r}' for r in p.index]); a.set_xlabel('Average precision'); a.set_title('a) Held-out EPA region'); a.set_xlim(.0, 1); a.plot([], [], 'o', mfc='white', mec=MUT, ms=4, label='index result only'); a.legend(fontsize=6, loc='upper left', bbox_to_anchor=(-.02, 1.0)); a.grid(axis='x', color='#eeeeee')
    q = s[(s.model == 'gbm')&(s.pos > 0)].assign(m=lambda d: d.missed/d.pos); L = []
    for un in ('system','state'):
        for t in C:
            for al in (.05, .1, .2): z = q[(q.unit == un)&(q.target == t)&(q.alpha == al)]; L.append((un, t, al, z.groupby('seed').m.mean().mean()))
    a = ax[1]; a.plot([0, 25], [0, 25], ':', color=MUT, lw=1)
    for un, mfc in (('system', None), ('state', 'white')):
        for i, t in enumerate(C): z = [(100*l[2], 100*l[3]) for l in L if l[:2] == (un, t)]; a.plot(*zip(*z), 'o-', color=C[t], mfc=mfc or C[t], ms=5, lw=.8, label=f'{t}, {un} units')
    a.set_xlim(0, 25); a.set_ylim(0, 52); a.set_xlabel('Target miss rate (%)'); a.set_ylabel('State-averaged miss rate (%)'); a.set_title('b) Held-out states'); a.legend(fontsize=6, loc='upper left'); a.grid(color='#eeeeee')
    a = ax[2]; a.plot([0, 25], [0, 25], ':', color=MUT, lw=1)
    for t in C: z = t6[(t6.target == t)&(t6.model == 'gbm')]; m = [100*z[f'miss_{v}'].mean() for v in (.05, .1, .2)]; e = [100*z[f'miss_{v}'].std() for v in (.05, .1, .2)]; a.errorbar([5, 10, 20], m, yerr=e, fmt='o-', color=C[t], ms=5, lw=.8, label=t)
    a.set_xlim(0, 25); a.set_ylim(0, 25); a.set_xlabel('Target miss rate (%)'); a.set_ylabel('Achieved miss rate (%)'); a.set_title('c) Later period'); a.legend(fontsize=6); a.grid(color='#eeeeee'); f.tight_layout(); save(f, 'Figure_4')
def fig5():
    d = pd.DataFrame(J('e8_trigger.json')); f, ax = plt.subplots(1, 2, figsize=(5.6, 2.6), sharey=True); S = {'any>=12': ('-', 'Any sample ≥ 12 ng/L'), 'mean>=12': ('--', 'Mean ≥ 12 ng/L')}
    for a, t, l in zip(ax, C, 'ab'):
        for r, (k, n) in S.items(): q = d[(d.target == t)&(d.rule == r)]; ci = np.array(q.ratio_ci.tolist()); a.fill_between(q.samples, ci[:, 0], ci[:, 1], color=C[t], alpha=.12, lw=0); a.plot(q.samples, q.ratio, 'o'+k, color=C[t], ms=5, lw=1.6, mfc=C[t] if k == '-' else 'white'); a.text(4, q.ratio.iloc[-1]+(.08 if r == 'any>=12' else -.26), n, ha='right', fontsize=6.6)
        a.axhline(1, color=MUT, lw=.8, ls=':'); a.set_xticks([1, 2, 3, 4]); a.set_xlabel('Samples per entry point'); a.set_title(f'{l}) {t}'); a.set_ylim(0, 2.4)
    ax[0].set_ylabel('Triggered, relative to one sample'); f.tight_layout(); save(f, 'Figure_5')
def figS():
    d = J('e3_ablation.json'); f, ax = plt.subplots(1, 2, figsize=(7.2, 3), sharey=True); o = [k for k in d['PFOS'] if k != 'full']
    for a, t, l in zip(ax, C, 'ab'):
        for i, v in enumerate(o[::-1]): q = d[t][v]; a.plot(np.negative(q['diff_ci']), [i, i], color=C[t], lw=2); a.plot(-q['diff'], i, 'o', color=C[t], ms=5, mec='white')
        a.axvline(0, color=MUT, lw=.8, ls=':'); a.set_yticks(range(len(o)), o[::-1]); a.set_xlabel('Change in average precision (95% CI)'); a.set_title(f'{l}) {t}'); a.grid(axis='x', color='#eeeeee')
    f.tight_layout(); save(f, 'Figure_S1'); r = pd.read_csv(RES/'e7_robustness.csv'); g = r.groupby(['target','kind','level','model']).ap.agg(['mean','std']).reset_index(); f, ax = plt.subplots(2, 3, figsize=(7.2, 4.2), sharey=True); T = {'train_fraction': 'Share of training systems', 'lab_error_cv': 'Added measurement error (log s.d.)', 'reporting_limit': 'Reporting limit at prediction (ng/L)'}
    for i, t in enumerate(C):
        for j, k in enumerate(T):
            for m in MC: q = g[(g.target == t)&(g.kind == k)&(g.model == m)]; ax[i, j].errorbar(q.level, q['mean'], yerr=q['std'], fmt='o-', color=MC[m], ms=4, lw=1.4, label=N[m])
            ax[i, j].set_xlabel(T[k]); ax[i, j].grid(color='#eeeeee'); ax[i, j].set_title(f'{"abcdef"[3*i+j]}) {t}')
        ax[i, 0].set_ylabel('Average precision')
    ax[0, 0].legend(fontsize=6); f.tight_layout(); save(f, 'Figure_S2'); f, ax = plt.subplots(1, 2, figsize=(5.6, 2.7), sharey=True)
    for a, t, l in zip(ax, C, 'ab'):
        q = pd.read_csv(RES/f'oof_{t}.csv.gz')
        for m in ('gbm','logit_full'): b = pd.cut(q[m], [0, .01, .03, .1, .2, .4, .6, .8, 1], include_lowest=True); z = q.groupby(b, observed=True).agg(p=(m, 'mean'), y=('y', 'mean')); a.plot(z.p, z.y, 'o-', color=MC[m], ms=4.5, lw=1.2, label=N[m])
        a.plot([0, 1], [0, 1], ':', color=MUT, lw=1); a.set_xlabel('Predicted probability'); a.set_title(f'{l}) {t}'); a.grid(color='#eeeeee')
    ax[0].set_ylabel('Observed frequency'); ax[0].legend(fontsize=6.5); f.tight_layout(); save(f, 'Figure_S3')
def tables():
    ci = lambda v, k=3: f'{v[0]:.{k}f} to {v[1]:.{k}f}'; e = J('e11_matched_workload.json'); O = []
    for t in C:
        for k, v in e[t].items(): O.append({'Target': t, 'Follow-up rule': N[k], 'Followed up (%)': f"{100*v['followup']:.1f}", 'Missed (%)': f"{100*v['miss']:.1f} ({ci([100*z for z in v['miss_ci']], 1)})", 'Boosting, same workload (%)': f"{100*v['gbm']['miss']:.1f}", 'Difference (points)': f"{100*v['gbm']['diff']:.1f} ({ci([100*z for z in v['gbm']['diff_ci']], 1)})"})
    pd.DataFrame(O).to_csv(TAB/'Table_1.csv', index=False); s = J('e2_statistics.json'); O = []
    for k, q in s.items():
        for m, v in q.items(): O.append({'Target': k[:4], 'Outcome': {'D': 'Later mean > 4.0', 'T': 'Any later >= 12'}[k[-1]], 'Method': N[m], 'AP (95% CI)': f"{v['ap']:.3f} ({ci(v['ap_ci'])})", 'CRE-GB minus method (95% CI)': '' if 'diff' not in v else f"{v['diff']:.4f} ({ci(v['diff_ci'], 4)})", 'Holm p': '' if 'diff' not in v else f"{v['p_holm']:.3f}"})
    pd.DataFrame(O).to_csv(TAB/'Table_S1.csv', index=False); r = pd.read_csv(RES/'raw_results.csv').groupby(['target','outcome','model'])[['ap','auroc','brier','cal_slope']].agg(['mean','std']).round(4); r.columns = ['_'.join(c) for c in r.columns]; r.reset_index().to_csv(TAB/'Table_S2.csv', index=False)
    pd.read_csv(RES/'e4_risk_control.csv').groupby(['target','model','alpha'], dropna=False)[['miss_unit','miss_ep','followup']].mean().round(4).reset_index().to_csv(TAB/'Table_S3.csv', index=False)
    pd.read_csv(RES/'e6_temporal.csv').groupby(['target','model'])[['ap','auroc','brier','miss_0.05','follow_0.05','miss_0.1','follow_0.1','miss_0.2','follow_0.2']].mean().round(4).reset_index().to_csv(TAB/'Table_S4.csv', index=False); pd.read_csv(RES/'e5_region.csv').round(4).to_csv(TAB/'Table_S5.csv', index=False); pd.read_csv(RES/'e1_disagreement.csv', keep_default_na=False).to_csv(TAB/'Table_S6.csv', index=False)
def table_s7():
    O = []
    for t, r in J('e12_rule_checks.json').items():
        for g, v in r['groups'].items(): O.append({'Target': t, 'Subgroup': g, 'Entry points': v['n'], 'Later exceedances': v['pos'], 'Followed up (%)': f"{100*v['followup']:.1f}", 'Missed, any-PFAS rule': f"{100*v['miss_any']:.1f}", 'Missed, random': f"{100*v['miss_random']:.1f}", 'Difference': f"{100*v['diff']:.1f} ({100*v['diff_ci'][0]:.1f} to {100*v['diff_ci'][1]:.1f})"})
    pd.DataFrame(O).to_csv(TAB/'Table_S7.csv', index=False)
def table_s8():
    O = []; N = {'mean_outcome': 'Mean of later samples', 'single_later': 'One later sample', 'single_later_standardised': 'One later sample, same index concentrations'}; f = lambda v, c: f'{100*v:.1f} ({100*c[0]:.1f} to {100*c[1]:.1f})'
    for t, r in J('e13_source_water.json').items():
        for k, n in N.items(): v = r[k]; O.append({'Target': t, 'Comparison': n, 'Groundwater (%)': f(v['gw'], v['gw_ci']), 'Surface water (%)': f(v['sw'], v['sw_ci']), 'Difference (points)': f(v['diff'], v['diff_ci'])})
    pd.DataFrame(O).to_csv(TAB/'Table_S8.csv', index=False)
def summaries():
    r = pd.read_csv(RES/'raw_results.csv'); m = {f'{t}|{o}|{k}': {c: dict(mean=float(g[c].mean()), sd=float(g[c].std())) for c in ('ap','auroc','brier') } for (t, o, k), g in r.groupby(['target','outcome','model'])}
    (RES/'metrics.json').write_text(json.dumps(m, indent=1)); (RES/'statistics.json').write_text(json.dumps({'method_comparison': J('e2_statistics.json'), 'ablation': J('e3_ablation.json'), 'matched_workload': J('e11_matched_workload.json'), 'random_follow_up': J('e12_rule_checks.json'), 'source_water': J('e13_source_water.json'), 'trigger': J('e8_trigger.json')}, indent=1))
def main():
    FIG.mkdir(exist_ok=True); TAB.mkdir(exist_ok=True)
    for g in (fig1, fig2, fig3, fig4, fig5, figS, tables, table_s7, table_s8, summaries): g()
if __name__ == '__main__': main()
