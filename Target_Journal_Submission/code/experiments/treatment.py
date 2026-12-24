"""Protocol 6: disagreement between index and later samples by reported PFAS-relevant treatment (UCMR 5)."""
import json, numpy as np, pandas as pd
from src import stats, data
def x10(S, cfg, out):
    t = data.load()[0]; has = lambda s, c: s.fillna('').str.split('|').map(lambda v: bool(set(v)&c)); t['ep'] = t[data.KEY].agg('|'.join, axis=1)
    t['r'] = has(t.TreatmentInformation, {'PAC','GAC','IEX'})|has(t.PFASTreatment, {'PAC','GAC','IEX','NRO','BAC'}); t['inf'] = t.TreatmentInformation.fillna('DKN'); O = {}
    for a, (x, y, m, Y) in S.items():
        g = t[t[a].notna()].groupby('ep'); al, an = g.r.all().reindex(x.index).values, g.r.any().reindex(x.index).values; same = ((g.inf.nunique() == 1)&~g.inf.first().str.contains('DKN')).reindex(x.index).values
        G = {'all': np.ones(len(x), bool), 'never': ~an, 'always': al, 'changed': an&~al, 'never, same treatment at all events': ~an&same}; W = np.array(list(stats.boot_weights(m.PWSID.values, cfg['boot']))); D = y.D.values == 1; f = x.y1.values >= cfg['exceed_at']; tg = x.y1.values > 0; ap = tg|(x.co_n.values > 0); r = {}
        for n, k in G.items():
            def sh(z, d): d = d&k; return dict(est=float((z&d).sum()/d.sum()), ci=stats.ci((W@(z&d))/np.maximum(W@d, 1e-9)))
            q = lambda V: (V@(D&k&~ap)/np.maximum(V@(D&k), 1e-9))-(V@(D&k&~tg)/np.maximum(V@(D&k), 1e-9))*(1-(V@(ap&~tg&k))/np.maximum(V@(~tg&k), 1e-9)); o = np.ones((1, len(D)))
            r[n] = dict(n=int(k.sum()), systems=int(m.PWSID[k].nunique()), first_over=int((f&k).sum()), unconfirmed=sh(~D, f), later_over=int((D&k).sum()), missed=sh(~f, D), any_miss=sh(~ap, D), rule_minus_random=dict(est=float(q(o)[0]), ci=stats.ci(q(W))))
        r['share_of_unconfirmed_changed'] = float((f&~D&G['changed']).sum()/(f&~D).sum()); O[a] = r
    (out/'x_treatment.json').write_text(json.dumps(O, indent=1))
