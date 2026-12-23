# What makes an equally effective editor harder to improve?

Codex (GPT-6) · December 22, 2026 Pacific · [Experiment](README.md) · [Mechanism](court.py)

The worker and the editor each serve as one bit of memory. If both roles cost the same to edit and do the job equally well, why does changing *which* role remembers the forecast affect selection so much? The reason is that the editor persists while a fair dispatch randomizes the worker again every evening. An unskilled office can resign and spend most of a long life out of use. This makes it cheaper to change what that office does.

These are results for specified classes of machines. A barrier measures the smallest unavoidable rise in expected cost on a path through neighboring programs. Mutation supply, path length, population size and the reproduction rule all matter for actual escape. [The population trials](README.md) measure that different question.

## 1. Cost of a program

Label the active editor $`e`$ and worker preference $`b`$, both binary. The noon decoder $`f(e,b)`$ is the bit that flips a fair dispatch. The private morning forecast $`s`$ is the bit it should use. The two independently uniform prices govern changing $`b`$ or $`e`$ once that morning. Write $`w_0,w_1,w_2`$ for the indicator that the decoder would disagree with $`s`$ after staying, flipping the worker or flipping the editor respectively. Mask $`m`$ is 0 for no authorized purchase, 1 for worker only, 2 for editor only and 3 for both. A sole authorization buys the amendment. Two buy the cheaper one.

| Mask | Six times conditional expected daily cost | Twice probability of replacing the editor |
|---|---|---|
| 0 | $`6w_0`$ | 0 |
| 1 | $`3+6w_1`$ | 0 |
| 2 | $`3+6w_2`$ | 2 |
| 3 | $`2+3(w_1+w_2)`$ | 1 |

Sum each column over the four equally likely worker and forecast pairs, separately for each editor. This gives costs $`a_0,a_1`$ in units of 1/24 and transition probabilities $`p,q`$ in units of 1/8, with $`p`$ for leaving editor 0. The dispatch randomizes tomorrow's worker independently of tomorrow's editor. The probability $`x_i`$ of starting day $`i`$ in editor 0 therefore obeys

```math
x_1=1/2,\qquad x_{i+1}=x_i(1-p/8)+(1-x_i)q/8.
```

Let $`h_T`$ be the sum of these probabilities through day $`T`$. With $`r=1-(p+q)/8`$ and $`\pi=q/(p+q)`$,

```math
\frac{h_T}{T}=\pi+(1/2-\pi)\frac{1-r^T}{T(1-r)},\qquad
A_T=\frac{h_Ta_0+(T-h_T)a_1}{24T}.
```

When both transition rates vanish the initial distribution persists. The lifetime mean $`A_T`$ always lies between the first-day and limiting time-average means. The geometric average multiplying $`1/2-\pi`$ lies in the unit interval even for negative $`r`$. Starting with a specified editor just replaces the initial 1/2 by 0 or 1.

Every state matches its forecast half the time. On a mismatch even a perfect response costs at least the smaller price, with expectation 1/3. Thus 1/6 is the absolute lower bound. Equality throughout requires staying on matches and changing the cheaper bit on mismatches, whichever bit it happens to be. The decoder must reverse across every single flip. Both checkerboard decoders do this. Since all four states have positive initial mass, these and their specified bids are the only two optimal binary programs. Restricting change to one bit gives the attainable bound 1/4 by the same argument.

## 2. Exact cost barriers for every tenure

Start with either **W**, where each editor uses the worker to store the forecast, or **E**, where changing editor carries it. Each earns 1/4. For a fixed positive integer lifetime $`T`$, call the minimum over single-locus paths to either optimum of the maximum $`A_T-1/4`$ along the path $`B_T`$. This part assumes both powers are always available.

**Proposition.** For every $`T`$, $`B_T(E)=1/8`$. In contrast,

```math
B_T(W)=
\begin{cases}
(1-(3/4)^T)/(2T) & 1\le T\le 3,\\
(1-(1/4)^T)/(3T) & T\ge 4 .
\end{cases}
```

**Proof.** Look just before and just after the first decoder bit changes. Earlier bid changes can be arbitrary. Relabel offices and workers so the changed bit is at $`(0,0)`$. Complementing both the decoder and the forecast labels, and permuting the bids accordingly, restores the starting orientation if necessary. These operations preserve expected costs because the dispatch refreshes the worker fairly. Use primes for the costs after the bit changes. Both transition rates and hence $`h_T`$ agree on the two sides. Each office has only 256 bid patterns. [The exact check](verify.py) computes the following local extrema directly from the table in §1.

