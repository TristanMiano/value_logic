"""Descriptive examination of two frozen records on their exact repeat tickets."""
from eight import (HERE, populations, KEYS, recover, SEED, SAMPLES, DAY, njit, np, pd, Path,
                   play, prior, true_p, tickets, offers, voyage, grade, sys)
from families import menu, proposals, ACCEPT


@njit(cache=True)
def steps(seed, pair, side, pop):
    np.random.seed(seed)
    jobs = np.random.randint(1, 2147483646, (6*len(pop), 5))
    donor = np.random.randint(0, len(pop), (6*len(pop), 2))[pair, side]
    np.random.seed(jobs[pair, side])
    crew, o = pop[pair % len(pop)]
    now = old = crew
    moved = False
    index = np.zeros(3, dtype=np.int64)
    for k in range(3):
        r, h = tickets(2)
        y = proposals(now, crew, old, moved, pop[donor, 0], True, 1.)
        draw = np.random.randint(3)
        j, _, _ = menu(y, o, r, h, np.full(2, 3.), .34, ACCEPT, 0, draw, 1.1)
        index[k] = j
        if j:
            old = now.copy()
            now = y[j].copy()
            moved = True
    return donor, index, now


@njit(cache=True)
def detail(seed, crew, desk, workers, scene):
    np.random.seed(seed)
    z = np.zeros((4, 7))
    for _ in range(SAMPLES):
        for k in range(4):
            if k < 3:
                wa, wb, _, _, va, vb, fee = scene[k]
                assert fee or not np.array_equal(crew, workers[k])
                pa = true_p(prior(wa), np.random.random())
                pb = true_p(prior(wb), np.random.random())
                day = np.random.random((DAY, 9))
                offers(day)
            else:
                r, h = tickets(0)
                wa, wb, pa, pb, va, vb = voyage(r, np.full(2, 3.), -1)
                day = h[0]
                fee = 0.
            a = play(workers[min(k, 2)], day, wa, wb, pa, pb, va, vb)
            b = play(crew, day, wa, wb, pa, pb, va, vb)
            z[k, 0] += a[0]-b[0]
            z[k, 1] += grade(desk, a, va, vb, fee)-grade(desk, b, va, vb, 0.)
            z[k, 2] += a[1]-b[1]
            z[k, 3] += a[2]-b[2]
            z[k, 4] += a[7]-b[7]
            z[k, 5] += a[8]-b[8]
            z[k, 6] += a[4]-b[4]
    return z/SAMPLES


def run(source):
    paired = pd.read_csv(HERE/'tables'/'picked.csv')
    verified = pd.read_csv(HERE/'tables'/'repeated.csv')
    pops = populations('flex', source)
    rows = []
    for i in paired.index[paired.arm == 'flex']:
        rec = paired.loc[i]
        key, p, side = rec.key, rec.pair, rec.side
        seed = key*1000 + 38500000
        pop = pops[key-KEYS[0]]
        a, workers, scene = recover(seed, p, side, pop, True)
        d, steps0, last = steps(seed, p, side, pop)
        assert np.array_equal(last, workers[-1])
        assert steps0[0] == 2 and np.array_equal(workers[0], pop[d, 0])
        crew, desk = pop[p % len(pop)]
        vals = detail(SEED+i, crew, desk, workers, scene)
        ref = verified.loc[i]
        assert abs(vals[:3, 0].sum()-ref.gross) < 1e-7
        assert abs(vals[:3, 1].sum()-ref.review) < 1e-7
        assert abs(vals[3, 0]-ref.child) < 1e-7
        # H is the equally weighted mixture. T is the value at the final quote.
        # Extremize over all endpoints of the two simultaneous intervals.
        cutoffs = []
        for x in (0, -1, 1):
            for y in (0, -1, 1):
                h = ref.child+x*ref.child_radius
                t = ref.last_price+y*ref.last_price_radius
                blue, gold = (t, 2*h-t) if scene[-1, 4] > scene[-1, 5] else (2*h-t, t)
                assert blue < 0 < gold
                cutoffs.append(-blue/(gold-blue))
        print(key, 'break-even gold probability', cutoffs[0], min(cutoffs), max(cutoffs))
        for j in range(4):
            price = 'random' if j == 3 else ('blue' if scene[j, 4] > scene[j, 5] else 'gold')
            action = 'copy final' if j == 3 else ('keep', 'adjust', 'borrow' if j == 0 else 'restore')[steps0[j]]
            rows.append(dict(key=key, slot=p % 64, donor=d, live=a[0], lock=a[1], job=j+1,
                             action=action, high=price, fee=0. if j == 3 else scene[j, 6],
                             **dict(zip(('gross', 'review', 'blue', 'gold', 'repair', 'pairs', 'labor_net'), vals[j]))))
    pd.DataFrame(rows).to_csv(HERE/'tables'/'worked.csv', index=False, float_format='%.9g', lineterminator='\n')


if __name__ == '__main__':
    run(Path(sys.argv[1]))
