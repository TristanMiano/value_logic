"""Price diagnostic invention before the buyer knows which distinctions exist."""

from collections import defaultdict, deque
from fractions import Fraction as F
from itertools import permutations, product
from random import Random

from invent_tests import ACTIONS, Machine, jobs_for, learn, words


def fixed_panels(old_cells, tests, test_masks, outcomes):
    """Enumerate all nonadaptive panels of at most three short tests.

    A bit in a mask stands for one possible physical table under the prior.
    The partitions start with the free ordinary receipts.
    """
    panels = []

    def visit(cells, panel, start, cost):
        hits = 0
        for cell in cells:
            size = cell.bit_count()
            for outcome in outcomes:
                yes = (cell & outcome).bit_count()
                hits += max(yes, size - yes)
        panels.append((hits, cost, panel))
        if len(panel) == 3:
            return
        for i in range(start, len(tests)):
            mask = test_masks[i]
            split = tuple(part for cell in cells for part in (cell & mask, cell & ~mask)
                          if part)
            visit(split, panel + (tests[i],), i + 1, cost + (1 + len(tests[i])))

    visit(old_cells, (), 0, 0)
    assert len(panels) == 576
    return panels


def buy_experiment():
    old_jobs = jobs_for()[:4]
    population = list(words(15))
    future = Random(2047).sample(population, 32)
    fixed = [word for n in range(4) for word in words(n)]
    names = ("ordinary only", "ordinary plus fixed short tests",
             "ordinary plus invented tests", "direct two-stage trials")
    groups = {name: {} for name in names[:3]}
    old_masks = defaultdict(int)
    test_masks = [0] * len(fixed)
    outcome_masks = [0] * len(future)
    costs = defaultdict(int)
    model_hits = 0
    tables = 0

    def file(group, key, labels):
        totals = group.setdefault(key, [0] * (len(labels) + 1))
        for i, bit in enumerate(labels):
            totals[i] += bit
        totals[-1] += 1

    for edges in product(range(3), repeat=6):
        transitions = tuple(zip(edges[::2], edges[1::2]))
        for labels in product((0, 1), repeat=3):
            plant = Machine(transitions, labels)
            ordinary = tuple(plant.output(w) for w in old_jobs)
            fitted, _, probes, _ = learn(plant.output, old_jobs)
            active_key = tuple((w, plant.output(w)) for w in probes)
            results = [plant.output(w[:12]) != plant.output(w) for w in future]
            fixed_results = tuple(plant.output(w) for w in fixed)
            bit = 1 << tables
            old_masks[ordinary] |= bit
            for i, value in enumerate(fixed_results):
                if value:
                    test_masks[i] |= bit
            for i, value in enumerate(results):
                if value:
                    outcome_masks[i] |= bit
            model_hits += sum((fitted.output(w[:12]) != fitted.output(w)) == answer
                              for w, answer in zip(future, results))
            file(groups[names[0]], ordinary, results)
            file(groups[names[1]], (ordinary, fixed_results), results)
            file(groups[names[2]], (ordinary, active_key), results)
            costs[names[1]] += sum(1 + len(w) for w in fixed)
            costs[names[2]] += sum(1 + len(w) for w in probes)
            tables += 1
    direct_cost = F(sum(1 + len(s) for s in {s for w in future for s in (w[:12], w)}), 100)
    metrics = {}
    for name, group in groups.items():
        hits = sum(sum(max(n, totals[-1] - n) for n in totals[:-1])
                   for totals in group.values())
        metrics[name] = (F(hits, tables*len(future)), F(costs[name], 100*tables))
    metrics[names[3]] = (F(1), direct_cost)
    metrics["use fitted judge directly"] = (F(model_hits, tables*len(future)), metrics[names[2]][1])
    for name, (accuracy, cost) in metrics.items():
        delta = accuracy - metrics[names[0]][0]
        payback = cost // delta + 1 if delta > 0 else None
        print(name, "accuracy, cost, first strictly profitable batch over ordinary:",
              f"{float(accuracy):.6f} {float(cost):.6f}", payback, "exact:", accuracy, cost)
    previous = None
    for n in range(1, 1001):
        net = {name: n * acc - cost for name, (acc, cost) in metrics.items()
               if name in names}
        best = max(net, key=net.get)
        if best != previous:
            print("first batch preferring", best, n)
            previous = best
    assert metrics[names[2]][0] == metrics["use fitted judge directly"][0]
    panels = fixed_panels(old_masks.values(), fixed, test_masks, outcome_masks)
    by_fee = {}
    for hits, cents, panel in panels:
        if cents not in by_fee or hits > by_fee[cents][0]:
            by_fee[cents] = (hits, cents, panel)
    for n in (1, 2, 4, 6, 7, 50):
        def net(entry):
            hits, cents, _ = entry
            return n * F(hits, tables * len(future)) - F(cents, 100)
        best = max(panels, key=net)
        hits, cents, panel = best
        print("optimized short panel, batch, tests, accuracy, fee, net advantage over adaptive:",
              n, panel, f"{hits/(tables*len(future)):.6f}", F(cents, 100),
              f"{float(net(best) - (n*metrics[names[2]][0] - metrics[names[2]][1])):.6f}")
    options = {k: v for k, v in metrics.items() if k in names}
    options.update({panel: (F(hits, tables * len(future)), F(cents, 100))
                    for hits, cents, panel in by_fee.values()})
    previous = None
    for n in range(1, 1001):
        best = max(options, key=lambda k: n*options[k][0] - options[k][1])
        if best != previous:
            print("including optimized panels, first batch preferring", best, n)
            previous = best
    sites = 8
    fee = F(1, 8)
    advance_gains = [F(k, 2*sites) - k*fee for k in range(sites + 1)]
    assert max(advance_gains) == 0 and F(1, 2) - fee == F(3, 8)