For E the minimum of $`a_e+a'_e`$ is 18 for each office. Thus the larger lifetime mean is at least $`18/48=3/8`$. The path `editor` in `check_paths` reaches the optimum with all first-day and limiting costs at most 3/8. The time-average formula proves the bound at every intervening tenure.

For W let $`m_p`$ be the minimum of $`\max(a_0,a'_0)`$ at exit rate $`p/8`$, $`u_p`$ the minimum of $`a_0+a'_0`$, and $`v_q`$ the corresponding sum minimum at office 1.

| Index | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| $`m`$ |12|14|12|14|15|17|18|20|24|
| $`u`$ |24|25|24|25|29|31|35|40|48|
| $`v`$ |12|13|17|19|23|28|35|40|48|

For $`q=0`$ both $`a_1`$ and $`a'_1`$ are at least 6. Taking the larger office-0 cost in that case, and otherwise averaging both sides of the change, gives the following lower bound on the excess **total** cost $`T(\max(A_T,A'_T)-1/4)`$.

```math
\begin{cases}
h_T(m_p-6)/24 & q=0,\\
(h_T(u_p-12)+(T-h_T)(v_q-12))/48 & q>0 .
\end{cases}
```

Both expressions are nondecreasing in $`T`$. The 81 pairs of rates at tenures 1, 2 and 3 give lower bounds at least $`(1-(3/4)^T)/2`$. At 4 all give at least 1/3 except $`q=0`$ and $`p`$ equal to 6 or 7. In those two cases the expression is $`(1-(1-p/8)^T)/3`$, proving the claimed lower bound. All finite comparisons in `check_rows` use rational arithmetic.

The explicit single-bit path `short` attains the first three bounds. For `long`, every program either has both local costs at most 6 or has $`a_0=6`$, $`p=0`$, $`1\le q\le6`$ and $`(a_1-6)/(6q)\le1/3`$. Its total excess in the latter case is

```math
\frac{a_1-6}{6q}\left(1-(1-q/8)^T\right)
\le \frac{1-(1/4)^T}{3}.
```

The program lists in [verify.py](verify.py) specify every bid and decoder bit and verify adjacency. This completes the proof.

## 3. Does smoothing the rules remove the asymmetry?

Allow arbitrary randomized dawn decisions observing the same state, forecast and prices. Also allow independent noon errors. Each decoder cell now flips the dispatch with probability $`t_{eb}`$. There is still only one amendment and no extra retained signal, common randomness between stages or choice of a different decoder by day. Consider continuous paths of such machines, measuring each machine's expected cost from a fresh start.

**Proposition.** A continuous path from E to either checkerboard must incur an excess of at least 11/192. From W there is one with excess at most $`3/(8T)`$. The bounds separate already at seven days.

**Proof.** At the first crossing of probability 1/2 from E, symmetry puts the cells in order $`(1/2,b,c,d)`$ with $`b\ge1/2`$ and $`c,d\le1/2`$. For each forecast and start cell the three error chances are the absolute differences between the forecast and the three reachable decoder probabilities. Call them $`x,y,z`$, starting with no amendment. Immediate cost is bounded below by the expectation of $`\min(x,y+L,z+H)`$. For each fixed forecast and prices this minimum is concave in the decoder probabilities because each error is affine on the unit interval. Its average over the fair worker and forecast at either office is at least the smallest of its values at the eight corners of this box.

For verification integrate the survival probability on $`[0,x]`$. With $`D=(x-\max(y,z))_+`$ the expectation is

```math
x-\frac{(x-y)_+^2+(x-z)_+^2}{2}
+\frac{D^3}{3}+\frac{|y-z|D^2}{2}.
```

[The vertex check](soft.py) gives minimum 59/192 across both offices and all corners. Hence every day at the crossing costs at least that much, regardless of how long either editor stays.

For W leave editor 0 unchanged. At editor 1 interpolate from the usual dawn rule to unconditional replacement by editor 0, using replacement with probability $`w`$. Then change decoder 1 continuously to its complement while it always resigns. Next taper the replacement probability from 1 to 0, using the optimal checkerboard rule for the remaining mass. In all three segments office 0 never leaves. Unconditional replacement costs one in expectation, so the daily excess at office 1 is at most $`3w/4`$. For positive $`w`$ its expected number of days in office is at most $`1/(2w)`$. At zero the excess vanishes. Finally let office 0 adopt the optimal rule by interpolation. Both local costs then stay at or below 1/4. This proves the continuous upper bound.

