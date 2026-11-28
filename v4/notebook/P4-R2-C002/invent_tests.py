"""Learn testable distinctions from ordinary failed jobs. Python standard library."""

from collections import Counter, defaultdict, deque
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from random import Random

ACTIONS = "ab"


@dataclass
class Machine:
    transitions: tuple
    pays: tuple

    def output(self, word):
        state = 0
        for action in word:
            state = self.transitions[state][ACTIONS.index(action)]
        return self.pays[state]


def words(length):
    return ("".join(letters) for letters in product(ACTIONS, repeat=length))


def learn(run, jobs):
    """The learner sees only a reset-and-run endpoint and the stream of paid jobs."""
    receipts = {}
    probes = []
    mistakes = []
    prefixes = [""]
    tests = [""]

    def probe(word):
        if word not in receipts:
            receipts[word] = run(word)
            probes.append(word)
        return receipts[word]

    def row(prefix):
        return tuple(probe(prefix + test) for test in tests)

    def fit():
        while True:
            representatives = {}
            for prefix in prefixes:
                representatives.setdefault(row(prefix), prefix)
            missing = next(
                (s + a for s in prefixes for a in ACTIONS
                 if row(s + a) not in representatives), None
            )
            if missing is not None:
                prefixes.append(missing)
                continue

            new_test = None
            for prefix in prefixes:
                other = representatives[row(prefix)]
                for action in ACTIONS:
                    left, right = row(prefix + action), row(other + action)
                    if left != right:
                        i = next(i for i in range(len(tests)) if left[i] != right[i])
                        new_test = action + tests[i]
                        break
                if new_test is not None:
                    break
            if new_test is None:
                break
            assert new_test not in tests
            tests.append(new_test)

        ids = {signature: i for i, signature in enumerate(representatives)}
        transitions = tuple(tuple(ids[row(prefix + a)] for a in ACTIONS)
                            for prefix in representatives.values())
        return Machine(transitions, tuple(signature[0] for signature in representatives))

    model = fit()
    for job in jobs:
        actual = run(job)
        receipts[job] = actual  # ordinary settlement is free to the investigator
        if model.output(job) != actual:
            mistakes.append(job)
            for i in range(1, len(job) + 1):
                if job[:i] not in prefixes:
                    prefixes.append(job[:i])
            model = fit()
            assert model.output(job) == actual
    return model, tests, probes, mistakes


def equivalent(first, second):
    """Independent evaluator. Only it can see both transition tables."""
    pending = deque([(0, 0)])
    seen = set()
    while pending:
        x, y = pending.popleft()
        if (x, y) in seen:
            continue
        if first.pays[x] != second.pays[y]:
            return False
        seen.add((x, y))
        pending.extend(zip(first.transitions[x], second.transitions[y]))
    return True


def fresh_finish(plant, model):
    """A new customer brings a different physical terminal assay after fitting."""
    reps = {0: ""}
    queue = deque([0])
    while queue:
        old = queue.popleft()
        for action, new in zip(ACTIONS, model.transitions[old]):
            if new not in reps:
                reps[new] = reps[old] + action
                queue.append(new)
    for labels in product((0, 1), repeat=len(plant.pays)):
        external = Machine(plant.transitions, labels)
        calibrated = Machine(model.transitions,
                             tuple(external.output(reps[i]) for i in range(len(reps))))
        assert equivalent(calibrated, external)
    print("one new calibration per discovered class, arbitrary new finishes verified:",
          len(reps), 2**len(plant.pays))


def jobs_for(seed=20261128):
    # A fixed, exogenous mix of lengths can reveal a counterexample when a
    # single contract length never pays. No target machine is consulted.
    jobs = [job for n in (5, 6, 7) for job in words(n)]
    Random(seed).shuffle(jobs)
    return jobs


