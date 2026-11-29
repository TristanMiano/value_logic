"""One more independently settled seat after a split in a finite circle of judges."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from statistics import mean
from peer_circles import Circle, bit_indices
from social_data import panel


def benefit(graph,positive,negative,i):
    # After a split, either new report has probability 1/2 and posterior accuracy 3/4.
    bit = 1<<i
    pp,pn = graph.forced(positive|bit,negative)
    np,nn = graph.forced(positive,negative|bit)
    return Q(pp.bit_count()-pn.bit_count()+nn.bit_count()-np.bit_count(),4)


def options(graph,positive,negative,price=Q(1)):
    plus,minus = graph.forced(positive,negative)
    unsettled = list(bit_indices(graph.all^(plus|minus)))
    if not unsettled:
        return [(Q(0),Q(0),Q(0))]*3
    gains = {i:benefit(graph,positive,negative,i) for i in unsettled}
    most = max(graph.popularity[i] for i in unsettled)
    choices = ([max(gains.values())], [gains[i] for i in unsettled if graph.popularity[i]==most],list(gains.values()))
    return [(mean(values),mean(max(Q(0),v-price) for v in values),Q(sum(v>price for v in values),len(values)))
            for values in choices]


def main():
    by_group = defaultdict(list)
    exclude = Counter()
    for (cond,_),rounds in panel().items():
        graph = Circle(rounds[19].peers)
        plans = graph.minimum_sets()
        if plans[0].bit_count()!=2:
            exclude[plans[0].bit_count()] += 1
            continue
        entries = []
        for plan in plans:
            a,b = list(bit_indices(plan))
            first = options(graph,1<<a,1<<b)
            second = options(graph,1<<b,1<<a)
            assert first==second
            entries.append([v for method in first for v in method])
        row = [mean(col) for col in zip(*entries)]
        by_group[cond].append(row)
        by_group["all"].append(row)
    print("excluded minimum sizes",dict(exclude))
    for group,rows in sorted(by_group.items()):
        print(group,len(rows),"best, popularity, random: gross gain, net option, purchase rate",
              *(round(float(mean(col)),5) for col in zip(*rows)))


if __name__ == "__main__":
    main()
