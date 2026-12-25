"""Check the source files in data/raw against data/input_files.csv (name, size, SHA-256). Usage: python -m src.inputs"""
import hashlib, pandas as pd
from pathlib import Path
D = Path(__file__).resolve().parents[1]/'data'
def digest(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        while b := f.read(1 << 22): h.update(b)
    return h.hexdigest()
def check(folder=D):
    """Status of every listed file: same, different or not present."""
    t = pd.read_csv(D/'input_files.csv'); r = {}
    for f, n, s in zip(t.File, t.Bytes, t['SHA-256']): p = next((folder/k/f for k in ('raw','source') if (folder/k/f).exists()), None); r[f] = 'not present' if p is None else 'same' if p.stat().st_size == n and digest(p) == s else 'DIFFERENT'
    return r
if __name__ == '__main__': [print(f'{v:12} {k}') for k, v in check().items()]
