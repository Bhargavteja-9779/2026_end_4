"""Restatement added after internal review 10, no new analysis: share of sites where the first and the later decision agree, from decision counts that other stages had saved."""
import json, pandas as pd
def cells(n, first, later, unconfirmed, missed):
    """Two-by-two table from the number of sites, first and later exceedances, and the shares not confirmed and missed."""
    a, b = unconfirmed*first, missed*later; u, m = round(a), round(b); assert abs(a-u) < 1e-6 and abs(b-m) < 1e-6 and first-u == later-m
    o = dict(sites=int(n), both=int(first-u), first_only=u, later_only=m, neither=int(n-first-m)); assert sum(v for k, v in o.items() if k != 'sites') == n
    return {**o, 'same_decision': (o['both']+o['neither'])/n, 'neither_share': o['neither']/n, 'no_site_exceeds': 1-later/n, 'differ_among_any_exceedance': (u+m)/(n-o['neither'])}
def x15(S, cfg, out):
    J = lambda f: json.loads((out/f).read_text()); D = pd.read_csv(out/'e1_disagreement.csv', keep_default_na=False).set_index(['target','group','level']); X, C, F, Q, O = J('x_describe.json'), J('x_estimates.json'), J('x_france.json'), J('x_within.json')['four quarters'], {}; St = J('x_states.json')
    for t in ('PFOS','PFOA'):
        g = lambda o: cells(o['n'], o['index_over'], o['later_over'], o['unconfirmed'], o['missed']); r = lambda k: cells(k['n'], k['first_over'], k['later_over'], k['unconfirmed']['est'], k['missed']['est'])
        d = D.loc[(t, 'all', 'all')]; b = D.loc[(t, 'band', 'ND')]; o = cells(d.n, d.index_over, d.later_over, d.over_not_confirmed/d.index_over, d.missed/d.later_over); o.update(first_not_detected=int(b.n), first_not_detected_later_not_over=int(b.n-b.later_over))
        O[t] = {'National, all sites': o, 'National, one later sample': r(X['later_samples'][t][0]), 'National, three or more later samples': r(X['later_samples'][t][2]), 'Five states, all later samples': g(St[t]['all']['X1 national limits']), 'France, all later samples': g(F[t]['X1']['national limits']), 'California wells, all later samples': g(C[t]['X1']['national limits']), 'California wells, each of the next four quarters': g(Q[t]['next four quarters, below 4 ng/L as zero'])}
    (out/'x_agreement.json').write_text(json.dumps(O, indent=1))
