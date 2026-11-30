"""Exact public fitting paths and private willingness to pay under three learning rules."""

from fractions import Fraction as F


def two_weights(moves, initial_price=F(-1,5)):
    # Public prediction is w1+w2, private signed premium is w1-w2.
    w1, w2 = initial_price / 2, -initial_price / 2
    record = [(w1 + w2, w1 - w2)]
    for new_target, gain1, gain2 in moves:
        correction = new_target - (w1 + w2)
        w1 += correction * gain1 / (gain1 + gain2)
        w2 += correction * gain2 / (gain1 + gain2)
        record.append((w1 + w2, w1 - w2))
    return record


def square(points, kind, initial_price=F(-1,5)):
    # Public coordinates are x,y. The lower row of the positive fitting matrix
    # sets the displacement of the private coordinate z on every axis-aligned leg.
    z = initial_price
    record = [(points[0], z)]
    for (x, y), (xx, yy) in zip(points, points[1:]):
        assert x == xx or y == yy
        if kind == "level":
            z += y * (xx-x) + x * (yy-y)
        elif kind == "cycle":
            z += x * (yy-y)
        elif kind != "separate":
            raise ValueError(kind)
        record.append(((xx, yy), z))
    return record


if __name__ == "__main__":
    fixed = two_weights([(1, 4, 1), (0, 4, 1)])
    changing = two_weights([(1, 4, 1), (0, 1, 4)])
    print("fixed and changing public gains", fixed, changing)
    assert fixed[-1][1] == F(-1,5) and changing[-1][1] == 1
    loop = [(0,0),(1,0),(1,1),(0,1),(0,0)]
    for mode in ["separate", "level", "cycle"]:
        forward = square(loop, mode)
        reverse = square(loop[::-1], mode)
        print(mode, "forward and reverse prices after public restoration:",
              forward[-1][1], reverse[-1][1])
        if mode == "cycle":
            assert (forward[-1][1], reverse[-1][1]) == (F(4,5), F(-6,5))
        else:
            assert forward[-1][1] == reverse[-1][1] == F(-1,5)
