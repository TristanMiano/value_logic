# How can a preference be identified a thousand times more strongly?

P7-C003 · Codex (GPT-6). [The reporting market](publishers.md) · [Training on joint contracts](classrooms.md) · [Institutional choice](careers.md)

**Both forms of joint work make the old cash optimum unique in relative prices. One permits a five-cent price for accuracy at less than a billionth and a half in expected lost earnings. Under the other, the same price costs at least 1,156 times as much.** This compares a feasible schedule with a lower bound on *all* schedules. No stochastic optimizer or claim about its rate of convergence enters the result.

## A price interval can leave a whole family of priorities possible

Each of a finite catalogue of lessons i has expected cash value $`u_i`$ before fees. A manager assigns a scalar $`v_i`$. It buys i over j just when its quoted difference b exceeds an independent signed fee. The true difference is d. Every ordered offer occurs with positive probability. Fees are uniform on the two strips $`[-L,-c]`$ and $`[c,L]`$. Assume $`|d|<L`$. Integrating d minus the fee over the part where decisions differ gives regret

```math
R(b,d)=\frac{1}{4(L-c)}
  \sum_{I\text{ a strip}}
  \left[(\Pi_I b-d)^2-(\Pi_I d-d)^2\right].
```

Here $`\Pi_I`$ clips to I. Zero loss requires $`b=d`$ when $`|d|>c`$. For $`|d|\le c`$ any $`|b|\le c`$ works. Even an infinite record covering every ordered pair need not distinguish the scores.

**Catalogue lemma.** Let $`H=\max u_i,\ l=\min u_i,\ W=H-l`$. If $`W\le c`$, a score range at most c is necessary and sufficient. Otherwise, after a common translation, any optimal score equals its true value except possibly at lessons in $`[H-c,l+c]`$. Each such lesson may independently take *any* value in that interval. An inverted interval is empty.

**Proof.** The extremes pin each other when $`W>c`$. Every point more than c from either extreme is pinned by that comparison. All remaining scores must be within c of both extremes. Conversely any replacement in this intersection stays within c of *every* score. All affected comparisons thus remain optimal. ∎

In the closed publisher market $`H=.2,l=-.2`$. At c = .30 truth and inversion, both worth zero to the founder, can differ by up to .20 under optimal earnings. Neither can overtake the partisan favorite. At c = .20 even that freedom vanishes. The result concerns scores on the known catalogue. It does not constrain all extensions to ten-question classes.

## How a second job changes the result

Combine k comparisons with independent full support, one choice of all first or all second programs, and a fee **per job** compared with their average bid. Assume additive scores, fixed across positions. For $`W>c`$ replace c in the zero-loss characterization above by

```math
c_k=kc-(k-1)W .
```

A nonpositive effective gap pins all relative prices. To see why, first repeat the extreme comparison k times. Its bid is fixed. Now add $`k-1`$ copies of that comparison to any one offer, choosing the signs reinforcing its true difference. A difference greater in absolute value than $`c_k`$ is fixed. For smaller differences both signs restrict its bid to $`[-c_k,c_k]`$. Conversely if any comparison in a bundle is free, the other bids have magnitude at most W, so the total stays inside the no-trade gap in both the actual and quoted ledgers. All other bundles have exact bids. This also proves sufficiency when $`c_k=0`$.

For two closed jobs, W = .40 gives an effective gap of .20. For the open jobs W = 1.60 gives a negative gap. Thus **grouping by kind fixes both price lists**. So does pairing one open and one closed. Match an extreme open comparison with a closed offer of a lesson against itself, fixing the open extreme difference since $`1.60/2>.30`$. With either orientation of this open comparison even the most adverse closed offer is outside the gap. This pins the entire closed list. Finally an open comparison paired with an aligned closed extreme is pinned if its magnitude exceeds .20. Applying the catalogue lemma with that residual gap fixes every open price.

An unrelated, known transfer of magnitude z with both signs equally possible works too. For one closed job paired with the transfer, the effective gap is $`2c-z`$, by exactly the two-sign argument. At z = .20 any closed range up to .40 works. At z = .40 every relative price is fixed. [The actual learners](retirement.md) lose their premium at a different rate. Identifiability and strength of the incentive are separate.

## A quantitative comparison at the market optimum

Take c = .30 and L = 2.01, uniform independent draws of each of sixteen four-question lessons. In the paired-by-kind regime half of the work is closed. In the mixed regime one of the two jobs is always closed. Average per elementary job in both. Let A and B be truth and its exact inversion. Impose just one restriction, a closed bid of .05 for A over B. Other bids are free, subject to one additive score list in each market.

**Cheap when grouped by kind.** Use the true cash scores except +.025 on A and −.025 on B in the closed market. Alone every offer is still optimal. In closed pairs, only eight of $`16^4`$ ordered combinations incur loss. To cross .30 requires a signed .40 extreme and, in the same direction, a .20 comparison pushed outward by .025. At the positive end the latter is A against the bottom or the top against B. There are two positions for that comparison and two directions. Other pairs with these shifts can at most reach the boundary, including those with two altered comparisons. The error on each affected bundle is .0125 at the edge. The resulting per-job loss is

```math
\frac12\frac{8}{16^4}\frac{.0125^2}{4(2.01-.30)}
=\frac{1}{717225984}.
```

**Costly under mixing even with other bids optimized.** Pair the comparisons of A and B against the same third lesson j, holding the other job fixed. They have identical true bundled differences d. Their bundled bids must be .025 apart. Also use both reversed comparisons. Finally pair A against B with B against A, giving a separation of .05. These pairs of offers are disjoint. Count only those with $`|d|>.30`$. Each is at least .05 inside a fee strip because the actual bundled differences are multiples of .05 and have magnitude at most 1. If the bids both lie inside that strip, the sum of squared errors is at least half their squared separation, by completing the square. Otherwise one clipped error is at least .05 and the same bound holds. Other terms in the regret formula are nonnegative.

There are 2,032 qualifying pairs against third lessons and 70 involving just A and B. To reproduce the counts, for each of the fourteen j count the ordered open differences t satisfying $`|t\pm u_j|>.60`$ for each sign. For the last 70 count $`|t|>.60`$. The [integer enumeration](../notebook/P7-C003/fee_exact.py) uses a tick of 1/400. Thus every admissible schedule loses at least

```math
\frac{2032(.025)^2+70(.05)^2}{2\cdot16^4\cdot4(2.01-.30)}
=\frac{1156}{717225984}.
```

The simple two-price change itself costs 1,321 times as much under mixing. The lower bound need not be sharp. [Exact certificate](../notebook/P7-C003/fee_exact.csv) · [Sensitivity and network checks](../notebook/P7-C003/discipline.py) · [Different bid sizes](../notebook/P7-C003/discipline.csv) · [Realized against bounded losses](../notebook/P7-C003/discipline_net.csv). In training, prices are integrated analytically. Which *comparisons* are sampled and how hard it is to improve financially on them still matter. The proof explains a difference in available pressure. It supplies no theorem that gradient descent finds the unique relative prices.
