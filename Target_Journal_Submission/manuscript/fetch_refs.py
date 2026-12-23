"""Bibliographic data by DOI from Crossref/DataCite -> references.json (Nature style strings)."""
import json, time, html, re, urllib.request, urllib.parse
D = dict(tokranov='10.1126/science.ado6638', hu='10.1021/acs.estlett.6b00260', liddie='10.1021/acs.est.2c07255', smalling='10.1016/j.envint.2023.108033', khanal='10.1371/journal.pone.0299789', andrews='10.1021/acs.estlett.0c00713', maruzzo='10.1289/ehp14721', cserbik='10.1038/s41545-023-00236-y', wee='10.1038/s41545-023-00274-6', hall='10.1016/j.scitotenv.2023.165091', cadwallader='10.1002/aws2.1284', dong='10.1021/acsestwater.3c00134', barton='10.1038/s41370-024-00705-7', wang='10.1016/j.envpol.2026.128849', lin='10.26434/chemrxiv.15012734/v1', weber='10.1186/s12302-025-01314-3', liu='10.1038/s41545-026-00647-7', jiang='10.1038/s41545-026-00610-6', bates='10.1561/2200000101', dunn='10.1080/01621459.2022.2060112', kapoor='10.1016/j.patter.2023.100804', roberts='10.1111/ecog.02881', saito='10.1371/journal.pone.0118432', breiman='10.1023/A:1010933404324', tobin='10.2307/1907382', helsel='10.1021/es00082a001', cameron='10.1162/rest.90.3.414', barnett='10.1093/ije/dyh299', grinsztajn='10.52202/068431-0037', brier='10.1175/1520-0493(1950)078<0001:vofeit>2.0.co;2', nasem='10.17226/26156')
def ini(a): return f"{a['family'].title() if a['family'].isupper() else a['family']}, "+' '.join(p[0]+'.' for p in re.split(r'[ \-]+', a.get('given', '')) if p) if a.get('family') else a.get('name', '')
N = dict(singer='10.1007/s10661-026-15715-1', gao='10.3390/w18212723', george='10.1016/j.jenvman.2021.113359', mcmahon='10.1021/acs.est.1c04795', tripod='10.1136/bmj-2023-078378', shap='10.1038/s42256-019-0138-9', seaman='10.1177/0962280210395740', schwet='10.1021/acs.est.9b07303', nathaniel='10.1038/s41545-024-00417-3', ambel='10.1038/s41545-023-00272-8', airev='10.1038/s41545-026-00555-w', sensor='10.1038/s41545-026-00595-2', zheng='10.1038/s41545-025-00466-2', steele='10.3390/toxics6030056', island='10.1039/d5em00005j', bexfield='10.1111/gwat.12174')      # added for the external validation; fetched with: python fetch_refs.py new
import sys; NEW = 'new' in sys.argv[1:]; D = N if NEW else {**D, **N}
out = json.load(open('references.json')) if NEW else {}
for k, d in D.items():
    for t in range(6):
        try: w = json.load(urllib.request.urlopen('https://api.crossref.org/works/'+urllib.parse.quote(d, safe=''), timeout=15))['message']; break
        except Exception as e: w = None; time.sleep(2.5)
    if not w: print('MISSING', k); continue
    A = [ini(a) for a in w.get('author', [])]; au = (A[0]+' et al.') if len(A) > 5 else (', '.join(A[:-1])+' & '+A[-1] if len(A) > 1 else (A[0] if A else '')); ti = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', '', w['title'][0]))).strip().rstrip('.')
    if ti.isupper(): ti = ti.capitalize()
    c = html.unescape((w.get('container-title') or [''])[0]); y = w['issued']['date-parts'][0][0]; pg = (w.get('page') or w.get('article-number') or '').replace('-', '–'); v = w.get('volume')
    out[k] = f"{au} {ti}. "+(f"*{c}* " if c else (f"Preprint at " if 'chemrxiv' in d else ''))+(f"**{v}**, " if v else '')+(f"{pg} " if pg else '')+(f"({y}). " if c else '')+f"https://doi.org/{d}"+(f" ({y})" if not c else '')+'.'
    print(k, '|', out[k]); time.sleep(.5)
json.dump(out, open('references.json', 'w'), indent=1, ensure_ascii=False)
