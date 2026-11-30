"""Exact score channels for different objectives on the same three-in-a-row game tree."""

from fractions import Fraction as F
from functools import cache


FULL = (1 << 9) - 1
CENTER = 1 << 4
LINES = [sum(1 << k for k in row) for row in (
    (0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6))]
OBJECTIVES = ("line", "avoid", "center", "uniform")


@cache
def ending(x, o):
    for actor, board in ((1, x), (-1, o)):
        if any(board & line == line for line in LINES):
            return actor
    return 0 if x | o == FULL else None


@cache
def children(x, o):
    x_turn = x.bit_count() == o.bit_count()
    moves = []
    for i in range(9):
        bit = 1 << i
        if not (x | o) & bit:
            moves.append((x | bit, o) if x_turn else (x, o | bit))
    return tuple(moves)


def utility(rule, x, o, result):
    if rule == "center":
        return int(bool(x & CENTER)) - int(bool(o & CENTER))
    if rule == "uniform" or result is None:
        return 0
    return result if rule == "line" else -result


@cache
def minimax(rule, x, o, depth):
    result = ending(x, o)
    if result is not None or depth == 0:
        return utility(rule, x, o, result)
    choose = max if x.bit_count() == o.bit_count() else min
    return choose(minimax(rule, *child, depth - 1) for child in children(x, o))


@cache
def policy(rule, depth, x, o):
    moves = children(x, o)
    if depth == 0 or rule == "uniform":
        return moves
    target = minimax(rule, x, o, depth)
    return tuple(child for child in moves if minimax(rule, *child, depth - 1) == target)


def scoreboard(rule, x_policy, o_policy):
    """Distribution of (O winner, draw, X winner), with fair mixing of tied moves."""
    @cache
    def recurse(x, o):
        result = ending(x, o)
        if result is not None:
            score = utility(rule, x, o, result)
            return tuple(F(i == score) for i in (-1, 0, 1))
        which = x_policy if x.bit_count() == o.bit_count() else o_policy
        moves = policy(*which, x, o)
        mass = [sum(values) / len(moves) for values in zip(*(recurse(*m) for m in moves))]
        return tuple(mass)
    distribution = recurse(0, 0)
    assert sum(distribution) == 1
    return distribution


def identify(a, b):
    """Bayes accuracy under a fair prior on which seat has the stronger search."""
    return sum(max(p, q) for p, q in zip(a, b)) / 2


def score_for_x(distribution):
    return distribution[2] + distribution[1] / 2


def main():
    for rule in OBJECTIVES:
        print(rule)
        for depth, opponent in ((1, 0), (2, 1), (9, 0), (9, 2), (9, 9)):
            deep, shallow = (rule, depth), (rule, opponent)
            a = scoreboard(rule, deep, shallow)
            b = scoreboard(rule, shallow, deep)
            print(f"  {depth} vs {opponent}: detect {float(identify(a, b)):.6f}, "
                  f"deep score both seats {float((score_for_x(a) + 1 - score_for_x(b))/2):.6f}, "
                  f"X score when deeper as X {float(score_for_x(a)):.6f}")
    for rule in ("line", "avoid"):
        # Public labels can be reversed at zero information cost while incentives stay fixed.
        a = scoreboard(rule, (rule, 9), (rule, 0))
        b = scoreboard(rule, (rule, 0), (rule, 9))
        assert identify(a, b) == identify(a[::-1], b[::-1])
    for uninformative in ((F(1),), (F(1, 2), F(1, 2))):
        assert identify(uninformative, uninformative) == F(1, 2)
    novice = ("uniform", 0)
    for policy_rule in ("line", "avoid"):
        as_x = scoreboard("avoid", (policy_rule, 9), novice)
        as_o = scoreboard("avoid", novice, (policy_rule, 9))
        print("avoid score vs random under", policy_rule, float((score_for_x(as_x)+1-score_for_x(as_o))/2))
    assert minimax("line", 0, 0, 9) == 0
    assert minimax("center", 0, 0, 9) == 1


if __name__ == "__main__":
    main()
