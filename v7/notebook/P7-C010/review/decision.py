"""P7-C010 review. Exact optimal sequential information policies, standard library only."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product

N, D, Q, X = 0, 1, 2, 3
names = "NDQX"
worlds = tuple(range(4))
p = tuple(F(i, 25) for i in (1, 3, 4, 17))
catalog = ((F(0), F(0)), (F(0), F(3, 4)), (F(7, 16), F(5, 16)), (F(3, 4), F(0)))
fee = F(1, 125)


def tag(indices):
    return ''.join(names[i] for i in indices)


def mass(indices):
    return sum(p[i] for i in indices)


def average(indices):
    return tuple(sum(p[i]*catalog[i][j] for i in indices)/mass(indices) for j in (0, 1))


def loss(price, indices):
    return sum(p[i]*sum((a-b)**2 for a, b in zip(price, catalog[i]))/8 for i in indices)


def stop(options, indices, special=F(0), role=0):
    quotes = (average(indices),) if options is None else options
    def risk(q):
        atom = F(1, 5)
        probe = sum(p[i]*abs(catalog[i][role]-atom) for i in indices
                    if (catalog[i][role] > atom) != (q[role] > atom))
        return (1-special)*loss(q, indices) + special*probe
    return min((risk(q), q) for q in quotes)


def partitions(indices):
    """Unordered partitions without multiplicity."""
    if not indices:
        yield ()
    else:
        a, tail = indices[0], indices[1:]
        for parts in partitions(tail):
            yield ((a,),) + parts
            for i, block in enumerate(parts):
                yield parts[:i] + ((a,)+block,) + parts[i+1:]


def solve(options, fees, special=F(0), role=0):
    """Cost in original population units. Positive fees remove empty or constant tests."""
    @lru_cache(None)
    def least(indices):
        records = [(stop(options, indices, special, role)[0], tag(indices))]
        for parts in partitions(indices):
            if len(parts) < 2:
                continue
            cost = min((c for k, c in fees.items() if k >= len(parts)), default=None)
            if cost is None:
                continue
            kids = [least(sub) for sub in parts]
            val = mass(indices)*cost + sum(row[0] for row in kids)
            plan = '(' + '|'.join(row[1] for row in kids) + ')'
            records.append((val, plan))
        return min(records)
    return least(worlds)


def dictionary(m):
    """All mixtures of <= m equally weighted template slots, repetitions allowed."""
    quotes = set()
    for k in range(1, m+1):
        for group in product(catalog, repeat=k):
            quotes.add(tuple(sum(axis)/k for axis in zip(*group)))
    return tuple(sorted(quotes))


def check_probes(gamma):
    threshold = gamma*fee
    start = stop(None, (N,Q))[0]
    crossover = (threshold-start)/(p[N]/5-start)
    # Each pair's risk is a line in the frequency of the special offer.
    # Its posterior mean is optimal for both price laws. Verifying the
    # envelope at the knots thus covers intervening frequencies.
    for role, late in ((0, (N,D)), (1, (N,X))):
        end = stop(None, late)[0]
        transition = 1-threshold/end
        print('probe', 'XD'[role], crossover, transition,
              float(crossover), float(transition), average(late))
        assert 0<crossover<F(1,50)<transition<F(3,5)<1
        for freq in (0,crossover,F(1,50),transition,F(3,5),1):
            first=(1-freq)*start+freq*p[N]/5
            final=(1-freq)*end
            minimum=fee+min(threshold,first,final)
            best,plan=solve(None,{3:fee},freq,role)
            assert best==minimum
            for seq in (*combinations(worlds,2), worlds):
                risk=stop(None,seq,freq,role)[0]
                assert risk+(fee if len(seq)==2 else 0)>=minimum
            print('  prob',float(freq),float(minimum),plan)


def main():
    assert mass(worlds)==1 and len(list(partitions(worlds)))==15
    assert average(worlds)==(F(29, 50), F(7, 50))
    assert stop(catalog,worlds)[1]==catalog[X]
    assert average((N, Q))==(F(7, 20), F(1, 4))
    assert stop(catalog,(N,Q))[1]==catalog[Q]
    gamma, pair = min((mass(pair),pair) for pair in combinations(worlds,2))
    assert gamma==F(4,25) and pair==(N,D)
    check_probes(gamma)
    for label,opt in [('averaging',None),('template',catalog),
                      ('2',dictionary(2)),('3',dictionary(3)),('4',dictionary(4))]:
        allcost=stop(opt,worlds)[0]
        rho,pair=min((stop(opt,s)[0],s) for s in combinations(worlds,2))
        assert pair==(N,Q)
        print(label, 'no lesson', float(allcost), 'rho', rho, float(rho),
              'switch', float(rho/gamma), 'reopen under fixed test', float(rho/mass(pair)))
        for c in (F(7,1000),fee,F(9,1000)):
            best,plan=solve(opt,{3:c})
            assert best==min(allcost,c+min(c*gamma,rho))
            print('  fee',float(c), float(best), plan)
        for b in (F(7,1000),F(6,1000),F(4,1000)):
            best,plan=solve(opt,{3:fee,2:b})
            print('  binary',float(b),float(best),plan)
        if opt is None:
            assert rho==F(37,32000)
            assert stop(None,worlds)[0]==F('0.01753125')
            assert solve(None,{2:rho/gamma,3:fee})[0]==fee+rho
            assert solve(None,{2:F('.007'),3:fee})[0]==F('.00912')
            assert solve(None,{2:F('.006'),3:fee})[0]==F('.00856')
            assert solve(None,{2:F('.004'),3:fee})[0]==F('.00592')
            assert loss(average((N,Q)),(N,))/p[N]==F('.023125')
        if opt is catalog:
            assert rho==F(37,25600)
            assert stop(opt,worlds)[0]==F('0.02359375')
        if opt is None or opt is catalog:
            for extra in (F(10,1000),F(9,1000)):
                best,plan=solve(opt,{3:fee,4:extra})
                print('  full',float(extra),float(best),plan)


if __name__=='__main__':
    main()
