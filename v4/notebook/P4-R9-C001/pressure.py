"""Choice, value and descent during pressure reversal and after displacement."""
from fractions import Fraction as F
from math import exp
from origins import successors


def phenotype(x, gap, b, leak):
    """Fraction red acts and relative descendant weights of red/blue holders."""
    if gap == 0:
        return x, 1, 1
    favor_red = gap > 0
    stake = abs(gap)
    if stake <= b:  # indifferent holder at equality keeps its own finish
        red_acts = x
        match, mismatch = 1 + stake, 1
    else:
        red_acts = int(favor_red)
        match, mismatch = 1 + stake, 1 + stake - leak*b
    return (red_acts, match, mismatch) if favor_red else (red_acts, mismatch, match)


def follow(start, stake, leak=0, bias=0, length=20):
    x = start
    result = []
    redraw = .02
    for gap in (0, stake, -stake, 0):
        for _ in range(length):
            _, w_red, w_blue = phenotype(x, gap, .2, leak)
            x = successors(x, w_red/w_blue-1, redraw)
            # successors used a fair redraw; tilt only the probability of the fresh preference.
            x += redraw * bias * ((gap>0) - (gap<0)) / 2
        red_acts, _, _ = phenotype(x, gap, .2, leak)
        result.append((x, red_acts))
    return result


def response_spectrum():
    print("Exponential b with mean .2: reward, share of opposing types following reward, weight gap")
    for s in (.02,.1,.2,.4,.8,2):
        tail = exp(-s/.2)
        below_moment = .2 - (.2+s)*tail
        print(s, round(1-tail,6), round(s*tail,6), round(s*tail+.5*below_moment,6))


def main():
    for start in (.1,.9):
        for stake,leak,bias in ((.1,0,0),(.4,0,0),(.4,.5,0),(.4,0,.8)):
            seq = follow(start,stake,leak,bias)
            print("initial red / stake / leak / revision bias",start,stake,leak,bias,
                  "phase ends (red rankings, red actions)",
                  [tuple(round(a,4) for a in pair) for pair in seq])
        ctrl = follow(start,0)
        high = follow(start,.4)
        assert all(abs(a-c)<1e-12 for (a,_),(c,_) in zip(high,ctrl))
        assert high[1][1] == 1 and high[2][1] == 0
        assert follow(start,.1)[1][0] > ctrl[1][0]
    for x in (F(1,10), F(9,10)):
        for e in (F(-2,5), F(-1,10), 0, F(1,10), F(2,5)):
            acts, r, b = phenotype(x,e,F(1,5),F(1,2))
            flip, bflip, rflip = phenotype(1-x,-e,F(1,5),F(1,2))
            assert flip == 1-acts and (r,b) == (rflip,bflip)
    response_spectrum()


if __name__ == "__main__":
    main()
