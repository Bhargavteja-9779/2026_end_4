"""Figures and tables, built only from files in results/."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch
FONT = next(n for n in ('Arial','Helvetica','Liberation Sans','DejaVu Sans') if n in {f.name for f in font_manager.fontManager.ttflist})      # the journal asks for Arial or Helvetica; Liberation Sans has the widths of Arial
R = Path(__file__).resolve().parents[2]; RES, FIG, TAB = R/'results', R/'figures', R/'tables'
NM = {'gbm': 'gradient boosting', 'rf': 'random forest'}; C = {'PFOS': '#257de0', 'PFOA': '#f47230'}; MC = {'gbm': '#191919', 'logit_full': '#8a8a8a', 'logit_index': '#8a8a8a'}; ML = {'gbm': '-', 'logit_full': '--', 'logit_index': ':'}; INK, MUT = '#191919', '#666666'
N = {'index_over_mcl': 'First result > 4 ng/L', 'target_detect': 'Compound detected', 'any_pfas': 'Any PFAS detected', 'any_pfas_or_sibling': 'Any PFAS detected here or at another site of the system', 'logit_index': 'Logistic, first result only', 'logit_full': 'Logistic, all predictors', 'rf': 'Random forest', 'gbm': 'Gradient boosting', 'cre': 'Censored random effects (CRE)', 'cre_gb': 'CRE-informed boosting'}
plt.rcParams.update({'font.family': FONT, 'font.size': 7, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#bbbbbb', 'axes.labelcolor': INK, 'text.color': INK, 'xtick.color': MUT, 'ytick.color': INK, 'axes.titlesize': 7.5, 'axes.titleweight': 'bold', 'axes.titlelocation': 'left', 'legend.frameon': False, 'savefig.dpi': 400, 'savefig.bbox': 'tight', 'pdf.fonttype': 42})
J = lambda f: json.loads((RES/f).read_text())
def save(f, n):
    """Save, after checking that every text is at least 6 pt at the width used in the document (6.5 in; supplement 6.4 in, map 4.6 in)."""
    from matplotlib.text import Text; f.canvas.draw(); w = f.get_tightbbox().width+.2; z = min(t.get_fontsize() for t in f.findobj(Text) if t.get_visible() and t.get_text().strip())*min(1.02, (4.6 if n == 'Figure_S1' else 6.4 if 'S' in n else 6.5)/w); assert z >= 5.95, (n, z, w)
    f.savefig(FIG/f'{n}.png'); f.savefig(FIG/f'{n}.pdf'); plt.close(f)
def fig1():
    f, ax = plt.subplots(1, 2, figsize=(6.5, 2.9), gridspec_kw=dict(width_ratios=[1.45, 1])); a = ax[0]; a.axis('off'); a.set_xlim(0, 10); a.set_ylim(0, 6); a.set_title('a) Decision tested')
    s = J('e1_summary.json')['PFOS']
    def box(x, y, w, h, t, c='#f4f4f4'): a.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02,rounding_size=0.15', fc=c, ec='#aaaaaa', lw=.8)); a.text(x+w/2, y+h/2, t, ha='center', va='center', fontsize=6.2)
    ar = lambda p, q: a.annotate('', q, p, arrowprops=dict(arrowstyle='-|>', color=MUT, lw=.9))
    box(.1, 3.9, 3., 1.6, f"National entry points\nwith repeat samples\n(n = {s['eps']:,})"); box(3.7, 3.9, 2.7, 1.6, 'First sample'); box(7., 3.9, 2.9, 1.6, 'Later sample(s)\n≥ 30 days after')
    box(3.7, 1.9, 2.7, 1.3, 'Information dated\non or before the\nfirst sample'); box(3.7, .1, 2.7, 1.2, 'Clear or follow up', '#dedede'); box(7., .1, 2.9, 1.2, 'Outcome: later mean\nexceeds 4.0 ng/L', '#dedede')
    ar((3.15, 4.7), (3.65, 4.7)); ar((6.45, 4.7), (6.95, 4.7)); ar((5.05, 3.85), (5.05, 3.25)); ar((5.05, 1.85), (5.05, 1.35)); ar((8.45, 3.85), (8.45, 1.35)); a.annotate('', (6.95, .7), (6.45, .7), arrowprops=dict(arrowstyle='<|-|>', color=MUT, lw=.9)); a.text(.1, 1.0, 'Compared on\nheld-out systems,\nstates and dates', fontsize=6.4, color=MUT, va='center')
    b = ax[1]; B = J('x_describe.json')['bands']; x = np.arange(6)
    for i, t in enumerate(C): v = np.array([100*q['share'] for q in B[t]]); c = 100*np.array([q['ci'] for q in B[t]]).T; b.errorbar(x+(i-.5)*.3, v, yerr=np.abs(c-v), fmt='os'[i], color=C[t], ms=5, mec='white', mew=.7, lw=1.2, label=t)
    b.grid(axis='y', color='#eeeeee')
    b.set_xticks(x, ['Not\ndetected','4.0','>4–6','>6–8','>8–12','>12']); b.set_xlabel('First result (ng/L)'); b.set_ylabel('Later mean > 4.0 ng/L (%)'); b.set_ylim(-4, 105); b.legend(loc='upper left'); b.set_title('b) Outcome by first result'); f.tight_layout(); save(f, 'Figure_1')
def figS2():
    s = J('e2_statistics.json'); X = J('x_extra.json'); f = plt.figure(figsize=(6.4, 4.8)); g = f.add_gridspec(2, 2, height_ratios=[2.3, 1]); ax = [f.add_subplot(g[0, 0])]; ax.append(f.add_subplot(g[0, 1], sharey=ax[0])); o = ['any_pfas','index_over_mcl','target_detect','logit_index','cre','logit_full','cre_gb','gbm','rf']
    for a, t, l in zip(ax, C, 'ab'):
        q = s[t+'|D']
        for i, m in enumerate(o): a.plot(q[m]['ap_ci'], [i, i], color=C[t], lw=2, solid_capstyle='round'); a.plot(q[m]['ap'], i, 'o', ms=6, color=C[t], mec='white', mew=1); a.text(q[m]['ap_ci'][1]+.012, i, f"{q[m]['ap']:.3f}", va='center', fontsize=6.7)
        a.axvline(np.mean(pd.read_csv(RES/f'oof_{t}.csv.gz').y), color=MUT, lw=.8, ls=':'); a.set_yticks(range(9), [N[m] for m in o]); a.set_xlim(0, .95); a.set_xlabel('Average precision (95% CI)'); a.set_title(f'{l}) {t}'); a.grid(axis='x', color='#eeeeee'); a.set_axisbelow(True)
    plt.setp(ax[1].get_yticklabels(), visible=False); a = f.add_subplot(g[1, :]); K = {'index result': ('#5a5a5a', 'First result'), 'other PFAS': ('#9a9a9a', 'Other PFAS'), 'other entry points': ('#c8c8c8', 'Other sites of the system'), 'context': ('#ececec', 'Context')}; L = [(t, w) for t in C for w in ('target not detected','target detected')][::-1]
    for i, (t, w) in enumerate(L):
        x0 = 0
        for k, (c, lb) in K.items(): v = 100*X[t]['shap'][w][k]; a.barh(i, v, left=x0, color=c, height=.62, edgecolor='white', lw=1.5, label=lb if i == 0 else None); a.text(x0+v/2, i, f'{v:.0f}', ha='center', va='center', fontsize=6.7, color='white' if k == 'index result' else INK) if v > 4.5 else None; x0 += v
    a.set_yticks(range(4), [f"{t} {w.replace('target ', '')}" for t, w in L]); a.set_xlim(0, 100); a.set_xlabel('Share of absolute contribution to the prediction (%)'); a.set_title('c) Contributions', x=-.2); a.legend(ncol=4, loc='lower right', bbox_to_anchor=(1.01, .98), fontsize=6.7, columnspacing=1.2, handlelength=1.4); f.tight_layout(); save(f, 'Figure_S2')
def band_panel(a, l):
    """Share of California wells above the limit later, by first result at the limits used in the state."""
    x = J('x_estimates.json'); B = ['ND','<=2','2-3','3-4','>4-5','5-6','6-8','8-12','>12']
    for i, t in enumerate(C):
        z = {b['band']: b for b in x[t]['curve']}; xx = np.arange(9)+(i-.5)*.2; a.plot(xx, [100*z[b]['rate'] for b in B], 'o', color=C[t], ms=4.5, mec='white', mew=.7, label=t)
        for xi, b in zip(xx, B): a.plot([xi, xi], 100*np.array(z[b]['ci']), color=C[t], lw=1.2, zorder=1)
    a.axvline(3.5, color=MUT, lw=.8, ls=':'); a.text(3.4, 97, 'limit', ha='right', fontsize=6.2, color=MUT); a.set_xticks(range(9), ['ND','≤2','2–3','3–4','>4–5','5–6','6–8','8–12','>12'], fontsize=6.3, rotation=90); a.set_ylim(0, 103); a.set_xlabel('First result (ng/L)'); a.set_ylabel('Later mean above limit (%)'); a.set_title(f'{l}) Low results, California'); a.grid(axis='y', color='#eeeeee'); a.legend(loc='lower right', fontsize=6.4, handletextpad=.2)
def fig2():
    c = pd.read_csv(RES/'e11_curves.csv'); o = J('x_baseline.json')['national']; f, ax = plt.subplots(1, 3, figsize=(6.5, 2.75)); R = {'over': ('s', 'PFOA or PFOS > 4 ng/L'), 'any': ('D', 'Any PFAS detected')}
    for a, t, l in zip(ax, C, 'ab'):
        for m, k in (('gbm', '-'), ('logit_full', '--')): q = c[(c.target == t)&(c.model == m)]; a.plot(100*q.followup, 100*q.miss, k, color=MC[m], lw=1.4, label=N[m])
        P = lambda k: (100*o['followup'][k], 100*o[t]['miss'][k]['est'], 100*np.abs(np.array(o[t]['miss'][k]['ci'])-o[t]['miss'][k]['est'])[:, None])
        for k, (mk, n) in R.items(): x, y, er = P(k); a.errorbar(x, y, yerr=er, fmt=mk, color=INK, ms=4.5, mfc='white', mew=1, lw=1, label=n)
        a.plot(P('any')[0], 100*o[t]['miss']['random']['est'], 'x', color=INK, ms=5.5, mew=1.4, label='PFOA or PFOS detected, plus random sites')
        a.set_xlim(0, 60); a.set_ylim(0, 40); a.set_xlabel('Sites followed up (%)'); a.set_ylabel('Later exceedances missed (%)'); a.set_title(f'{l}) {t}, national'); a.grid(color='#eeeeee')
    h, L = ax[0].get_legend_handles_labels(); f.legend(h, L, loc='lower center', ncol=3, fontsize=6.4, bbox_to_anchor=(.5, -.13)); band_panel(ax[2], 'c'); f.tight_layout(); save(f, 'Figure_2')
def risk_panel(a):
    r = pd.read_csv(RES/'e4_risk_control.csv'); g = r[r.model == 'gbm'].groupby(['target','alpha','seed'])[['miss_unit','followup']].mean().groupby(['target','alpha']).agg(['mean','std'])
    a.plot([0, 25], [0, 25], ':', color=MUT, lw=1); a.text(14.2, 12.6, 'target', color=MUT, fontsize=6.4, rotation=45)
    for i, t in enumerate(C):
        for al in (.05, .1, .2): q = g.loc[(t, al)]; a.errorbar(100*al+(i-.5)*.9, 100*q['miss_unit','mean'], yerr=100*q['miss_unit','std'], fmt='o', color=C[t], ms=5.5, mec='white', label=t if al == .05 else None); a.annotate(f"{100*q['followup','mean']:.0f}%", (100*al+(i-.5)*.9, 100*q['miss_unit','mean']), xytext=(-4 if i == 0 else 5, 6 if i == 0 else -9), textcoords='offset points', fontsize=6.2, ha='right' if i == 0 else 'left')
    a.set_xlim(0, 25); a.set_ylim(0, 25); a.set_xlabel('Target miss rate (%)'); a.set_ylabel('Achieved miss rate (%)'); a.legend(loc='upper left'); a.set_title('a) New systems'); a.grid(color='#eeeeee')
def transport_panel(a):
    g = pd.read_csv(RES/'x_risk_transport.csv').groupby(['target','kind','alpha'])[['miss_unit','followup']].mean(); a.plot([0, 25], [0, 25], ':', color=MUT, lw=1)
    for i, p in enumerate(C):
        for kd, fc, lb in (('national', C[p], 'national threshold'), ('recalibrated', 'white', 'recalibrated')): q = g.loc[(p, kd)]; a.plot(100*q.index+(i-.5)*.8, 100*q.miss_unit, 'o-', color=C[p], mfc=fc, ms=5, lw=.8, label=f'{p}, {lb}')
    a.set_xlim(0, 25); a.set_ylim(0, 25); a.set_xlabel('Target miss rate (%)'); a.set_ylabel('Achieved miss rate (%)'); a.set_title('e) California wells'); a.legend(fontsize=6.2, loc='upper left', handletextpad=.3); a.grid(color='#eeeeee')
def figS4():
    g = pd.read_csv(RES/'e5_region.csv'); s = pd.read_csv(RES/'e5_state_risk.csv'); t6 = pd.read_csv(RES/'e6_temporal.csv'); f, ax = plt.subplots(3, 2, figsize=(6.4, 7.4)); ax = ax.ravel(); ax[5].axis('off'); transport_panel(ax[4]); risk_panel(ax[0]); a = ax[1]; p = g[g.model == 'gbm'].pivot(index='region', columns='target', values='ap'); b = g[g.model == 'logit_index'].pivot(index='region', columns='target', values='ap'); y = np.arange(len(p))
    for i, t in enumerate(C): a.hlines(y+(i-.5)*.3, b[t], p[t], color=C[t], lw=1, alpha=.6); a.plot(b[t], y+(i-.5)*.3, 'o', mfc='white', mec=C[t], ms=4); a.plot(p[t], y+(i-.5)*.3, 'o', color=C[t], ms=4.5, label=t)
    a.set_yticks(y, [f'Region {r}' for r in p.index]); a.set_xlabel('Average precision'); a.set_title('b) Left-out EPA region'); a.set_xlim(.0, 1); a.plot([], [], 'o', mfc='white', mec=MUT, ms=4, label='first result only'); a.legend(fontsize=6.2, loc='upper left', bbox_to_anchor=(-.02, 1.0)); a.grid(axis='x', color='#eeeeee')
    q = s[(s.model == 'gbm')&(s.pos > 0)].assign(m=lambda d: d.missed/d.pos); L = []
    for un in ('system','state'):
        for t in C:
            for al in (.05, .1, .2): z = q[(q.unit == un)&(q.target == t)&(q.alpha == al)]; L.append((un, t, al, z.groupby('seed').m.mean().mean()))
    a = ax[2]; a.plot([0, 25], [0, 25], ':', color=MUT, lw=1)
    for un, mfc in (('system', None), ('state', 'white')):
        for i, t in enumerate(C): z = [(100*l[2], 100*l[3]) for l in L if l[:2] == (un, t)]; a.plot(*zip(*z), 'o-', color=C[t], mfc=mfc or C[t], ms=5, lw=.8, label=f'{t}, {un} units')
    a.set_xlim(0, 25); a.set_ylim(0, 52); a.set_xlabel('Target miss rate (%)'); a.set_ylabel('State-averaged miss rate (%)'); a.set_title('c) Left-out states'); a.legend(fontsize=6.2, loc='upper left'); a.grid(color='#eeeeee')
    a = ax[3]; a.plot([0, 25], [0, 25], ':', color=MUT, lw=1)
    for t in C: z = t6[(t6.target == t)&(t6.model == 'gbm')]; m = [100*z[f'miss_{v}'].mean() for v in (.05, .1, .2)]; e = [100*z[f'miss_{v}'].std() for v in (.05, .1, .2)]; a.errorbar([5, 10, 20], m, yerr=e, fmt='o-', color=C[t], ms=5, lw=.8, label=t)
    a.set_xlim(0, 25); a.set_ylim(0, 25); a.set_xlabel('Target miss rate (%)'); a.set_ylabel('Achieved miss rate (%)'); a.set_title('d) Later period'); a.legend(fontsize=6.2); a.grid(color='#eeeeee'); f.tight_layout(); save(f, 'Figure_S4')
def figS6():
    d = pd.DataFrame(J('e8_trigger.json')); f, ax = plt.subplots(1, 2, figsize=(6.4, 2.8), sharey=True); S = {'any>=12': ('-', 'Any sample ≥ 12 ng/L'), 'mean>=12': ('--', 'Mean ≥ 12 ng/L')}
    for a, t, l in zip(ax, C, 'ab'):
        for r, (k, n) in S.items(): q = d[(d.target == t)&(d.rule == r)]; ci = np.array(q.ratio_ci.tolist()); a.fill_between(q.samples, ci[:, 0], ci[:, 1], color=C[t], alpha=.12, lw=0); a.plot(q.samples, q.ratio, 'o'+k, color=C[t], ms=5, lw=1.6, mfc=C[t] if k == '-' else 'white'); a.text(4, q.ratio.iloc[-1]+(.08 if r == 'any>=12' else -.26), n, ha='right', fontsize=6.6)
        w = J('x_extra.json')[t]['trigger_wells']['any']; k = [1, 2, 4]; a.plot(k, [w[str(j)]['ratio'] for j in k], 's-', color=MUT, ms=4, lw=1.2); a.errorbar(k, [w[str(j)]['ratio'] for j in k], yerr=np.abs(np.array([w[str(j)]['ci'] for j in k]).T-[w[str(j)]['ratio'] for j in k]), fmt='none', ecolor=MUT, lw=1); a.text(4 if t == 'PFOS' else 3.92, w['4']['ratio']+(.13 if t == 'PFOS' else .08), 'California wells, any sample', ha='right', fontsize=6.6, color=MUT); a.axhline(1, color=MUT, lw=.8, ls=':'); a.set_xticks([1, 2, 3, 4]); a.set_xlabel('Samples per site'); a.set_title(f'{l}) {t}'); a.set_ylim(0, 2.4)
    ax[0].set_ylabel('Triggered, relative to one sample'); f.tight_layout(); save(f, 'Figure_S6')
GRID = """AK . . . . . . . . . . ME
. . . . . . . . . . VT NH
. WA ID MT ND MN IL WI MI NY RI MA
. OR NV WY SD IA IN OH PA NJ CT .
. CA UT CO NE MO KY WV VA MD DE .
. . AZ NM KS AR TN NC SC DC . .
. . . . OK LA MS AL GA . . .
HI . . . TX . . . . FL . PR"""
def figS1():
    d = pd.read_csv(RES/'x_states_map.csv', dtype={'State': str}, keep_default_na=False).set_index('State'); f, ax = plt.subplots(2, 1, figsize=(6., 7.6)); from matplotlib.colors import LinearSegmentedColormap as M; cm = M.from_list('b', ['#f1eef6', '#9e6ebd', '#4a1a6b'])
    for a, l, t, v, tx in ((ax[0], 'a', 'Sites with a later exceedance (%)', lambda r: 100*r.later/r.n, lambda r: f'{100*r.later/r.n:.0f}'), (ax[1], 'b', 'Later exceedances missed / total', lambda r: r.missed, lambda r: f'{r.missed:.0f}/{r.later:.0f}')):
        mx = {'a': 25, 'b': 30}[l]
        for y, row in enumerate(GRID.split('\n')):
            for x, st in enumerate(row.split()):
                if st == '.': continue
                r = d.loc[st] if st in d.index else None; z = v(r) if r is not None else np.nan; q = float(min(z/mx, 1.)); a.add_patch(FancyBboxPatch((x+.06, -y+.06), .88, .88, boxstyle='round,pad=0,rounding_size=.1', fc=cm(q) if r is not None else '#f2f2f2', ec='none')); c = 'white' if q > .5 else INK; a.text(x+.5, -y+.68, st, ha='center', va='center', fontsize=6.8, color=c, weight='bold'); a.text(x+.5, -y+.32, tx(r) if r is not None else '–', ha='center', va='center', fontsize=6.1, color=c)
        a.set_xlim(0, 12); a.set_ylim(-7.05, 1.05); a.set_aspect('equal'); a.axis('off'); a.set_title(f'{l}) {t}')
        cb = f.colorbar(plt.cm.ScalarMappable(plt.Normalize(0, mx), cm), ax=a, orientation='horizontal', fraction=.035, pad=.02, shrink=.5, extend='max'); cb.outline.set_visible(False); cb.ax.tick_params(labelsize=6.6, length=2); cb.set_label({'a': 'Share of sites (%)', 'b': 'Number missed by the first sample'}[l], fontsize=6.5)
    f.tight_layout(); save(f, 'Figure_S1')
def fig3():
    F = J('x_france.json'); c, s, e, r = J('x_confirmatory.json'), J('x_states.json'), J('e12_rule_checks.json'), J('e11_matched_workload.json'); H = J('e14_matched_models.json'); f, ax = plt.subplots(1, 2, figsize=(6.5, 3.7)); L = ['National (UCMR 5)','California wells','California, other sites','France','Five states, pooled','  Massachusetts','  New Jersey','  Vermont','  Michigan','  Illinois']
    def get(t, w):
        G, Q = e[t]['groups']['all'], r[t]['any_pfas']['gbm']; n = [(G['diff'], G['diff_ci'])] if w == 'C1' else [(Q['diff'], Q['diff_ci'])]+[(H[t][z]['minus_rule']['est'], H[t][z]['minus_rule']['ci']) for z in ('as in California','as in France')]; return n+[(o[w]['est'], o[w]['ci']) for o in (c[t]['wells'], c[t]['points'], F[t]['censored'], *[s[t][z] for z in ('all','MA','NJ','VT','MI','IL')])]
    y = np.r_[10., np.arange(9)[::-1]]; yb = np.r_[10.75, 10., 9.25, np.arange(9)[::-1]]
    for a, w, t in ((ax[0], 'C1', 'a) Any-PFAS rule minus random follow-up'), (ax[1], 'C3', 'b) Model minus any-PFAS rule')):
        for i, p in enumerate(C):
            for yy, (m, ci) in zip(y if w == 'C1' else yb, get(p, w)): z = yy-(i-.5)*.34; a.plot(100*np.clip(ci, -.3, .2), [z, z], color=C[p], lw=1.6); a.plot(100*m, z, 'o', color=C[p], ms=4.5, mec='white', mew=.7, label=p if yy == 10 else None)
        a.axvline(0, color=MUT, lw=.8, ls=':'); a.set_xlim(-31, 21); a.set_yticks(y, L if w == 'C1' else ['']*10); a.set_title(t); a.set_xlabel('Difference in later exceedances\nmissed (percentage points)'); a.grid(axis='x', color='#eeeeee'); a.set_axisbelow(True); a.axhspan(8.6, 11.4, color='#f3f3f3', zorder=0); a.set_ylim(-.6, 11.5)
    for z, n in zip(yb, ('all predictors','as in California','as in France')): ax[1].text(20, z, n, fontsize=6.2, color=MUT, va='center', ha='right')
    ax[1].legend(loc='lower right', bbox_to_anchor=(1.04, 0), fontsize=6.5, handletextpad=.2); f.tight_layout(); save(f, 'Figure_3')
def fig4():
    x, q, h, u = J('x_estimates.json'), J('x_extra.json'), J('x_mechanism.json'), J('x_batches.json'); f = plt.figure(figsize=(6.5, 5.1)); g = f.add_gridspec(2, 2, height_ratios=[1.05, 1]); ax = [f.add_subplot(g[0, :]), f.add_subplot(g[1, 0]), f.add_subplot(g[1, 1])]; a = ax[0]; lab = ['same day,\none analysis\ndate','same day,\ntwo analysis\ndates','≤1.5','1.5–4.5','4.5–9','9–15','15–30','30–50','>50']
    for i, t in enumerate(C):
        z = x[t]['X3']; K = ('same day, one analysis date','same day, two analysis dates'); w = [u[t]['primary']['sd'][k] for k in K]; v = [100*k['est'] for k in w]+[100*b['sd_log'] for b in z['by_lag']]; xx = np.arange(9)+(i-.5)*.16; a.plot(xx[2:], v[2:], '-', color=C[t], lw=1.2); a.plot(xx, v, 'o', color=C[t], ms=4.5, mec='white', mew=.7, label=f'{t}, mean'); y = [u[t]['typical']['primary'][k]['median_sd'] for k in K]+[dict(est=b['median_sd'], ci=b['median_ci']) for b in z['by_lag']]; m = [100*k['est'] for k in y]
        for xi, b in zip(np.r_[xx, xx], w+z['by_lag']+y): a.plot([xi, xi], 100*np.array(b['ci']), color=C[t], lw=1, zorder=1)
        a.plot(xx[2:], m[2:], '--', color=C[t], lw=1); a.plot(xx, m, 'o', color=C[t], mfc='white', ms=4, mew=1, label=f'{t}, median well')
    a.axvline(1.5, ymax=.8, color='#bbbbbb', lw=.8); a.set_xticks(range(9), lab, fontsize=6.5); a.set_xlabel('Time between samples (months, unless on the same day)'); a.set_ylabel('Standard deviation\nof one result (%)'); a.set_ylim(0, 50); a.set_title('a) Variation over time'); a.legend(loc='upper left', fontsize=6.4, ncol=2, columnspacing=.8, handletextpad=.2); a.grid(axis='y', color='#eeeeee')
    a = ax[1]; L = [('nitrate','Nitrate'),('conductivity','Conductivity'),('chloride','Chloride'),('sulfate','Sulfate'),('solids','Dissolved\nsolids')]; y = np.arange(5)[::-1]
    for i, t in enumerate(C):
        for yy, (k, _) in zip(y, L): v = h[t]['M1'][k]; w = yy-(i-.5)*.3; a.plot(v['ci'], [w, w], color=C[t], lw=1.6); a.plot(v['est'], w, 'o', color=C[t], ms=4.5, mec='white', mew=.7)
    a.set_yticks(y, [n for _, n in L]); a.axvline(0, color=MUT, lw=.8, ls=':'); a.set_xlim(-.05, .5); a.set_xlabel('Rank correlation (95% CI)'); a.set_title('b) Changes that go together'); a.grid(axis='x', color='#eeeeee'); a.set_axisbelow(True)
    a = ax[2]
    for i, t in enumerate(C):
        for z, ls, fc in ((x[t]['X4'], '-', C[t]), (q[t]['samples_five_states'], '--', 'white')):
            xx = np.arange(1, 5)+(i-.5)*.12; v = [100*z['by_k'][str(k)]['wrong'] for k in range(1, 5)]; a.plot(xx, v, 'o'+ls, color=C[t], mfc=fc, ms=4.5, lw=1.2)
            for xi, k in zip(xx, range(1, 5)): a.plot([xi, xi], 100*np.array(z['by_k'][str(k)]['wrong_ci']), color=C[t], lw=.8, zorder=1)
    a.set_xticks([1, 2, 3, 4]); a.set_ylim(0, 15); a.set_xlabel('Most recent sampled quarters averaged'); a.set_ylabel('Decisions that differed (%)'); a.set_title('c) Averaging recent quarters'); a.text(4.1, 13.2, 'five states', ha='right', fontsize=6.5, color=MUT); a.text(4.1, 6.4, 'California wells', ha='right', fontsize=6.5, color=MUT); a.grid(axis='y', color='#eeeeee'); f.tight_layout(); save(f, 'Figure_4')
def ext_tables():
    F, H = J('x_france.json'), J('x_mechanism.json'); c, s, p = J('x_confirmatory.json'), J('x_states.json'), lambda v, k=1: f'{100*v:.{k}f}'; ci = lambda o: f"{p(o['est'])} [{p(o['ci'][0])}, {p(o['ci'][1])}]"; a3 = lambda o: f"{o['est']:.3f} [{o['ci'][0]:.3f}, {o['ci'][1]:.3f}]"; R = []; Q = []; Z = []; V0 = J('x_coverage.json')['model, complete points']
    for t in C:
        for n, o in (('California wells', c[t]['wells']), ('California wells, weighted', c[t]['wells_ipw']), ('California, other sites', c[t]['points']), ('France', F[t]['censored']), ('France, weighted', F[t]['weighted']), ('California wells, all 13 PFAS measured', V0[t]['complete']), ('France, limits as reported', F[t]['native']), *[(z, s[t][k]) for k, z in (('all','Five states, pooled'),('MA','Massachusetts'),('NJ','New Jersey'),('VT','Vermont'),('MI','Michigan'),('IL','Illinois'))]):
            hp = lambda k: f"{o[k]['p_holm']:.3f}" if o.get(k, {}).get('p_holm') is not None else '–'
            R.append([t, n, f"{o['n']:,}", f"{o['systems']:,}", o['pos'], p(o['followup_any'], 0), p(o['miss_target']['est']), p(o['miss_random']), p(o['miss_any']['est']), p(o['miss_model']['est']) if 'C3' in o else '–']); Z.append([t, n, ci(o['C1']), hp('C1'), *([ci(o['C3']), hp('C3'), a3(o['C2']), hp('C2')] if 'C3' in o else ['–']*4)]); 'C3' in o and Q.append([t, n, a3(o['ap_index']), a3(o['ap_model']), f"{o['auroc_model']:.3f}", f"{o['brier_model']:.3f}", f"{o['cal_slope']:.2f}"])
    pd.DataFrame(R, columns=['Compound','Data','Sites','Systems','Later over','Followed up (%)','Missed: compound detected','Missed: plus random','Missed: any PFAS','Missed: model']).to_csv(TAB/'Table_S11.csv', index=False); pd.DataFrame(Z, columns=['Compound','Data','C1 (percentage points)','P, C1','C3 (percentage points)','P, C3','C2 (AP)','P, C2']).to_csv(TAB/'Table_S12.csv', index=False); pd.DataFrame(Q, columns=['Compound','Data','AP, first result only','AP, model','AUROC','Brier','Slope']).to_csv(TAB/'Table_S19.csv', index=False)
    x = J('x_estimates.json'); U = []; V = J('x_coverage.json'); mix = V['mix']; Q4 = J('x_within.json')['four quarters']; MIX = {'California wells, national limits': 'california', 'Five states, national limits': 'states', 'France, national limits': 'france', 'National': 'national'}
    more = lambda t: [('National', V['national']['all']['shares'][t]), ('National without California', V['national']['without California']['shares'][t]), ('National without the six states', V['national']['without all six states']['shares'][t]), ('California wells, all 13 PFAS measured, national limits', V['complete shares']['california'][t]), ('California wells, first sample not moved, national limits', V['limits']['california']['not moved']['shares'][t]), *[(f'Michigan, {k} water, national limits', V['types'][k]['shares'][t]) for k in ('raw','treated')]]
    for t in C:
        for n, o in [*[('California wells, '+k, v) for k, v in x[t]['X1'].items()], *[(f'{z}, {k[3:]}', s[t][q][k]) for q, z in (('MA','Massachusetts'),('NJ','New Jersey'),('VT','Vermont'),('MI','Michigan'),('IL','Illinois')) for k in ('X1 native','X1 national limits')], ('Five states, national limits', s[t]['all']['X1 national limits']), *[(f'France, {k}', v) for k, v in F[t]['X1'].items()], *more(t), *[(f'California wells, {k}', Q4[t][k]) for k in ('next four quarters, below 4 ng/L as zero','first sample and next three quarters, below 4 ng/L as zero')]]: iv = lambda k: p(o[k])+(f" [{p(o[k+'_ci'][0])}, {p(o[k+'_ci'][1])}]" if o[k+'_ci'] else ''); m = mix[t].get(MIX.get(n), {}); U.append([t, n, f"{o['n']:,}", o['index_over'], o['later_over'], iv('unconfirmed'), iv('missed'), f"{100*m['above12']:.0f}" if m else '–', *[ci(m[k]) if k in m else '–' for k in ('standardized','standardized_minus_national')]])
    pd.DataFrame(U, columns=['Compound','Data and reporting limits','Sites','First over','Later over','Not confirmed (%)','Missed (%)','First over: 12 ng/L or more (%)','Not confirmed at national concentrations (%)','Minus national (percentage points)']).to_csv(TAB/'Table_S2.csv', index=False); W = []; q = J('x_extra.json')
    for t in C:
        for n, o in (('California wells', x[t]['X4']), ('Five states', q[t]['samples_five_states']), ('National, four samples', q[t]['samples_national'])):
            for k, v in o['by_k'].items(): W.append([t, n, f"{o['n']:,}", k, *[p(v[z])+(f" [{p(v[z+'_ci'][0])}, {p(v[z+'_ci'][1])}]" if z+'_ci' in v else '') for z in ('unconfirmed','missed')], f"{p(v['wrong'])} [{p(v['wrong_ci'][0])}, {p(v['wrong_ci'][1])}]"])
    pd.DataFrame(W, columns=['Compound','Data','Sites','Quarters or samples averaged','Not confirmed (%)','Missed (%)','Decisions that differed (%)']).to_csv(TAB/'Table_S15.csv', index=False)
def mech_table():
    H = J('x_mechanism.json'); R = []; e = lambda v: f"{v['est']:.2f} [{v['ci'][0]:.2f}, {v['ci'][1]:.2f}]"
    for t in C:
        for k, n in (('nitrate','Nitrate'),('conductivity','Conductivity'),('chloride','Chloride'),('sulfate','Sulfate'),('solids','Dissolved solids')): m = H[t]['M1'][k]; R.append([t, n, f"{m['pairs']:,}", m['wells'], m['systems'], e(m), f"{m['p_holm']:.3f}" if 'p_holm' in m else '–', e(H[t]['within'][k]), e(H[t]['signed'][k])])
    pd.DataFrame(R, columns=['Compound','Compared with','Pairs','Wells','Systems','Size of change','P','Size, within wells','Signed change']).to_csv(TAB/'Table_S14.csv', index=False)
def batch_table():
    """Variation between results of one well by sampling and analysis date (protocol 8)."""
    O = J('x_batches.json'); K = {'same day, one analysis date': 'Same day, one date', 'same day, two analysis dates': 'Same day, two dates', '1 to 45 days apart': '1 to 45 days'}; N = {'primary': 'One laboratory', 'identical included': 'Identical same-day results included', 'same method': 'One method', 'analysis dates 7 days apart or more': 'Analysis dates at least 7 days apart', 'any laboratory': 'Any laboratory', 'wells with both': 'Wells with both kinds of pairs'}; e = lambda v: f"{100*v['est']:.1f} ({100*v['ci'][0]:.1f}–{100*v['ci'][1]:.1f})"; R = []
    for t in C:
        for k, n in N.items():
            for c, l in K.items(): o, q, z = O[t][k], O[t]['typical'][k][c], O[t][k]['n'][c]; R.append([t, n, l, f"{z['pairs']:,}", z['wells'], z['systems'], f"{100*q['two_methods']/z['pairs']:.0f}", e(o['sd'][c]), e(q['median_sd']), e(q['large_wells']), f"{100*q['top5_share']:.0f}"])
    pd.DataFrame(R, columns=['Compound','Pairs used','Time and analysis','Pairs','Wells','Systems','Two methods (%)','s.d. from mean variance (%)','s.d. of the median well (%)','Changes above 30% (% of pairs)','Variance in top 5% of wells (%)']).to_csv(TAB/'Table_S13.csv', index=False)
def practice_tables():
    O = J('x_practice.json'); R = []; e = lambda v, k=3: f"{v['est']:.{k}f} [{v['ci'][0]:.{k}f}, {v['ci'][1]:.{k}f}]"; sh = lambda k, n: f'{100*k/n:.0f} ({n:,})' if n >= 20 else f'– ({n})'
    for i, b in enumerate(O['cells']['first']):
        for j, o in enumerate(O['cells']['others']): c = 3*i+j; R.append([b.replace('Up to 6', '4 to 6'), o]+[v for t in C for v in (f"{100*O[t]['national']['rate'][c]:.{1 if i == 0 else 0}f} ({O[t]['national']['n'][c]:,})", *[sh(O[t][g]['later'][c], O[t][g]['n'][c]) for g in ('california','france')])])
    pd.DataFrame(R, columns=['First result (ng/L)','Other PFAS','PFOS, US','PFOS, California','PFOS, France','PFOA, US','PFOA, California','PFOA, France']).to_csv(TAB/'Table_S8.csv', index=False); N = {'california': 'California wells', 'france': 'France'}
    pd.DataFrame([[t, N[g], r['systems'], f"{100*r['target']:.0f}", f"{100*r['miss']:.1f}", f"{100*r['miss_range'][0]:.0f} to {100*r['miss_range'][1]:.0f}", f"{100*r['workload']:.0f}"] for t in C for g in N for r in O[t][g]['local']['results']], columns=['Compound','Data','Local systems','Target (%)','Mean miss rate (%)','5th to 95th percentile','Followed up (%)']).to_csv(TAB/'Table_S23.csv', index=False)
    pd.DataFrame([[t, N[g], e(O[t][g]['ap_table']), f"{O[t][g]['ap_index']:.3f}", f"{O[t][g]['ap_model']:.3f}", e(O[t][g]['T1']), f"{O[t][g]['T1']['p_holm']:.3f}", e(O[t][g]['minus_model']), e(O[t][g]['observed_expected'], 2)] for t in C for g in N], columns=['Compound','Data','AP, table','AP, first result only','AP, model','Table minus first result','P','Table minus model','Observed/expected']).to_csv(TAB/'Table_S20.csv', index=False)
def treatment_table():
    O = J('x_treatment.json'); N = {'all': 'All', 'never': 'Never reported', 'always': 'Reported with every sample', 'changed': 'Reported with some samples', 'never, same treatment at all events': 'Never reported, all treatment identical'}; q = lambda v: f"{100*v['est']:.1f} ({100*v['ci'][0]:.1f} to {100*v['ci'][1]:.1f})".replace('-', '−')
    pd.DataFrame([[t, N[k], f"{r['n']:,}", f"{r['first_over']:,}", q(r['unconfirmed']), f"{r['later_over']:,}", q(r['missed']), q(r['rule_minus_random'])] for t in C for k in N for r in [O[t][k]]], columns=['Compound','Treatment that removes PFAS','Sites','First over','Not confirmed (%)','Later over','Missed (%)','Any-PFAS rule minus random']).to_csv(TAB/'Table_S5.csv', index=False)
def protocol_table():
    """Overview of the eleven protocols, condensed from supplementary/PROTOCOL*.md."""
    A, C1, C2, C3 = 'All results of protocols 1 to ', 'any-PFAS rule against random follow-up', 'model against first result', 'model against any-PFAS rule'
    d = pd.DataFrame([
        ['1. National analysis', '22', 'Counts of agreement between the first sample and the four-sample mean', 'Censored random-effects boosting against each other method', 'Disagreement; ablation; risk control; left-out regions and states; later period; robustness; 12 ng/L trigger', 'Planned'],
        ['2. California', '23', 'All national results; structure of the California files, no concentration or outcome', f'{C1[0].upper()+C1[1:]}; {C2}; {C3}', 'Variation over time, reporting limits, number of samples, cut-offs, transfer of thresholds; five other states: first test and disagreement only', 'Planned'],
        ['3. France; other constituents', '23', 'Results of protocol 2; structure of the French files and of other Californian chemistry; press reports of PFOS in about 19% of tap samples in a separate French campaign', f'France: {C1}; {C2}; {C3}. California: changes in PFAS with changes in nitrate and conductivity', 'French limit; transfer of thresholds; direction of change', 'Planned'],
        ['4. Use in practice', '23', 'Results of protocols 1 to 3, including the outcomes used', 'Table of first result and other PFAS against first result; nitrate as a prompt for testing again', 'Local calibration of risk control', 'Planned, weaker evidence'],
        ['5. Federal trigger levels', '23', A+'4; none for the trigger levels', 'Any PFAS added to the federal trigger, against random addition', 'All rules of Table 2 that use the trigger', 'Planned, weaker evidence'],
        ['6. Treatment', '24', A+'5; none by treatment', 'None', 'Disagreement by reported treatment', 'Descriptive'],
        ['7. Stronger baseline', '24', A+'6', 'None', 'Random follow-up starting from PFOA or PFOS; later results of unconfirmed exceedances', 'Exploratory'],
        ['8. Analysis dates; restricted models', '24', A+'7', 'None', 'Same-day pairs by analysis date; national models limited to predictors available elsewhere; correction of predictors', 'Exploratory'],
        ['9. Typical and large changes', '24', A+'8, and most of the new numbers on variation, computed in an internal review by a language model', 'None', 'Median well, share of variance, pairs differing by more than 30%; corrections', 'Exploratory'],
        ['10. Unmeasured PFAS, weights, concentrations', '24', A+'9', 'None', 'Sites with all PFAS measured; weighted trigger comparison; equal concentrations; reporting limits; raw and treated water; overlap with national data', 'Exploratory'],
        ['11. Within systems; federal average', '25', A+'10', 'None', 'Gain between and within systems; values below 4 ng/L as zero; size of the fall; time between samples; results missing from the paper', 'Exploratory']],
        columns=['Protocol','Date','Already known','Planned tests','Other analyses','Status']); m = late_results(); d.insert(2, 'Commit', ['75bdd99f55', '7cd69b86c1', 'dfde67eb2b', '96beb024b1', 'f1affcdace', 'ca2708db5f', '9a29bab2d8', 'ae24cdf85e', 'd8811d9d4d', '8a454bdf2a', 'd5ca2ad5e6']); d['Reported late'] = [', '.join(dict.fromkeys(r[1] for r in m if r[0] == str(k))) or '–' for k in range(1, 12)]; d.to_csv(TAB/'Table_S25.csv', index=False)
    pd.DataFrame([[r[0], r[2], *r[3:]] for r in m], columns=['Protocol','Result','PFOS','PFOA','Either compound']).to_csv(TAB/'Table_S28.csv', index=False)
def late_results():
    """Results named in protocols 1 to 10 that were missing from the paper until protocol 11 (Supplementary Table 28). Each row: protocol, topic, result, PFOS, PFOA, either."""
    E, X, F, M, P, Tr, T6, B, Bt, H, K, V = (J(f) for f in ('e9_errors.json','x_confirmatory.json','x_france.json','x_mechanism.json','x_practice.json','x_trigger.json','x_treatment.json','x_baseline.json','x_batches.json','e14_matched_models.json','correction_before.json','x_coverage.json')); K = K['before protocol 9']; S_, Xe = J('x_states.json'), J('x_estimates.json'); m = '−'; R = []; r7 = pd.read_csv(RES/'e7_robustness.csv'); r7 = r7[(r7.model == 'gbm')&(r7.kind == 'reporting_limit')].groupby(['target','level']).ap.mean()
    p = lambda v, k=0: f'{100*v:.{k}f}'; n = lambda v, k=1, s=100: f'{s*v:.{k}f}'.replace('-', m) if round(abs(s*v), k) else f'{0:.{k}f}'; c = lambda v, k=1, s=100: f"{n(v['est'], k, s)} ({n(v['ci'][0], k, s)} to {n(v['ci'][1], k, s)})"; add = lambda k, topic, name, f, e='–': R.append([k, topic, name, *[f(t) for t in C], e])
    for k, l in (('index non-detect','the compound not detected in the first sample'), ('no PFAS detected in index sample','no PFAS detected in the first sample'), ('later mean 4-6 ng/L','a later mean below 6 ng/L'), ('single later sample','one later sample')): add('1', 'error analysis', f'Exceedances missed by boosting when it finds 90%: share with {l}, against the share among those found (%)', lambda t: f"{p(E[t]['share_missed'][k])}, {p(E[t]['share_caught'][k])}")
    for d, l in ((X, 'California wells'), (F, 'France')): add('2' if d is X else '3', 'share sampled again', f'{l}: share sampled again after the compound was detected, only other PFAS, no PFAS (%)', lambda t: ', '.join(p(d[t]['resampled'][k]['share']) for k in ('target detected','other PFAS only','none detected')))
    add('3', 'trend and season', 'Variation within wells explained by linear trends, and expected by chance (%)', lambda t: f"{p(M[t]['variance']['trend_share'])}, {p(M[t]['variance']['trend_share_by_chance'])}"); add('3', 'trend and season', 'Variation within wells explained by a season common to all wells (%)', lambda t: p(M[t]['variance']['season_share'], 2))
    f = F['french_limit']; R.append(['3', 'French limit, missed', 'Sum of 20 PFAS above 100 ng/L: later exceedances that the first sample missed', '–', '–', f"{p(f['missed'])}% of {f['later_over']}"])
    add('4', 'nitrate, pairs ranked highest', 'Share of reversed decisions in the 20% of pairs ranked highest, without and with nitrate (%); difference (percentage points)', lambda t: f"{p(P[t]['nitrate']['found_top20']['without'])}, {p(P[t]['nitrate']['found_top20']['with'])}; {c(P[t]['nitrate']['found_diff'])}")
    for g in ('california','france','states'): o = Tr[g]; w = 'PFOA and PFOS triggers only'; add('5', 'two triggers alone', f"{G[g]}: missed with the PFOA and PFOS triggers only (%); {p(o['followup'][w])}% followed up", lambda t: p(o[t]['miss'][w]['est'], 1), p(o['either']['miss'][w]['est'], 1))
    for g in ('california','france','states'): o = Tr[g]['either']['miss']; R.append(['5', 'either compound', f'{G[g]}: missed with the trigger, and with the trigger or any PFAS (%)', 'Table 2', 'Table 2', f"{p(o['federal trigger']['est'], 1)}, {p(o['trigger or any PFAS']['est'], 1)}"])
    add('6', 'changed treatment', 'Share of unconfirmed first exceedances at sites where treatment was reported with some samples only (%)', lambda t: p(T6[t]['share_of_unconfirmed_changed'], 1))
    add('7', 'later results, change', 'Unconfirmed at sites with one later sample: share with that sample below the reporting limit (%)', lambda t: c(B['unconfirmed'][t]['one later']['share'], 0)); add('7', 'later results, change', 'Median change from first to next result, at least (factor; unreported results as 4 ng/L)', lambda t: f"{B['change'][t]['median_fold_at_least']:.2f}")
    add('8', 'differences in variance', 'Variance of one result (log scale, × 1,000): 1 to 45 days minus two analysis dates on one day', lambda t: c(Bt[t]['primary']['var_3_minus_2'], 0, 1000)); add('8', 'differences in variance', 'The same: two analysis dates minus one', lambda t: c(Bt[t]['primary']['var_2_minus_1'], 0, 1000)); R.append(['8', 'correlation over 45 days', 'Correlation of PFOS and PFOA differences between samples 1 to 45 days apart', *['–']*2, c(Bt['together']['1 to 45 days apart'], 2, 1)])
    for k, l in (('as in California','as in California'), ('as in France','as in France'), ('as in California, without California','as in California, without Californian sites')):
        o = {t: H[t][k] for t in C}; add('8', 'restricted national models', f'National boosting, predictors {l}: average precision; exceedances missed minus those with all predictors (percentage points)', lambda t: f"{o[t]['ap']['est']:.3f}; {c(o[t]['minus_full'])}")
    add('8', 'restricted national models', 'The last model minus the any-PFAS rule (percentage points)', lambda t: c(H[t]['as in California, without California']['minus_rule']))
    add('9', 'large changes', 'Changes above 30%: 1 to 45 days minus two analysis dates on one day (percentage points)', lambda t: c(Bt[t]['typical']['primary']['45 days minus two dates']['large_wells'], 0)); add('9', 'values before corrections', 'Five states, exceedances missed by the model, before and after correction (%)', lambda t: f"{p(K[t]['five_states_miss_model']['est'], 1)}, {p(S_[t]['all']['miss_model']['est'], 1)}"); add('9', 'values before corrections', 'Boosting at a reporting limit of 8 ng/L, average precision before and after correction', lambda t: f"{K['raised_limit_ap'][t]['8.0']:.2f}, {r7[t, 8.]:.2f}"); add('9', 'values before corrections', 'California, next four quarters as reported, not confirmed and missed before (after) correction (%)', lambda t: ', '.join(f"{p(K[t]['next_four_quarters'][k], 1)} ({p(Xe[t]['X1']['native, next four quarters'][k], 1)})" for k in ('unconfirmed','missed')))
    for g in ('california','france','states'): o = V['limits'][g]; add('10', 'reporting limits', f'{G[g]}: first non-detects with a limit above 2 ng/L, and with none given', lambda t: f"{o['non_detects'][t]['above_2']:,}, {o['non_detects'][t]['not_given']:,} of {o['non_detects'][t]['n']:,}"); add('10', 'reporting limits', f'{G[g]}: exceedances missed by the trigger, with such a first non-detect', lambda t: '{limit_unclear} of {all}'.format(**o['missed_by_trigger'][t]), '{limit_unclear} of {all}'.format(**o['missed_by_trigger']['either']))
    for g in ('france','states'): o = V['limits'][g]['not moved']['shares']; add('10', 'reporting limits', f'{G[g]}: not confirmed and missed without sites whose first sample was moved by non-detects left out (%)', lambda t: f"{p(o[t]['unconfirmed'], 1)}, {p(o[t]['missed'], 1)}")
    y = V['types']; R.append(['10', 'raw and treated water, overlap', f"Michigan: sites with raw and treated results, of {y['points']:,}; days with both", '–', '–', f"{y['points_with_both']}; {y['days_with_both']}"])
    for g in ('california','states'): R.append(['10', 'raw and treated water, overlap', f'{G[g]}: systems that are also in UCMR 5', '–', '–', '{in_ucmr5:,} of {systems:,}'.format(**V['overlap'][g])])
    q = V['national']['without all six states']['rules']; add('10', 'national rows without six states', 'National without the six states: missed above the limit, detected, plus random, any PFAS (%)', *[(lambda t: ', '.join(p(q[t]['miss'][k]['est'], 1) for k in ('over','baseline','random','any')))]*1, ', '.join(p(q['either']['miss'][k]['est'], 1) for k in ('over','baseline','random','any')))
    return R
def later_table():
    O = J('x_describe.json')['later_samples']; q = lambda v: f"{100*v['est']:.1f} ({100*v['ci'][0]:.1f} to {100*v['ci'][1]:.1f})"
    pd.DataFrame([[t, {1: '1', 2: '2', 3: '3 or more'}[r['later']], f"{r['n']:,}", f"{100*r['surface']:.0f}", f"{r['first_over']:,}", q(r['unconfirmed']), f"{r['later_over']:,}", q(r['missed'])] for t in C for r in O[t]], columns=['Compound','Later samples','Sites','Surface water (%)','First over','Not confirmed (%)','Later over','Missed (%)']).to_csv(TAB/'Table_S1.csv', index=False)
def outcome_table():
    """Table 1: shares not confirmed and missed under different outcomes and data sets."""
    D, X, S_, F = J('x_describe.json')['later_samples'], J('x_estimates.json'), J('x_states.json'), J('x_france.json'); E = J('e1_summary.json'); f = lambda v, c: f"{100*v:.0f} ({100*c[0]:.0f}–{100*c[1]:.0f})"
    g = lambda o: (o['n'], f(o['unconfirmed'], o['unconfirmed_ci']), f(o['missed'], o['missed_ci'])); d = lambda o: (o['n'], f(o['unconfirmed']['est'], o['unconfirmed']['ci']), f(o['missed']['est'], o['missed']['ci']))
    R = [('National, all sites', lambda t: g({**E[t], 'n': E[t]['eps']})), ('National, one later sample', lambda t: d(D[t][0])), ('National, three or more later samples', lambda t: d(D[t][2])), ('Five states, all later samples', lambda t: g(S_[t]['all']['X1 national limits'])), ('France, all later samples', lambda t: g(F[t]['X1']['national limits'])), ('California wells, all later samples', lambda t: g(X[t]['X1']['national limits'])), ('California wells, each of the next four quarters', lambda t: g(J('x_within.json')['four quarters'][t]['next four quarters, below 4 ng/L as zero']))]
    pd.DataFrame([[n, f"{h('PFOS')[0]:,}", *h('PFOS')[1:], *h('PFOA')[1:]] for n, h in R], columns=['Data and outcome','Sites','PFOS not confirmed (%)','PFOS missed (%)','PFOA not confirmed (%)','PFOA missed (%)']).to_csv(TAB/'Table_1.csv', index=False)
G = {'national': 'National', 'california': 'California wells', 'france': 'France', 'states': 'Five states'}
def trigger_table():
    """Table 2: rules by reporting limit; the first three rows of each data set are the exploratory comparison of protocol 7."""
    O, B = J('x_trigger.json'), J('x_baseline.json'); c = lambda v: f"{100*v['est']:.1f} ({100*v['ci'][0]:.1f}–{100*v['ci'][1]:.1f})"; K = {'over': ('PFOA or PFOS above 4.0 ng/L', '4'), 'baseline': ('PFOA or PFOS detected', '4'), 'random': ('The same, plus random sites', '4'), 'any': ('Any PFAS detected', '3–5')}; N = {'federal trigger': ('Federal trigger levels', '2'), 'trigger or any PFAS': ('Federal trigger or any PFAS detected', '2 or lower')}; R = []
    for g in G:
        for k, (n, l) in K.items():
            if k != 'over' or g == 'national': R.append([G[g], n, l, f"{100*B[g]['followup']['any' if k == 'random' else k]:.0f}", *[c(B[g][t]['miss'][k]) for t in C]])
        if g != 'national':
            assert all(abs(B[g][t]['miss']['any']['est']-O[g][t]['miss']['any PFAS at UCMR 5 limits']['est']) < 1e-12 for t in C)
            for k, (n, l) in N.items(): R.append([G[g], n, l, f"{100*O[g]['followup'][k]:.0f}", *[c(O[g][t]['miss'][k]) for t in C]])
    pd.DataFrame(R, columns=['Data','Followed up when','Reporting limit needed (ng/L)','Followed up (%)','PFOS exceedances missed (%)','PFOA exceedances missed (%)']).to_csv(TAB/'Table_2.csv', index=False)
def baseline_table():
    """Any-PFAS rule against random additions; the part of the gain within systems, systems with both kinds of sites, and outcomes with values below 4 ng/L as zero (protocol 11)."""
    B, V, Y = J('x_baseline.json'), J('x_coverage.json'), J('x_within.json'); z = lambda v: 0. if abs(v) < .05 else v; c = lambda v, s=1: '{:.1f} ({:.1f} to {:.1f})'.format(*[z(100*u) for u in (s*v['est'], *sorted(s*w for w in v['ci']))]); Q = V['national']['without California']['rules']; N3 = (('PFOS','PFOS'),('PFOA','PFOA'),('either','Either')); L = lambda r: [f"{100*v['est']:.1f}" for v in r]; W = Y['systems']; Z = Y['systems, below 4 ng/L as zero']
    for g in G: assert all(abs(W[g][t]['whole']['est']+B[g][t]['any_minus_random']['est']) < 1e-12 for t in (*C, 'either'))
    R = [[G[g], n, f"{q['points']:,}", f"{q[t]['later']:,}", *L([q[t]['miss'][k] for k in ('baseline','random','any')]), c(q[t]['any_minus_baseline']), c(q[t]['any_minus_random']), c(W[g][t]['within'], -1)] for g in G for q in [B[g]] for t, n in N3]
    R += [[f"{G[g]}, {W[g]['mixed']['systems']} systems with both kinds of sites", n, f"{W[g]['mixed']['sites']:,}", f"{q['mixed_later']:,}", *L([q['mixed_missed_'+k] for k in ('base','random','any')]), c(q['mixed_any_minus_base']), '–', c(q['mixed_any_minus_random'])] for g in G for t, n in N3 for q in [W[g][t]]]
    R += [[f'{G[g]}, below 4 ng/L as zero', n, f"{q['points']:,}", f"{q[t]['later']:,}", *L([q[t]['miss'][k] for k in ('base','random5','any5')]), '–', c(q[t]['any5_minus_random']), c(Z[g][t]['within'], -1)] for g in ('california','france','states') for q in [Y['rules, below 4 ng/L as zero'][g]] for t, n in N3]
    R += [['National without California', n, f"{Q['points']:,}", f"{Q[t]['later']:,}", *L([Q[t]['miss'][k] for k in ('baseline','random','any')]), c(Q[t]['any_minus_baseline']), c(Q[t]['any_minus_random']), '–'] for t, n in N3]
    for g, l in (('california','California wells, all 13 PFAS measured'), ('states','Five states, eight PFAS measured'), ('states with HFPO-DA','Five states, nine PFAS measured')): q = V['complete'][g]; R += [[l, n, f"{q['points']:,}", f"{q[t]['later']:,}", *L([q[t]['miss'][k] for k in ('base','random5','any5')]), '–', c(q[t]['any5_minus_random']), '–'] for t, n in N3]
    pd.DataFrame(R, columns=['Data','Compound','Sites','Later over','Missed: PFOA or PFOS detected','Missed: plus random','Missed: any PFAS','Any PFAS minus PFOA or PFOS','Any PFAS minus random','Same, within systems']).to_csv(TAB/'Table_S6.csv', index=False)
def coverage_tables():
    """Protocol 10: PFAS measured in the first sample; trigger comparison under other weights and choices of points."""
    V = J('x_coverage.json'); M = V['measured']; R = []; K = [('PFNA',),('PFHxS','PFHpA'),('PFBS',),('PFHxA','PFDA'),('HFPO-DA',),('PFBA','PFPeA','PFPeS'),('6:2 FTS',)]      # columns with nearly equal shares
    def row(n, y, Z, full): w = [z['points'] for z in Z]; m = lambda f: sum(a*f(z) for a, z in zip(w, Z))/sum(w); R.append([n, y, f'{sum(w):,}', *[f"{100*min(m(lambda z: z['share'][p]) for p in k):.0f}" for k in K], '–' if full is None else f'{100*m(full):.0f}'])
    row('National', '2023–2026', [M['national']], None); q = M['california']['by_year']
    for a, b in ((2019, 2022), (2023, 2023), (2024, 2025), (2026, 2026)): row('California wells', f'{a}–{b}' if a < b else str(a), [q[str(y)] for y in range(a, b+1)], lambda z: z['complete'])
    q = M['states']['by_year']; [row('Five states', f'{a}–{b}', [q[str(y)] for y in range(a, b+1) if str(y) in q], lambda z: z['complete']) for a, b in ((2016, 2018), (2019, 2020), (2021, 2022))]; [row(n, 'all', [M['states']['by_state'][k]], lambda z: z['complete']) for k, n in (('MA','Massachusetts'),('NJ','New Jersey'),('VT','Vermont'),('MI','Michigan'),('IL','Illinois'))]
    q = M['france']['by_year']; row('France', '2022–2026', list(q.values()), lambda z: z['complete']); pd.DataFrame(R, columns=['Data','First samples','Sites',*[', '.join(k) for k in K],'Panel complete']).to_csv(TAB/'Table_S9.csv', index=False); R = []; c = lambda v, k=1: f"{100*v['est']:.{k}f} ({100*v['ci'][0]:.{k}f} to {100*v['ci'][1]:.{k}f})"; m1 = lambda v: f"{100*v['est']:.1f}"
    K0 = J('x_within.json')['rules, below 4 ng/L as zero']; U = {'california': [('All sites', V['planned']), ('Below 4 ng/L as zero', K0), ('Weighted', V['weighted']), ('Weighted, no cap', V['weighted, no cap']), ('All 13 PFAS measured', V['complete']), ('The same, weighted', V['complete, weighted']), ('The same, four PFAS ignored', {'california': V['california, complete points, four PFAS ignored']}), ('Limits clear', {'california': V['limits']['california']['limits clear']}), ('Both limits 2 ng/L or less', {'california': V['limits']['california']['both limits at most 2']}), ('First sample not moved', {'california': V['limits']['california']['not moved']['rules']})],
         'france': [('All sites', V['planned']), ('Below 4 ng/L as zero', K0), ('Weighted', V['weighted']), ('Weighted, no cap', V['weighted, no cap']), ('All 11 PFAS measured', V['complete']), ('The same, weighted', V['complete, weighted']), ('Limits clear', {'france': V['limits']['france']['limits clear']}), ('First sample not moved', {'france': V['limits']['france']['not moved']['rules']})],
         'states': [('All sites', V['planned']), ('Below 4 ng/L as zero', K0), ('Eight PFAS measured', V['complete']), ('Nine PFAS measured', {'states': V['complete']['states with HFPO-DA']}), ('Limits clear', {'states': V['limits']['states']['limits clear']}), ('Michigan types apart', {'states': V['types']['five states, types apart']['rules']})]}
    for g, L in U.items():
        for n, z in L:
            for t, l in (('PFOS','PFOS'),('PFOA','PFOA'),('either','Either')): o = z[g]; r = o[t]; R.append([G[g], n, f"{o['points']:,}", l, r['later'], m1(r['miss']['trigger']), m1(r['miss']['any5']), c(r['any5_minus_trigger']), c(r['G1'], 2), f"{r['found']} in {r['extra']:,}"])
    pd.DataFrame(R, columns=['Data','Sites used','Sites','Compound','Later over','Missed: trigger','Missed: any PFAS at UCMR 5 limits','Any PFAS minus trigger','Trigger or any PFAS minus random','Found at extra sites']).to_csv(TAB/'Table_S10.csv', index=False)
def test_tables():
    D = J('x_describe.json'); N = {'national': 'United States, national', 'california': 'California wells', 'states': 'Five states', 'france': 'France'}; g = lambda v: f'{v:.1f}' if v < 100 else f'{v:,.0f}'; E = J('x_coverage.json')['limits']; low = lambda k, t: '0' if k == 'national' else f"{100*E[k]['non_detects'][t]['at_most_2']/E[k]['non_detects'][t]['n']:.0f}"
    pd.DataFrame([[N[k], t, f"{q['points']:,}", f"{q['systems']:,}", f"{q['first_from'][:4]}–{q['first_to'][:4]}", f"{q['later_median']:.0f} ({q['later_min']}–{q['later_max']})", f"{100*q['detected']/q['points']:.1f}", f"{g(q['median'])} ({g(q['q1'])}–{g(q['q3'])})", g(q['max']), low(k, t)] for k in N for t in C for q in [D[k][t]]], columns=['Data','Compound','Sites','Systems','First samples','Later dates, median (range)','Detected in first sample (%)','Detected results, median (interquartile range), ng/L','Maximum, ng/L','Not detected, with a limit of 2 ng/L or less (%)']).to_csv(TAB/'Table_S26.csv', index=False)
    R = []; pv = lambda p: f'{p:.4f}' if p < .001 else f'{p:.3f}'; e2, X, F, M, P = J('e2_statistics.json'), J('x_confirmatory.json'), J('x_france.json'), J('x_mechanism.json'), J('x_practice.json'); u = J('x_describe.json')['national']
    def add(c, d, t, n, v, k=3, s=1): R.append([c, d, t, n, f"{s*v['est']:.{k}f} ({s*v['ci'][0]:.{k}f} to {s*v['ci'][1]:.{k}f})".replace('-', '−'), pv(v['p_holm'])])
    for t in C: b = max((v['ap'], k) for k, v in e2[t+'|D'].items() if k != 'cre_gb')[1]; q = e2[t+'|D'][b]; add(f'CRE-informed boosting minus {NM[b]} (average precision)', 'National', t, f"{u[t]['points']:,} ({u[t]['systems']:,})", dict(est=q['diff'], ci=q['diff_ci'], p_holm=q['p_holm']), 4)
    for d, o in (('California', {t: X[t]['wells'] for t in C}), ('France', {t: F[t]['censored'] for t in C})):
        for c, l, k, s in (('C1', 'Any-PFAS rule minus random follow-up (exceedances missed, percentage points)', 1, 100), ('C2', 'Model minus first result (average precision)', 3, 1), ('C3', 'Model minus any-PFAS rule (exceedances missed, percentage points)', 1, 100)):
            for t in C: add(l, d, t, f"{o[t]['n']:,} ({o[t]['systems']:,})", o[t][c], k, s)
    for c in ('nitrate','conductivity'):
        for t in C: q = M[t]['M1'][c]; add(f'Rank correlation of change in PFAS with change in {c}', 'California', t, f"{q['pairs']:,} pairs ({q['systems']})", q)
    for d in ('california','france'):
        for t in C: o = X[t]['wells'] if d == 'california' else F[t]['censored']; add('Table of first result and other PFAS minus first result (average precision)', d.capitalize(), t, f"{o['n']:,} ({o['systems']:,})", P[t][d]['T1'])
    for t in C: q = P[t]['nitrate']; add('Reversed decisions, with minus without nitrate (average precision)', 'California', t, f"{q['pairs']:,} pairs ({q['systems']})", q['N1'])
    G5 = J('x_trigger.json')
    for d in ('california','france'):
        for t in C: add('Any PFAS added to federal trigger, minus random addition (exceedances missed, percentage points)', d.capitalize(), t, f"{G5[d]['points']:,} ({G5[d]['systems']:,})", G5[d][t]['G1'], 1, 100)
    pd.DataFrame(R, columns=['Comparison','Data','Compound','n (systems)','Estimate (95% CI)','Adjusted P']).to_csv(TAB/'Table_S27.csv', index=False)
NO = {'-CRE': 'Without CRE score', '-co-PFAS': 'Without other PFAS', '-siblings': 'Without other sites', '-geography': 'Without geography', '-UCMR3 history': 'Without UCMR 3 history', '-survey': 'Without questionnaire', '-context': 'Without context', '-CRE -co-PFAS': 'Without CRE score and other PFAS', '-co-PFAS -siblings': 'Without other PFAS and other sites', '-siblings -geography': 'Without other sites and geography', 'index result only': 'First result only'}
def figS():
    d = J('e3_ablation.json'); f, ax = plt.subplots(1, 2, figsize=(6.4, 3), sharey=True); o = [k for k in d['PFOS'] if k != 'full']
    for a, t, l in zip(ax, C, 'ab'):
        for i, v in enumerate(o[::-1]): q = d[t][v]; a.plot(np.negative(q['diff_ci']), [i, i], color=C[t], lw=2); a.plot(-q['diff'], i, 'o', color=C[t], ms=5, mec='white')
        a.axvline(0, color=MUT, lw=.8, ls=':'); a.set_yticks(range(len(o)), [NO[k] for k in o[::-1]]); a.set_xticks([-.12, -.08, -.04, 0]); a.set_xlabel('Change in average precision (95% CI)'); a.set_title(f'{l}) {t}'); a.grid(axis='x', color='#eeeeee')
    f.tight_layout(); save(f, 'Figure_S3'); r = pd.read_csv(RES/'e7_robustness.csv'); g = r.groupby(['target','kind','level','model']).ap.agg(['mean','std']).reset_index(); f, ax = plt.subplots(2, 3, figsize=(6.4, 4.2), sharey=True); T = {'train_fraction': 'Share of training systems', 'lab_error_cv': 'Added error (log s.d.)', 'reporting_limit': 'Reporting limit (ng/L)'}
    for i, t in enumerate(C):
        for j, k in enumerate(T):
            for m in MC: q = g[(g.target == t)&(g.kind == k)&(g.model == m)]; ax[i, j].errorbar(q.level, q['mean'], yerr=q['std'], fmt='o'+ML[m], color=MC[m], mfc='white' if m == 'logit_index' else MC[m], ms=4, lw=1.4, label=N[m])
            ax[i, j].set_xlabel(T[k]); ax[i, j].grid(color='#eeeeee'); ax[i, j].set_title(f'{"abcdef"[3*i+j]}) {t}')
        ax[i, 0].set_ylabel('Average precision')
    ax[0, 0].legend(fontsize=6.3); f.tight_layout(); save(f, 'Figure_S5'); f, ax = plt.subplots(1, 2, figsize=(6.4, 2.9), sharey=True)
    for a, t, l in zip(ax, C, 'ab'):
        q = pd.read_csv(RES/f'oof_{t}.csv.gz')
        for m in ('gbm','logit_full'): b = pd.cut(q[m], [0, .01, .03, .1, .2, .4, .6, .8, 1], include_lowest=True); z = q.groupby(b, observed=True).agg(p=(m, 'mean'), y=('y', 'mean')); a.plot(z.p, z.y, 'o'+ML[m], color=MC[m], ms=4.5, lw=1.2, label=N[m])
        a.plot([0, 1], [0, 1], ':', color=MUT, lw=1); a.set_xlabel('Predicted probability'); a.set_title(f'{l}) {t}'); a.grid(color='#eeeeee')
    ax[0].set_ylabel('Observed frequency'); ax[0].legend(fontsize=6.5); f.tight_layout(); save(f, 'Figure_S7')
def tables():
    ci = lambda v, k=3: f'{v[0]:.{k}f} to {v[1]:.{k}f}'; e = J('e11_matched_workload.json'); O = []
    for t in C:
        for k, v in e[t].items(): O.append({'Compound': t, 'Follow-up rule': N[k], 'Followed up (%)': f"{100*v['followup']:.1f}", 'Missed (%)': f"{100*v['miss']:.1f} ({ci([100*z for z in v['miss_ci']], 1)})", 'Boosting, same workload (%)': f"{100*v['gbm']['miss']:.1f}", 'Difference (percentage points)': f"{100*v['gbm']['diff']:.1f} ({ci([100*z for z in v['gbm']['diff_ci']], 1)})"})
        for k, n in (('as in California','Any PFAS detected; boosting as in California'), ('as in France','Any PFAS detected; boosting as in France')): v = J('e14_matched_models.json')[t][k]; O.append({'Compound': t, 'Follow-up rule': n, 'Followed up (%)': f"{100*v['followup']:.1f}", 'Missed (%)': f"{100*v['miss_rule']['est']:.1f} ({ci([100*z for z in v['miss_rule']['ci']], 1)})", 'Boosting, same workload (%)': f"{100*v['miss_model']['est']:.1f}", 'Difference (percentage points)': f"{100*v['minus_rule']['est']:.1f} ({ci([100*z for z in v['minus_rule']['ci']], 1)})"})
    pd.DataFrame(O).to_csv(TAB/'Table_S18.csv', index=False); s = J('e2_statistics.json'); O = []
    for k, q in s.items():
        for m, v in q.items(): O.append({'Compound': k[:4], 'Outcome': {'D': 'Later mean > 4.0', 'T': 'Any later >= 12'}[k[-1]], 'Method': N[m], 'AP (95% CI)': f"{v['ap']:.3f} ({ci(v['ap_ci'])})", 'CRE-GB minus method (95% CI)': '' if 'diff' not in v else f"{v['diff']:.4f} ({ci(v['diff_ci'], 4)})", 'Holm p': '' if 'diff' not in v else f"{v['p_holm']:.3f}"})
    pd.DataFrame(O).to_csv(TAB/'Table_S16.csv', index=False); r = pd.read_csv(RES/'raw_results.csv').groupby(['target','outcome','model'])[['ap','auroc','brier','cal_slope']].agg(['mean','std']).round(4); r.columns = ['_'.join(c) for c in r.columns]; r.reset_index().to_csv(TAB/'Table_S17.csv', index=False)
    pd.read_csv(RES/'e4_risk_control.csv').groupby(['target','model','alpha'], dropna=False)[['miss_unit','miss_ep','followup']].mean().round(4).reset_index().to_csv(TAB/'Table_S21.csv', index=False)
    pd.read_csv(RES/'e6_temporal.csv').groupby(['target','model'])[['ap','auroc','brier','miss_0.05','follow_0.05','miss_0.1','follow_0.1','miss_0.2','follow_0.2']].mean().round(4).reset_index().to_csv(TAB/'Table_S22.csv', index=False); pd.read_csv(RES/'e5_region.csv').round(4).to_csv(TAB/'Table_S24.csv', index=False); pd.read_csv(RES/'e1_disagreement.csv', keep_default_na=False).to_csv(TAB/'Table_S3.csv', index=False)
def table_s7():
    O = []
    for t, r in J('e12_rule_checks.json').items():
        for g, v in r['groups'].items(): O.append({'Compound': t, 'Subgroup': g, 'Sites': v['n'], 'Later exceedances': v['pos'], 'Followed up (%)': f"{100*v['followup']:.1f}", 'Missed, any-PFAS rule': f"{100*v['miss_any']:.1f}", 'Missed, random': f"{100*v['miss_random']:.1f}", 'Difference': f"{100*v['diff']:.1f} ({100*v['diff_ci'][0]:.1f} to {100*v['diff_ci'][1]:.1f})"})
    pd.DataFrame(O).to_csv(TAB/'Table_S7.csv', index=False)
def table_s8():
    O = []; N = {'mean_outcome': 'Mean of later samples', 'single_later': 'One later sample', 'single_later_standardised': 'One later sample, same first concentrations'}; f = lambda v, c: f'{100*v:.1f} ({100*c[0]:.1f} to {100*c[1]:.1f})'
    for t, r in J('e13_source_water.json').items():
        for k, n in N.items(): v = r[k]; O.append({'Compound': t, 'Comparison': n, 'Groundwater (%)': f(v['gw'], v['gw_ci']), 'Surface water (%)': f(v['sw'], v['sw_ci']), 'Difference (percentage points)': f(v['diff'], v['diff_ci'])})
        v = J('x_within.json')['gaps'][t]['later sample after five to seven months, same first concentrations']; e = lambda k: f(v[k]['est'], v[k]['ci']); O.append({'Compound': t, 'Comparison': 'One later sample after five to seven months, same first concentrations', 'Groundwater (%)': e('groundwater'), 'Surface water (%)': e('surface water'), 'Difference (percentage points)': e('difference')})
    pd.DataFrame(O).to_csv(TAB/'Table_S4.csv', index=False)
def summaries():
    r = pd.read_csv(RES/'raw_results.csv'); m = {f'{t}|{o}|{k}': {c: dict(mean=float(g[c].mean()), sd=float(g[c].std())) for c in ('ap','auroc','brier') } for (t, o, k), g in r.groupby(['target','outcome','model'])}
    (RES/'metrics.json').write_text(json.dumps(m, indent=1)); (RES/'statistics.json').write_text(json.dumps({'method_comparison': J('e2_statistics.json'), 'ablation': J('e3_ablation.json'), 'matched_workload': J('e11_matched_workload.json'), 'random_follow_up': J('e12_rule_checks.json'), 'source_water': J('e13_source_water.json'), 'trigger': J('e8_trigger.json'), 'external_tests': J('x_confirmatory.json'), 'five_states': J('x_states.json'), 'external_estimates': J('x_estimates.json'), 'france': J('x_france.json'), 'mechanism': J('x_mechanism.json'), 'practice': J('x_practice.json'), 'baseline': J('x_baseline.json'), 'batches': J('x_batches.json'), 'matched_models': J('e14_matched_models.json'), 'coverage': J('x_coverage.json'), 'within_systems': J('x_within.json')}, indent=1))
def main():
    FIG.mkdir(exist_ok=True); TAB.mkdir(exist_ok=True)
    for g in (fig1, fig2, fig3, fig4, figS1, figS2, figS4, figS6, figS, outcome_table, baseline_table, coverage_tables, ext_tables, mech_table, batch_table, practice_tables, trigger_table, treatment_table, later_table, protocol_table, test_tables, tables, table_s7, table_s8, summaries): g()
if __name__ == '__main__': main()
