#!/usr/bin/env python3
"""python run_all.py --mode quick|full [--stages e1,e2,...]"""
import argparse, json, os, platform, sys, time
from pathlib import Path
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('PYTHONWARNINGS', 'ignore')
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H))
from experiments.suite import STAGES, setup
if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('--mode', choices=['quick','full'], default='quick'); a.add_argument('--stages', default=','.join(STAGES)); a.add_argument('--no-figures', action='store_true'); q = a.parse_args()
    cfg = json.loads((H/'config/default.json').read_text()); 
    if q.mode == 'quick': cfg.update(cfg['quick'])
    out = H.parent/('results' if q.mode == 'full' else 'results/quick'); (out/'experiment_logs').mkdir(parents=True, exist_ok=True); S = setup(cfg); T = {}
    for s in q.stages.split(','):
        t = time.time(); STAGES[s](S, cfg, out); T[s] = round(time.time()-t, 1); print(s, T[s], 's', flush=True)
        (out/f'experiment_logs/{s}.json').write_text(json.dumps(dict(stage=s, mode=q.mode, seconds=T[s], python=platform.python_version(), machine=platform.machine(), seeds=cfg['seeds'], boot=cfg['boot'])))
    if q.mode == 'full' and not q.no_figures:
        from src.figures import main; main(); print('figures and tables written', flush=True)
