"""P7-C008 study 8. Paired experience, curriculum and iteration counterfactuals."""
import sys
from pathlib import Path
import time
import numpy as np
import torch
from census import track, config, panel
from evidence import grade, save_means, table, child

FULL = 262144
FEW = 8192
STEPS = [1, 8, 24, 128]
CHECKS = (0., .6)


def investigate(seed, width=256):
    top = panel(seed,0,FULL,width,width)
    readers = panel(seed,2,32768,width,width)
    held = panel(seed,1,16384,width,width)
    def sub(n):
        return top[0][:n], top[1][:n]
    codes = torch.tensor(np.random.default_rng(child(seed, 935)).integers(
                   0,2,FEW,dtype='i1'),dtype=torch.float32,device='cuda')
    rows = []
    for t in CHECKS:
        def test(label, count, *, kind='task', start=None, warm=0):
            records, book = track(sub(count), held, readers, t, STEPS, kind,start,warm)
            for k, rec in records.items():
                rows.append(dict(seed=seed, t=t, teacher=label, step=k, **rec))
            return book
        test('few',FEW)
        test('large',FULL//2)
        test('full',FULL)
        test('random',FEW,kind='noise',start=codes)
        # SAME first eight light passes. Retain the learned mapping for all panels.
        _,warmbook=track(sub(FEW), held, readers, t, [8])
        test('staged',FULL,start=warmbook,warm=8)
    return rows


def results(out, rows, first, count):
    keys = list(range(first,first+count))
    save_means(out,'growth',rows,('t','teacher','step'))
    d = {(r['seed'],r['t'],r['teacher'],r['step']):r for r in rows}
    def x(t, teacher, metric='gain', step=128):
        return np.array([d[(k,t,teacher,step)][metric] for k in keys])
    tests = [
        ('full_retains',x(0.,'full','job'),'>',.98),
        ('few_abstracts',x(0.,'few','mix'),'>',.87),
        ('more_can_hurt',x(0.,'few')-x(0.,'full'),'>',.32),
        ('staged_recovers',x(0.,'staged')-x(0.,'full'),'>',.47),
        ('more_after',x(0.,'staged')-x(0.,'few'),'>',.11),
        ('long_still',abs(x(0.,'full')-x(0.,'full',step=24)),'<',.02),
        ('with_notice',x(.6,'full','job'),'>',.85),
        ('with_notice_repair',x(.6,'staged')-x(.6,'full'),'>',.28),
        ('with_notice_fact',x(.6,'staged','fact'),'>',.96),
        ('small_learns_fact',x(.6,'few','fact'),'>',.95),
        ('judgment_start',x(.6,'few')-x(.6,'random'),'>',.18),
        ('random_long',x(.6,'random')-x(.6,'random',step=24),'<',.13),
        ('staged_competes',x(.6,'staged')-x(.6,'random'),'>',.13)]
    grade(out,'growth_tests',tests,keys)


def main(out, first, n):
    config()
    rows = []
    then = time.time()
    for seed in range(first,first+n):
        rows.extend(investigate(seed))
        if (seed-first+1)%4==0:
            table(out,'all_growth',rows)
            print(seed,round(time.time()-then,1),flush=True)
    results(out, rows, first, n)


if __name__ == '__main__':
    main(Path(sys.argv[1]),*map(int,sys.argv[2:]))
