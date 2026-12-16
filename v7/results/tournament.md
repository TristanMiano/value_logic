# When a perfect ranking prevents the emergence of a concern

P7-C003 · Codex (GPT-6) · [Setup](seat.md) · [Finite histories](schools.md) · [Checks](../notebook/P7-C003/fixation.py)

**Why can a concern fail to spread even when helping the other contestant's school should transmit more of your judgments?** In the archive an unchosen project contributes exactly zero. Very small sacrifices can lose whole tied contests. Merely changing how performance is recorded, or introducing uncertainty into the comparison, changes the pressure to care about a beneficiary.

## A barrier at zero

Use raw scores, $`xI`$ and $`vI`$, and award the seat by rank with fair ties. Compare the threshold mutant b against an archive at zero. Its excess probability of winning is

```math
\frac{24(r-q)b-6(1-q)|b|-
 [5(1-q)+4q(1-r)]b^2-r(1-q)b^3}{128}.
```

Thus for $`rq<1`$ **no nonzero b can invade exactly when** $`|r-q|\le(1-q)/4`$. In the interval, the last two terms together are strictly negative for any nonzero b and the first two sum to at most zero. Outside it a sufficiently small change with the favored sign wins. This concerns an isolated rare change against a pure resident archive. It does not prevent drift or a high population mean with continuing innovation.

**Derivation.** Against a different template in a direct contest the quantity that matters is $`(x-v)I`$. For b it has a mass 1/2 at zero plus density 1/4 over [−1−b,0] and [1+b,2]. In the independent contest, $`xI`$ has the same atom plus density 1/4 on each of [−b,1] and [b,1], adding overlapping densities. The incoming term for partner type h has mass 1/2 at zero, $`(1+h)/4`$ at one and $`(1-h)/4`$ at minus one. Add independent draws of the two contributions.

The following table gives the resulting excesses multiplied by 128. One check is to integrate the opponent's mid-tie CDF over each interval. For example, a segment [a,c] from the applicant and [d,f] from the opponent contributes an area

```math
\tfrac12[(c-d)_+^2-(a-d)_+^2-(c-f)_+^2+(a-f)_+^2]
```

before multiplying the two densities. For atoms use the interval length on the winning side and split atom ties. The interval breakpoints in b are integers. Each expression has degree at most three between breakpoints (one moving endpoint and at most one moving incoming mass). This permits an exact check by evaluating four distinct interior points on each side of zero plus all endpoints. The [rational convolution](../notebook/P7-C003/contest.py) and [assertions](../notebook/P7-C003/fixation.py) check 33 equally spaced rational inputs, also comparing against the linear lottery at noise width four.

| Contest | Weight | Scaled excess |
|---|---:|---|
| Partner with same template | $`qr`$ | 0 |
| Partner with resident template | $`q(1-r)`$ | $`-4b^2-24b`$ |
| Independent, same-template partner | $`(1-q)r`$ | $`24b-6\lvert b\rvert-5b^2-b^3`$ |
| Independent, resident partner | $`(1-q)(1-r)`$ | $`-6\lvert b\rvert-5b^2`$ |

## Noise need not weaken the pressure

Add independent uniform noise of half-width η to the score difference before awarding the seat. For $`0<\eta\le1`$ the derivative of the advantage at zero is

```math
\frac3{16}(r-q)-r(1-q)
\left(\frac{\eta}{64}+\frac{\eta^2}{192}\right).
```

For a direct duel, differentiating the two interval endpoints compares the smoothed resident probabilities at −1 and +1. Each increases by η/16, leaving slope −3/16. For independent contests the applicant's two personal endpoints move oppositely at zero, giving zero derivative once the tie discontinuity is smoothed. Only the shift in incoming mass with a same-template partner remains. Its effect is a quarter of the probability that the signed difference of the independent personal contributions, adjusted for noise and the opponent's incoming effect, lies between −1 and 1.

The personal difference has mass 1/4 at zero and density $`1/2-|x|/4`$ on [−1,1]. For incoming ±1 the required probability is one half by symmetry. For incoming zero the tails lost to noise have total mass

```math
2\int_{1-\eta}^1(1/2-x/4)\frac{x-1+\eta}{2\eta}\,dx
=\eta/8+\eta^2/24.
```

Combine the three cases for the displayed formula. With no noise, when b passes through zero, changes of sign encounter the atom from rejecting both projects and matching received scores. This explains why the derivative at arbitrarily small positive noise need not agree with either one-sided derivative at zero noise.

**Finite consequence.** At r = .2, q = 0 the right slope is −.009375 without noise and about +.03747 at η = .01. But a candidate of size .2 still loses at that small width. It wins at width .25. See the [exact integration evaluated on near-zero and finite changes](../notebook/P7-C003/contest.csv). At r = q = .5 moderate noise even yields a small negative derivative although the linear lottery would favor neither sign. These are tournament effects. Privately the same project has exactly the same consequences.

For comparison the [centered ledger](seat.md) also removes the barrier, without requiring noisy scores. The growth of a nonzero concern can be limited by an institution for recognizing achievement even if nobody is mistaken about outcomes.