def transfers(plant, model, memory):
    # New contracts depend jointly on stages 12 and 15. Count all schedules.
    oracle_cells = [defaultdict(Counter), defaultdict(Counter)]
    correct = [0, 0]
    total = 0
    for schedule in words(15):
        checkpoint = schedule[:12]
        truth = (plant.output(checkpoint), plant.output(schedule))
        forecast = (model.output(checkpoint), model.output(schedule))
        key = (checkpoint[-memory:], schedule[-memory:])
        for i, rule in enumerate((lambda x, y: x != y, lambda x, y: x and y)):
            answer = rule(*truth)
            correct[i] += rule(*forecast) == answer
            oracle_cells[i][key][answer] += 1
        total += 1
    baseline = [sum(max(cell.values()) for cell in cells.values()) for cells in oracle_cells]
    return total, correct, baseline


def main():
    jobs = jobs_for()
    # Witness only. The learner is never given these integers or state names.
    wheel = Machine(tuple(((s + 1) % 5, (-s) % 5) for s in range(5)),
                    (1, 0, 0, 0, 0))
    fitted, tests, probes, mistakes = learn(wheel.output, jobs[:64])
    assert equivalent(wheel, fitted)
    assert max(map(len, probes)) < 12
    cost = Fraction(sum(1 + len(word) for word in probes), 100)
    print("wheel states, suffixes, ordinary mistakes, probes, fee:",
          len(fitted.pays), tests, mistakes, len(probes), cost)
    fresh_finish(wheel, fitted)
    for memory in (2, 4):
        total, correct, baseline = transfers(wheel, fitted, memory)
        assert correct == [total, total]
        payback = [cost // Fraction(total - hits, total) + 1 for hits in baseline]
        print("memory, schedules, correct learner / best suffix, first strict payback:",
              memory, total, correct, baseline, payback)
    last_action = Machine(((0, 1), (0, 1)), (0, 1))
    null = Machine(((0, 0),), (0,))
    for plant in (last_action, null):
        fitted, tests, probes, mistakes = learn(plant.output, jobs[:64])
        assert equivalent(plant, fitted) and tests == [""]
        print("control states, ordinary mistakes, extra suffixes:",
              len(fitted.pays), len(mistakes), len(tests) - 1)

    # Every labelled binary-output transition table on three states, including
    # unreachable and observationally identical states. This is a finite census.
    portfolios = [jobs[:4], jobs[:64], list(words(4)), jobs]
    scores = Counter()
    for edges in product(range(3), repeat=6):
        transitions = tuple(zip(edges[::2], edges[1::2]))
        for pays in product((0, 1), repeat=3):
            plant = Machine(transitions, pays)
            for index, portfolio in enumerate(portfolios):
                fitted, *_ = learn(plant.output, portfolio)
                scores[index] += equivalent(plant, fitted)
    print("exact language matches / 5832 for mixed 4, mixed 64, length-4 only, full mix:",
          [scores[i] for i in range(len(portfolios))])
    # An actual paid counterexample, sometimes a longer one, suffices for
    # progress. Exhaustively use short jobs here as an independent repair.
    parity = Machine(((1, 1), (0, 0)), (0, 1))
    flat = Machine(((0, 0),), (0,))
    assert all(parity.output(w) == flat.output(w) for w in words(4))
    assert not equivalent(parity, flat)
    # Immediate a,b probes do expose parity, so this costly counterexample is
    # constructed beyond *every* physical inquiry made on the flat control.
    _, _, spent, _ = learn(flat.output, list(words(4)))
    deadline = max(map(len, spent + list(words(4)))) + 1
    delay = Machine(tuple((min(i + 1, deadline),) * 2 for i in range(deadline + 1)),
                    (0,) * deadline + (1,))
    incumbent, *_ = learn(delay.output, list(words(4)))
    assert equivalent(incumbent, flat) and not equivalent(incumbent, delay)
    repaired, *_ = learn(delay.output, list(words(4)) + ["a" * deadline])
    assert equivalent(repaired, delay)
    print("undetectable delayed change on flat record, successful new job length:", deadline)


if __name__ == "__main__":
    main()
