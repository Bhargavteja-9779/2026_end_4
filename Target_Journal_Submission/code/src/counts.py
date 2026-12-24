"""What became of every record a reader reads (protocol 9, part D). Saved in data/processed/reader_counts.json."""
import json, re, numpy as np, pandas as pd
from .data import PROC
F = 'reader_counts.json'; NUM, ND, BAD = 'number', 'non-detect', 'not readable'
_n = re.compile(r'[-+]?(\d+\.?\d*|\.\d+)([eE][-+]?\d+)?')
def label(text, nd, reasons=()):
    """One label per record: non-detect where nd is true, number where the text is one, otherwise 'not readable: text'. reasons: (mask, label) pairs that take precedence."""
    s = pd.Series(text).fillna('').astype(str).str.strip(); r = pd.Series(np.where(s.map(lambda v: bool(_n.fullmatch(v))), NUM, BAD+': '+s), index=s.index); r[np.asarray(nd, bool)] = ND
    for m, l in reasons: r[np.asarray(m, bool)] = 'left out: '+l
    return r
def save(source, labels, out=PROC, **extra):
    c = {k: int(v) for k, v in labels.value_counts().sort_index().items()}; p = out/F; o = json.loads(p.read_text()) if p.exists() else {}; o[source] = dict(records=len(labels), became=c, **extra); p.write_text(json.dumps(dict(sorted(o.items())), indent=1, ensure_ascii=False))
    bad = {k: v for k, v in c.items() if k.startswith(BAD)}; print(source, len(labels), 'records;', c if len(c) < 12 else {k: v for k, v in c.items() if k in (NUM, ND)}, *(['WARNING, text without a number:', bad] if bad else [])); return o[source]
