"""P7-C008. New receipts, new students, and purchasing an entire lesson."""
import sys
from pathlib import Path
import time
import numpy as np
import torch
from evidence import table, save_means as merge
from bureau import (STARTS, AIMS, environment, teach, train, official, view,
                    diagnostics, utility, centers, compete, check_finite)

SHAPES = [(8,64),(64,8),(64,64)]
ACCURACY = [(0.,.6,1.), (0.,.6,1.), (0.,.2,.32,.36,.40,.44,.48,.60,1.)]
RATES = (0.,1.)
N, BATCH = 8192, 4
FREE, CHOSEN, WIDE = (AIMS.index(a) for a in ('free','selected','all'))


def mean2(ans):
    def c(a):
        return a.double().cpu().numpy()
    return {k:c(v) for k,v in ans.items()}


def school(data, seeds, t, rep):
    tr, decoder, valid, test = data
    b, size, m = tr[0].shape
    n = tr[1].size(2)
    book, changed, last = train(tr, seeds, t, rep)
    co, cv, ct = [teach(env, book, t) for env in (decoder, valid, test)]
    dest = centers(*decoder[1:], co, t)
    val, ix = compete(valid, cv, dest, t)
    gain,_ = compete(test, ct, dest, t, ix)
    bits = view(ct, ix)
    dg = diagnostics(test, bits, t)
    # A narrow bid and one costing slightly more than the best elementary signal.
    sparse = max(1+t*t, (m/n)*(1-t*t))
    info = dict(valid=val, gain=gain, buy=(val>.85*sparse).float(),
                expensive=(val>1.04*sparse).float(),
                net=(gain-.85*sparse)*(val>.85*sparse),
                net_high=(gain-1.04*sparse)*(val>1.04*sparse),
                fact_won=(dg['fact']>.85).float(), value_won=(dg['interest']>.85).float(),
                mix_won=(dg['mix']>.85).float(), **dg)
    for target,k in zip(RATES,['blind','knows']):
        if t == target:
            after = gain
        else:
            fresh = centers(*decoder[1:], co, target)
            after,_ = compete(test, ct, fresh, target, ix)
        info[k] = after
    out = dict(last_move=changed[:, 0], last_value=last[:, 0],
               hand=ix[:, WIDE].ge(STARTS+4).float(),
               unseeded=ix[:, CHOSEN].lt(STARTS).float(),
               seeded_job=ix[:, CHOSEN].eq(STARTS).float(),
               seeded_fact=ix[:, CHOSEN].eq(STARTS+1).float(),
               seeded_value=ix[:, CHOSEN].eq(STARTS+2).float(),
               seeded_mix=ix[:, CHOSEN].eq(STARTS+3).float())
    return info, out, bits


def experiment(seeds, m, n, rates):
    # Independent teacher and reader histories, including validation, same last panel.
    shared = environment(seeds, m, n, N, 14, 3, 'cuda')
    log = {}
    for rep in (0, 1):
        sample = [environment(seeds, m, n, cnt, tag, rep, 'cuda')
                  for cnt, tag in [(N, 11), (N, 12), (N//2,13)]] + [shared]
        for t in rates:
            kw, other, bits = school(sample, seeds, t, rep)
            log.setdefault(t, []).append((kw, other, bits))
        del sample
    for t, pair in log.items():
        (x,a,v), (y,b,u) = pair
        info = {k:(x[k]+y[k])/2 for k in x}
        extra = {k:(a[k]+b[k])/2 for k in a}
        info['agreement'] = .5+.5*(((2*u-1)*(2*v-1)).mean(1)).abs()
        info['swing'] = abs(x['gain']-y['gain'])
        to_host = mean2(info)
        fields = mean2(extra)
        check_finite(*to_host.values(), *fields.values())
        yield t, to_host, fields


def save_means(dest, name, rows, keys):
    # 'n' is the number of clients. Reserve it for the shared summary helper.
    items = [{('clients' if k=='n' else k):v for k,v in row.items()} for row in rows]
    group = [('clients' if k=='n' else k) for k in keys]
    merge(dest, name, items, group)


def study(dest, first, count):
    torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.set_num_threads(1)
    rows, trace = [], []
    then = time.time()
    for low in range(first, first+count, BATCH):
        seeds = np.arange(low, min(first+count, low+BATCH))
        for (m,n), rates in zip(SHAPES, ACCURACY):
            for t, info, extra in experiment(seeds, m, n, rates):
                for i, seed in enumerate(seeds):
                    base = dict(seed=seed, m=m,n=n,t=t)
                    trace.append(dict(**base, **{k:x[i] for k,x in extra.items()}))
                    for j, teacher in enumerate(AIMS):
                        rows.append(dict(**base, teacher=teacher,
                                         **{k:x[i,j] for k,x in info.items()}))
        print(low, round(time.time()-then, 1), flush=True)
        if len(rows) % (BATCH*len(AIMS)*sum(map(len, ACCURACY))*4) == 0:
            table(dest,'interim',rows)
    table(dest,'all_lessons',rows)
    table(dest,'all_selection',trace)
    save_means(dest, 'college',rows,('m','n','t','teacher'))
    save_means(dest, 'college_search',trace,('m','n','t'))
    return rows


if __name__ == '__main__':
    study(Path(sys.argv[1]), *map(int, sys.argv[2:]))
