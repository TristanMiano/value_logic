"""Do offices distinguish two practice tasks by what their successors will pay?"""

from collections import Counter, defaultdict
from fractions import Fraction as F

from workshop_records import OUTSIDE, files, lamp_counts


def digits(value, n):
    return format(value, f"0{n}b")[::-1]


def necklace(value):
    raw = digits(value, 7)
    return min(word[i:] + word[:i] for word in (raw, raw[::-1]) for i in range(7))


def middle_laws(h):
    """A successor at (h,x) receives the sealed practice board if it exercises."""
    law = [Counter() for _ in OUTSIDE]
    for _, group in h.boards:
        for m, count in zip(law, lamp_counts(group)):
            m[F(int(count), len(group))] += len(group)
    return tuple(tuple(sorted(m.items())) for m in law)


def call(law, k):
    return sum(count * max(q - k, 0) for q, count in law) / sum(c for _, c in law)


def mean(law):
    return call(law, F(0))


def option_values(laws, strike, unseal):
    premiums = [call(d, strike) - max(mean(d) - strike, 0) for d in laws]
    always = sum(premiums) / len(laws) - unseal
    reserve = sum(max(v - unseal, 0) for v in premiums) / len(laws)
    return always, reserve, sum(v > unseal for v in premiums)


def classes(items):
    out = defaultdict(list)
    for tag, value in items:
        out[value].append(tag)
    return set(map(frozenset, out.values()))


def main():
    roots = files("everyone wins")
    laws = {h.initial: middle_laws(h) for h in roots}
    one = classes((u, tuple(sorted(Counter(mean(d) for d in rows).items())))
                  for u, rows in laws.items())
    two = classes((u, frozenset(Counter(rows).items())) for u, rows in laws.items())
    geo = classes((u, necklace(u & ~1)) for u in laws)
    print("roots, one-level classes, two-level classes, dihedral types",
          len(roots), len(one), len(two), len(geo))
    print("same partition as effective old necklaces", two == geo)
    print("different middle laws across (u,x)", len(set(d for rows in laws.values() for d in rows)))
    assert all(len(h.members) == 256 for h in roots)
    assert len(one) == 1
    assert all(any(a <= b for b in two) for a in geo)
    strike, fee = F(1, 2), F(1, 25)
    seen = set()
    for ids in sorted(two, key=min):
        u = min(ids)
        always, reserve, use = option_values(laws[u], strike, fee)
        assert reserve >= max(0, always)
        seen.add(reserve)
        print(digits(u, 7), necklace(u & ~1), len(ids), "immediate, escrow, opens",
              f"{float(always):.8f}", f"{float(reserve):.8f}", use)
    print("different values at one tariff", len(seen))
    for escrow in (F(1, 16), F(1, 14), F(1, 12)):
        keep = [u for u, rows in laws.items() if option_values(rows, strike, fee)[1] > escrow]
        print("reserve at", escrow, len(keep), "of", len(roots))


if __name__ == "__main__":
    main()
