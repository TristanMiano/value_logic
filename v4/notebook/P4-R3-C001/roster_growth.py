"""Which centered finite records can a balanced lottery promise through growth?"""
from fractions import Fraction as F
from math import comb

from roster_extension import adjacent_solution, counts, mix, tv


def center(M, t):
    low = counts(M, M//2, t)
    return mix(low,counts(M, M//2+1,t),F(1,2)) if M%2 else low


def coin(t):
    return [F(comb(t,j),2**t) for j in range(t+1)]


def main():
    tested = 0
    for m in range(2,17,2):
        for t in range(1,m+1):
            target = counts(m,m//2,t)
            for M in range(m+1,m+10,2):
                c = center(M,t)
                assert c==center(M+1,t)
                if t>1:
                    assert tv(target,c)==adjacent_solution(m,m//2,t,M)[-1][0]
                # The indicator of the central winning region is a dual
                # certificate against every larger-population total.
                region = [j for j,(u,v) in enumerate(zip(target,c)) if u>v]
                peak = sum(c[j] for j in region)
                for h in range(M+1):
                    law = counts(M,h,t)
                    assert sum(law[j] for j in region)<=peak
                tested += 1
    print("paired-size and central interval certificates checked",tested)
    for t in (2,10,20):
        target = counts(20,10,t)
        print("panel",t,"M=20,21,22,23,24,40,100,infty",
              *[f"{float(tv(target,center(M,t))):.7f}" for M in (20,21,22,23,24,40,100)],
              f"{float(tv(target,coin(t))):.7f}")
    for l in range(1,30):
        old_counts = counts(2*l+2,l+1,2*l)
        assert sum(abs(j-l)*p for j,p in enumerate(old_counts)) == F(l,2*l+1)
        assert 1-old_counts[l] == F(l,2*l+1)


if __name__ == "__main__":
    main()