def split_on_failure():
    wheel = Machine(tuple(((s + 1) % 5, -s % 5) for s in range(5)), (1, 0, 0, 0, 0))
    old_model, _, _, _ = learn(wheel.output, [])
    job = next(w for w in jobs_for() if old_model.output(w) != wheel.output(w))
    reps = {0: ""}
    queue = deque([0])
    while queue:
        state = queue.popleft()
        for a, destination in zip(ACTIONS, old_model.transitions[state]):
            if destination not in reps:
                reps[destination] = reps[state] + a
                queue.append(destination)
    path = [0]
    for a in job:
        path.append(old_model.transitions[path[-1]][ACTIONS.index(a)])
    experiments = [reps[q] + job[i:] for i, q in enumerate(path)]
    lo, hi = 0, len(job)
    left = wheel.output(job)
    assert left != wheel.output(experiments[hi])
    count = 0
    while hi - lo > 1:
        mid = (lo + hi) // 2
        count += 1
        if wheel.output(experiments[mid]) == left:
            lo = mid
        else:
            hi = mid
    h1, h2, suffix = reps[path[lo]] + job[lo], reps[path[hi]], job[hi:]
    assert old_model.output(h1) == old_model.output(h2)
    assert wheel.output(h1) == wheel.output(h2)
    assert wheel.output(h1 + suffix) != wheel.output(h2 + suffix)
    assert count <= (len(job) - 1).bit_length()
    print("ordinary failure, tied histories, generated continuation, interior probes:",
          (job, h1, h2, suffix, count))


def interchangeable_parts():
    # Old intact assemblies 000 and 111 disagree. Make previously unobserved
    # hybrids by exchanging parts in any order. Outcomes need not be monotone.
    counts = [0, 0, 0]
    for rule in product((0, 1), repeat=8):
        if rule[0] == rule[7]:
            continue
        for order in permutations((1, 2, 4)):
            path = (0, order[0], order[0] + order[1], 7)
            lo, hi = 0, 3
            while hi - lo > 1:
                mid = (lo + hi) // 2
                if rule[path[mid]] == rule[path[lo]]:
                    lo = mid
                else:
                    hi = mid
            slot = path[hi] ^ path[lo]
            direction = rule[path[hi]] - rule[path[lo]]
            assert slot in order and abs(direction) == 1
            effects = [rule[base | slot] - rule[base] for base in range(8)
                       if not base & slot]
            counts[0] += 1
            counts[1] += all(effect == direction for effect in effects)
            counts[2] += -direction in effects
    print("hybrid witnesses, transport unchanged everywhere, reverse somewhere:", counts)
    assert counts[0] == 768


if __name__ == "__main__":
    split_on_failure()
    interchangeable_parts()
    buy_experiment()
