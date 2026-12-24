"""Independent recomputation of protocol 6 from the raw UCMR 5 file. Standard library only, none of the project code. Usage: python independent_check_treatment.py"""
import csv, io, zipfile, datetime as dt, collections as C
from pathlib import Path
z = zipfile.ZipFile(Path(__file__).resolve().parent/'data/raw/ucmr5.zip'); rd = lambda n: csv.DictReader(io.TextIOWrapper(z.open(n), encoding='latin1'), delimiter='\t')
key = lambda r: (r['PWSID'], r['FacilityID'], r['SamplePointID']); mean = lambda a: sum(a)/len(a); T = set()
for r in rd('UCMR5_AddtlDataElem.txt'):
    v = (r['Response'] or '').strip()
    if (r['AdditionalDataElement'] == 'TreatmentInformation' and v in ('PAC','GAC','IEX')) or (r['AdditionalDataElement'] == 'PFASTreatment' and v in ('PAC','GAC','IEX','NRO','BAC')): T.add((key(r), r['SampleEventCode']))
V = {a: C.defaultdict(lambda: C.defaultdict(list)) for a in ('PFOS','PFOA')}; E = {a: C.defaultdict(dict) for a in V}
for r in rd('UCMR5_All.txt'):
    a = r['Contaminant']
    if a in V: m, d, y = map(int, r['CollectionDate'].split('/')); q = dt.date(y, m, d); V[a][key(r)][q].append(1000*float(r['AnalyticalResultValue'] or 0)); c = r['SampleEventCode']; E[a][key(r)][q] = min(c, E[a][key(r)].get(q, c))
for a in V:
    n = C.Counter()
    for k, d in V[a].items():
        q = sorted(d); l = [x for x in q[1:] if (x-q[0]).days >= 30]
        if not l: continue
        f = mean(d[q[0]]) >= 4.05-1e-9; o = mean([mean(d[x]) for x in l]) >= 4.05-1e-9; h = [(k, E[a][k][x]) in T for x in q]; g = 'never' if not any(h) else 'always' if all(h) else 'changed'
        for s in (g, 'all'): n[s, 'n'] += 1; n[s, 'first'] += f; n[s, 'unconfirmed'] += f and not o; n[s, 'later'] += o; n[s, 'missed'] += o and not f
    print(a, {s: (n[s,'n'], n[s,'first'], f"{100*n[s,'unconfirmed']/n[s,'first']:.1f}%", n[s,'later'], f"{100*n[s,'missed']/n[s,'later']:.1f}%") for s in ('all','never','always','changed')}, 'unconfirmed in changed', f"{100*n['changed','unconfirmed']/n['all','unconfirmed']:.1f}%")
