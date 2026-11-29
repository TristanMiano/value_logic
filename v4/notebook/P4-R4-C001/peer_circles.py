"""Locate external evidence for simultaneous majority judgments on finite directed graphs."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from statistics import mean
from social_data import panel


def bit_indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit


class Circle:
    def __init__(self, peers):
        self.n = len(peers)
        self.all = (1 << self.n)-1
        self.peer = []
        self.popularity = [0]*self.n
        for i, row in enumerate(peers):
            for j in row:
                self.popularity[j] += 1
            # The judge's own last vote resolves ties, including a lack of peers.
            votes = tuple(row) if len(row)%2 else tuple(row)+(i,)
            self.peer.append(sum(1<<j for j in votes))
        self.quota = [row.bit_count()//2+1 for row in self.peer]
        self.image = [sum(1<<i for i,(row,k) in enumerate(zip(self.peer,self.quota))
                          if (mask & row).bit_count() >= k) for mask in range(self.all+1)]
        self.closure = [self.all]*(self.all+1)
        for mask in range(self.all,-1,-1):
            enlarged = mask | self.image[mask]
            self.closure[mask] = mask if enlarged == mask else self.closure[enlarged]

    def forced(self, positive, negative):
        """Least solution with plus pins; complement the dual least solution for the upper bound."""
        def advance(start, stop):
            active = start
            while True:
                new = active | (self.image[active] & ~stop)
                if new == active:
                    return active
                active = new
        return advance(positive,negative), advance(negative,positive)

    def minimum_sets(self):
        sufficient = [mask for mask, closed in enumerate(self.closure) if closed==self.all]
        size = min(s.bit_count() for s in sufficient)
        return [s for s in sufficient if s.bit_count()==size]

    def feedback_set_size(self):
        acyclic = [True] + [False]*self.all
        for mask in range(1,self.all+1):
            acyclic[mask] = any(mask & self.peer[i] == 0 and acyclic[mask ^ (1<<i)]
                                for i in bit_indices(mask))
        return self.n-max(mask.bit_count() for mask in range(self.all+1) if acyclic[mask])

    def mean_random(self):
        failures = Counter(s.bit_count() for s,r in enumerate(self.closure) if r!=self.all)
        return sum(Q(failures[k],comb(self.n,k)) for k in range(self.n))

    def mean_popular(self):
        # After the completed popularity levels, each size-k subset of a tied block is equally likely.
        certain = 0
        total = Q(0)
        for score in sorted(set(self.popularity),reverse=True):
            group = [i for i,v in enumerate(self.popularity) if v==score]
            for k in range(len(group)):
                subsets = combinations(group,k)
                unfinished = sum(self.closure[certain | sum(1<<i for i in part)]!=self.all for part in subsets)
                total += Q(unfinished,comb(len(group),k))
            certain |= sum(1<<i for i in group)
        return total

    def independent_anchors(self, candidates):
        """Node fractions forced right and wrong, averaged over all minimum placements, accuracy 3/4."""
        size = candidates[0].bit_count()
        right = wrong = 0
        for mask in candidates:
            positive = mask
            while True:
                negative = mask ^ positive
                for_right, for_wrong = self.forced(positive,negative)
                weight = 3**positive.bit_count()
                right += weight*for_right.bit_count()
                wrong += weight*for_wrong.bit_count()
                if positive==0:
                    break
                positive = (positive-1) & mask
        denominator = len(candidates)*self.n*4**size
        return Q(right,denominator), Q(wrong,denominator)


def check_small():
    n = 3
    options = [[part for k in range(n) for part in combinations([j for j in range(n) if j!=i],k)]
               for i in range(n)]
    checks = 0
    for peers in product(*options):
        graph = Circle(peers)
        for pins in product((-1,0,1),repeat=n):
            positive = sum(1<<i for i,val in enumerate(pins) if val==1)
            negative = sum(1<<i for i,val in enumerate(pins) if val==0)
            free = graph.all ^ (positive | negative)
            fixed = [x for x in range(graph.all+1) if x == (positive | (graph.image[x]&free))]
            plus,minus = graph.forced(positive,negative)
            assert fixed and plus==min(fixed) and graph.all^minus==max(fixed)
            assert all(plus & x == plus and not minus & x for x in fixed)
            if not negative:
                assert graph.closure[positive] == plus
            checks += 1
    print("pin patterns versus exhaustive fixed points",checks)


def main():
    check_small()
    metrics = defaultdict(list)
    optimal_sizes = defaultdict(Counter)
    for (condition, _), rounds in panel().items():
        for number in (1,10,20):
            graph = Circle(rounds[number-1].peers)
            sets = graph.minimum_sets()
            size = sets[0].bit_count()
            fvs = graph.feedback_set_size()
            popular,random = graph.mean_popular(), graph.mean_random()
            assert size<=fvs and size<=popular and size<=random
            right,wrong = graph.independent_anchors(sets)
            entry = (size, float(popular),float(random),fvs,float(right),float(wrong),float(1-right-wrong))
            for group in (condition,"all"):
                metrics[group,number].append(entry)
                optimal_sizes[group,number][size] += 1
    for key, entries in sorted(metrics.items()):
        print(key, len(entries), *(round(mean(vals),5) for vals in zip(*entries)),
              "minimum-size counts",dict(sorted(optimal_sizes[key].items())))


if __name__ == "__main__":
    main()