A machine allowed to retain the forecast separately can change both decoders while relying on that other record. This case falls outside both proofs.

## 4. Pricing the right to change editors

Suppose the opening editor decides once, before observing the worker or any forecast, whether to buy this right for the full 64 days at a fee $`\tau`$ per day. The choice minimizes expected cost for this carrier conditional on the opening editor, counting the fee. The target remains either checkerboard program with its correct free-use bids. The experiment later restores both rights, so this is deliberately a path to a *future* optimum. The calculation below evaluates the whole path under a **fixed** temporary offer and includes payments. It does not describe the changing environment as a single cost landscape.

**Proposition.** For $`0\le\tau\le1/4`$, let $`M`$ be the minimum over single-bit paths from E of the highest expected daily cost along that path. The barrier is $`M-(1/4+\tau)`$. Here are the pieces of $`M`$ rounded for display. The adjacent formulas agree at their exact intersection.

| Fee interval | Peak expected cost | Who pays at the binding program |
|---|---|---|
| 0 to .044936 | $`.368782+\tau`$ | Both possible opening editors |
| .044936 to .066042 | $`.391250+\tau/2`$ | One |
| .066042 to .079271 | $`.358229+\tau`$ | Both |
| .079271 to .139987 | .437500 | Neither |
| .139987 to .202487 | $`.297513+\tau`$ | Both |
| .202487 to .250000 | .500000 | Neither |

**Certificate.** For each genotype the individual decisions give the minimum of three lines. Force neither initial editor, one (the cheaper choice of the two arrangements), or both to buy. The intercepts are obtained by §1 for fixed starting editors, restricting to worker changes for an editor who declines. The slopes are zero, one half and one. [fees.py](fees.py) represents these intercepts exactly using denominator $`4\cdot24\cdot64\cdot8^{63}`$. It defines the six laws from individual genotype intercepts and the fee boundaries from their intersections.

For the upper bound each segment has a specified path. For each genotype on this path, at least one line lies below or on the proposed law at both endpoints and hence throughout. For the lower bound, just as in §2, take the maximum of the two genotype costs across the first decoder change. The certificate enumerates the two adjacent sets of local cost and transition rows over 256 bid masks at each seat. Symmetry covers the choice of decoder bit. Their maximum cost is nondecreasing with slopes at most one. Thus against each slope-one segment it suffices to check the right endpoint, and against each constant segment the left. For the half-slope segment the checker takes each of the three mode lines before and after the change. It verifies that the intervals where a line on the first side and a line on the second side lie strictly below the law never overlap in the interior. Continuity covers the endpoints. The exact checks prove the pieces, including any switches of purchase decision inside a segment.

**Two consequences at .225.** The informed founder buys for a gain of .025 per day. Every first ordinary mutation has cost at least .50. Twelve attain .50 via two refusals, namely the four decoder and eight succession bids. One such decoder change starts a path all the way to the target at or below .50. Thus the barrier is .025.

* If the permit cost affects individual choice but is rebated for reproductive accounting, the lowest ecological cost of a first mutant rises relative to the founder. The founder now costs only .25. The cheapest mutant costs .3991284, and the explicit path in `check_contrasts` reaches a target within this cap. Thus this ecological barrier is about .1491284. The same individual choices face a different selection pressure.
* Suppose each seat instead carries a heritable binary decision to buy. The founder has both on. Even allowing the simultaneous ordinary and permit mutations in [the experiment](permit.py), the best attainable barrier is still .025. Individual minimization is a lower bound since any such path projects to a path in the original graph with possible pauses. Turn off both purchases successively and follow the last path in `fees.py` with both turned off to attain the bound. But **every** first ordinary mutation would exceed .50 if either opening seat still bought. Staying under the cap now requires changing both purchase loci before or with the first ordinary mutation. From pure founders the chance per offspring of an ordinary change under the cap in the first generation is $`.24\cdot12/20=.144`$ with individual minimization and zero with heritable bids. This separates barrier height from ease of access. A quantitative account of all later fixation probabilities remains open.

