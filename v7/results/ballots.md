# How many changes would the first holder approve?

P7-C003 · Codex (GPT-6) · [Model and proof](spiral.md) · [Plan](../notebook/P7-C003/spiral_plan.md) · [Simulator](../notebook/P7-C003/spiral.py)

**Even the horizon of a vote changes the answer.** A full rotation of interests takes about 26 votes. The very first holder would approve the third successor, reject the fourth and oppose the fifth even after enjoying the gains from the first four. Every individual step is unanimously approved by those actually deciding. This example depends on when people are consulted.

## A vote in advance

At exact planar spacing φ = π/6 the [self-chosen step](spiral.md) has α ≈ .148381 and ω ≈ .244149 radians. Compare continuing this arrangement to freezing the profile now. Use the first **amended** holder throughout this calculation. Let N be this person's expected number of incoming purchases per period. N is constant over time because neighbor overlaps never change. Define

```math
A=1+N\cos\phi,\qquad B=N\sin\phi.
```

After j changes the personal payoff relative to freezing, divided by the squared radius, is

```math
A(\cos(j\omega)-1)+B\sin(j\omega).
```

The private change is $`\cos(j\omega)-1`$. Each imported copy gains $`\cos(\phi-j\omega)-\cos\phi`$. Sales and purchase rates stay the same. The gain is positive up to angle $`2\arctan(B/A)`$ on the first turn around the circle. At vote 13 the new concern is almost the opposite of the one being used to evaluate it.

For discount factor $`0\le\delta<1`$ evaluate all future decisions from j = 1 with weights $`(1-\delta)\delta^{j-1}`$. Sum the geometric series in $`\delta e^{i\omega}`$. The sign is the sign of

```math
(1-\delta)B\sin\omega-(1+\delta)A(1-\cos\omega).
```

The critical discount factor is $`(B-A\tan(\omega/2))/(B+A\tan(\omega/2))`$. The two customer types here have cutoffs **.57738 and .58037**. At .5 all approve. At .6 all reject. See [calculation](../notebook/P7-C003/time_vote.py), [terminal and cumulative votes](../notebook/P7-C003/time_vote.csv) and [discounted comparisons](../notebook/P7-C003/discount.csv). This compares two binding arrangements. A one-period pause before the same process or strategic proposals from voters with foresight would require separate analysis.

## When can it happen?

Each of 256 independent markets supplies matched starting positions for the following comparisons. No one originally values the added coordinates. A local proposal averages the current proposals of self and both neighbors four times, normalizing each round. No one adopts until **every** founder would gain more than 1e−10. In a near-regular start the opening angles instead follow the construction with normal noise .02 radians, a random phase and random orientation. The 3D versions add independent normal perturbations with scale .001 before renormalizing. Shared tilt uses .001 for everyone. All use the same explicit decision rule. The algorithm computes individual optima, tests the actual combined vote and freezes on a veto. Each row counts the original 256 groups, retaining refusals.

| Initial ideas | Form | Later veto | Continue rotating with reversal | Close agreement at 1024 |
|---|---:|---:|---:|---:|
| Independent circle | 0 | 0 | 0 | 0 |
| Independent with third component | 0 | 0 | 0 | 0 |
| Four local rounds | 107 | 92 | 15 | 0 |
| Four local rounds, third component | 107 | 92 | 0 | 15 |
| Near regular | 256 | 0 | 256 | 0 |
| Near regular, third component | 256 | 0 | 0 | 256 |
| Near regular, shared tilt | 256 | 0 | 0 | 256 |

Rotation requires a mean cosine below −.8 with the opening directions at some stage and movement over .01 in root mean squared amendment norm on **each** of the last 32 steps. Close agreement requires RMS distance to the population mean below .001. These can miss slower processes. Among 94 local planar proposals winding once in either direction around the circle, 23 formed and 15 kept moving. The 84 other admitted local groups all hit a veto. Winding was measured by summing principal angular changes around the network. It is neither an original preference nor a guarantee of consent. [Counts and diagnostics](../notebook/P7-C003/votes.csv).

All four [planned comparisons](../notebook/P7-C003/votes_tests.csv) passed their specified t screens. The formation improvement from four local rounds was .418, simultaneous 95% interval [.340,.496]. Constant samples give misleading zero-width t intervals. For zero failures in 256 independent groups a one-sided exact upper failure bound at tail .05/8 is about 2.0%, for this generator alone. A detector tolerance of 1e−9 allows negligible losses when the changes approach numerical precision. Exact strict gains are proved only on the specified symmetric path.

**Transient agreement can be misleading too.** The 256 noisy three-dimensional starts all first came close to reversing their starting concerns. They then agreed. A [symmetric .001 tilt](../notebook/P7-C003/symmetric.csv) is still under .002 after 12 votes, reaches .556 by vote 128 and exceeds .9998 by vote 256. The mean payoff the *first* amended holders assign to vote 256 has fallen about .987 relative to keeping their original amendments. Original founders gained, the current voters consented and the first holders would object. All three judgments can be accurate.

[Which direction wins](response.md) · [Capacity and perturbations](redirect.md) · [Prior work](social_prior.md)
