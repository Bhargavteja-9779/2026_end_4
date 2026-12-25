"""Check of the data dates, added in the final check: main counts of e1 without sampling events dated after the end of UCMR 5 sampling given by EPA (December 2025). No hypothesis, no choice depends on it."""
import json, pandas as pd
from src import data, features
from .agreement import cells
END = '2025-12-31'      # https://www.epa.gov/dwucmr/occurrence-data-unregulated-contaminant-monitoring-rule: "sample collection from January 2023 through December 2025"
def x16(S, cfg, out):
    t, h = data.load(); late = t.date > pd.Timestamp(END); g = lambda d: d[data.KEY].agg('|'.join, axis=1).nunique(); O = dict(end=END, sampling_events=len(t), events_after_end=int(late.sum()), sites=g(t), sites_with_events_after_end=g(t[late]), first_date=str(t.date.min().date()), last_date=str(t.date.max().date()))
    for a in cfg['targets']:
        O[a] = {}
        for n, (x, y, m) in (('all dates', S[a][:3]), ('without events after the end', features.make(t[~late], h, a, cfg))): f, D = x.y1.values >= cfg['exceed_at'], y.D.values == 1; O[a][n] = dict(first_over=int(f.sum()), later_over=int(D.sum()), unconfirmed=float((f&~D).sum()/f.sum()), missed=float((~f&D).sum()/D.sum()), **cells(len(f), f.sum(), D.sum(), (f&~D).sum()/f.sum(), (~f&D).sum()/D.sum()))
    (out/'x_dates.json').write_text(json.dumps(O, indent=1))