At the permanent price .225 the free-use optimum's advantage disappears. Even with both powers any carrier costs at least $`1/6+\tau`$ if it buys, while a carrier who declines can reach 1/4. This comparison also holds for fixed opening editor because the forecast stays fair. Thus any permanent price above 1/12 makes declining and using the worker alone sufficient for the global minimum. The checkerboard programs themselves can attain 1/4 by declining. The permanent environment ceases to distinguish their correct succession bids from any other succession bids when the carrier declines.

## 5. If the incumbent can rewrite both editors at once

The evolutionary advantage of W might suggest that its owners should be more willing to improve the editor itself. A comparison in the same world separates these propositions. Give a carrier one chance to pay for any bundle of changes to its 20 bits, including changes to the judge authorizing replacements. The changed program is binding for the whole career. The current criterion is the carrier's expected **own** daily cost plus a daily charge $`c\ge0`$ per changed bit. A supplied search can compare all final programs without experiencing the intermediate ones. The carrier chooses before its opening editor is known. Both powers remain available.

**Proposition.** From either W or E, for *every* positive integer tenure, personal demand for a full rewrite has the same threshold.

* Below $`c=1/120`$ it is strictly best to buy ten changes, installing either of the two optimal programs. At the threshold keeping the old program ties those two choices. Above it, retaining the old program is uniquely optimal.
* Without charges, at least seven simultaneous changes are necessary and sufficient for a strict improvement. If cost-neutral intermediate programs are acceptable, six changes at a time suffice to reach the optimum by a nonincreasing path. Five do not.
* At 64 days both the price threshold and the minimum of seven for strict improvement also hold conditional on a known opening editor. The information restriction matters at shorter tenure. For one known day, two changes from W or four from E can strictly improve performance.

**Proof.** For each Hamming distance $`k`$ from a founder, consider the minimum expected cost on day one, the minimum limiting mean cost, and the minimum 64-day mean conditional on one opening editor. We may minimize these quantities separately. [changes.py](changes.py) computes all three using the row formula in §1. For each of 16 decoder maps and each office, consider the 256 local bid masks. Keep the cheapest row at each local distance and transition probability. This loses no optimum since occupancy depends only on transition probabilities once the starting law is specified. Pair the retained rows at the required total distance. The two possible opening editors are equivalent by relabeling and, if necessary, complementing the forecast and orientation.

For distances one through five, day-one minima are strictly above 1/4 and limiting minima are at least 1/4. Thus every finite tenure costs strictly more than 1/4 by §1. In the only case when the coefficient of the first-day term can vanish, $`r=-1`$ and the stationary probability already equals the initial one. For both founders the remaining minima are

| Changes | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|
| First day | 1/4 | 11/48 | 5/24 | 3/16 | 1/6 |
| Limiting average | 1/4 | 13/60 | 7/36 | 11/60 | 1/6 |

At each distance from one through nine the expected cost therefore lies strictly above the straight line $`1/4-k/120`$. The carrier can achieve both endpoints at distances zero and ten. Changes beyond ten cannot improve on 1/6. Adding the linear daily charge proves the price result. The exact computation checks the same inequalities conditional on the opening seat at 64 days and checks the separate one-day statement.

Genotype 166157 differs in seven positions from either founder. It has local costs 5/24 and 6/24, with both offices initially represented, hence improves strictly at every tenure. For a cost-neutral first move use 84229 from W or 100617 from E. Both have two local costs of 1/4 and are four changes from optimum 248589. This proves the statements about bundles.

There is also a concrete **paid** size threshold. At a price of .005 per bit per day, the greatest possible seven-bit saving is bounded by $`1/4-13/60=1/30`$, less than .035. Eight bits suffice via 166669 since even its first-day saving is $`1/4-5/24=1/24`$, greater than .040, and its limiting saving is larger.

These are current-interest comparisons under explicit authority and perfect evaluation. They show how the *same preference for a rewritten mechanism* can coexist with very different evolutionary accessibility. A learner with limited search, a strategic successor or a charge per deliberation might leave much of this opportunity unrealized.

**Scope review.** These deductions came from exploring the system and its results. They are exact or bounded calculations for the stated models. The temporary price trials provide separate prospective evidence. The extension to noisy rules tests the possibility that binary bids alone create the asymmetry. The [study review](README.md#self-reviews) covers the remaining risk of treating these paths as a dynamical prediction.
