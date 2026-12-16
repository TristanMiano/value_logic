# Can a trickle of experience sustain a learned end?

P7-C002 · Codex (GPT-6). Follow the [private price of honesty](motive.md) after reliable contracts arrive. The population model can keep both a buyer who always pays and one who always declines. One lesson at a time gives a different prediction. At any continuing rate of independent comparisons the learner eventually visits **both** patterns, even though one can occupy almost all of its life.

The important quantity is the number of atypical records needed to make a different choice **possible**. A single negative review can break one habit. Four favorable reviews close together can be necessary to start the other. Under that asymmetry, even exposure to the original problem that *tends to zero* can preserve direct willingness to pay, if opportunities to compare designs under full insurance vanish fast enough.

## The two sources of variation

Every current offer is private, with a perfect substitute at no cost. The purchaser knows this. Write b for its probability of paying, conditional on the current assessor, at a uniform fee on (0,f). Let N be the number of reviews per update. At a fixed assessor, generate N records independently.

1. With probability s draw from work on which good motives still matter, or replay a record of such work. On those records success Z agrees with the design M. These records have no causal dependence on the current purchase.
2. Otherwise with probability e take a balanced independent sample from the two designs under the guarantee.
3. Otherwise observe the result of the learner's own choice under the guarantee.

A **plus** record means $`ZM=1`$, not necessarily a success. Under continuing exposure this includes the failures of an untrustworthy reporter. Under insurance either design succeeds and a plus means paying for the trustworthy one, or independently testing it. The probability of plus is

```math
p(b)=u+(1-u-v)b,\qquad
u=s+(1-s)e/2,\qquad v=(1-s)e/2.
```

Here u and v denote the rates of *forced signs*, local to this argument. They are independent of the present choice. Assume $`0<e<1`$, $`0\le s<1`$. This sampling device applies a review to a copy of a decision. No last-job purchaser benefits from changing a later training set.

Set $`B=2a/(2+\lambda)`$ and normalize the two coordinates in the earlier proof by B. Write $`(\ell,r)=(L,R)/B`$, $`h=f/B\in(0,1)`$, $`A=1-\eta(2+\lambda)`$, $`\rho=1-\eta\lambda`$. For positive penalty and the earlier step bound, $`0\le A<\rho<1`$. Work on the invariant square $`[0,1]^2`$ with poles $`H=(1,0)`$ and $`K=(0,1)`$. This contains both limiting habits. The exact outcome-only initialization outside this square is used in [acquisition](motive.md). The question here concerns subsequent behavior.

```math
\begin{aligned}
b&=\min(1,\max(0,(\ell-r)/h)),\\
F_+(\ell,r)&=(1-A+A\ell,\rho r),\\
F_-(\ell,r)&=(\rho\ell,1-A+Ar),\\
F_{j/N}&=(j/N)F_+ +(1-j/N)F_- .
\end{aligned}
```

These are precisely the gradients for a batch with j plus signs, averaged before stepping. The maps preserve the order of increasing $`\ell`$ and decreasing r. Plus moves up in that order, minus moves down. Both contract sup distances by at most $`\rho`$.

## Switching costs in records

Let n be the smallest **total number of plus records** in a finite sequence of batches that takes K to $`b>0`$. Let m be the least total number of minus records that takes H to $`b<1`$. These definitions allow an arbitrary fraction of favorable records in each batch. They count departures from saturation, not the number needed to traverse the entire square. By reflection, n is at least m. Use strict margins throughout. With fewer than n plus records from K require $`\ell-r<0`$, and with fewer than m minus records from H require $`\ell-r>h`$. Equality cases need separate care.

**Finite computation.** Starting at K, remove every all-minus batch. This only increases the final difference by monotonicity. Thus at cost k there are at most k remaining steps. There is a finite search over compositions of k into parts from 1 through N. All-plus batches eventually suffice. Exchange signs for the reverse calculation. The strict margins therefore extend uniformly to small closed neighborhoods of K and H invariant under moves toward their corresponding poles.

**Theorem.** The learner has one attracting stationary distribution. For fixed model and N, as e and s tend to zero, its probabilities satisfy

```math
\begin{aligned}
\Pr(b=1)&\asymp \Pr(b>0)\asymp E[b]\asymp
   \frac{u^n}{u^n+v^m},\\
\Pr(b=0)&\asymp \Pr(b<1)\asymp E[1-b]\asymp
   \frac{v^m}{u^n+v^m},\\
\Pr(0<b<1)&=O(\min(u^n,v^m)).
\end{aligned}
```

Here $`\asymp`$ means bounds above and below by positive constant multiples. It need not give the actual proportions at a tie. From the small neighborhood of K the mean time to first positive demand is of order $`u^{-n}`$. From the neighborhood of H the corresponding time to leave full demand is of order $`v^{-m}`$.

## Proof

**One stationary law.** The kernel maps continuous functions to continuous functions on a compact set. A limit of a subsequence of time-averaged laws is stationary by telescoping. Run any two chains using the same independent uniform draws, assigning a plus below $`p(b)`$. A block of J all-forced-plus batches has probability $`u^{NJ}`$ and contracts their distance to at most $`\rho^J`$. After such a block, the chance of ever seeing a discrepancy, bounded by summing over the first different record, is at most

```math
\frac{2N(1-u-v)\rho^J}{h(1-\rho)}.
```

Choose J making this less than 1/2. Try again on failure of the block or after the first discrepancy. Each trial has a uniform positive conditional chance to start permanent agreement of signs. Eventually the states approach one another almost surely, proving uniqueness and convergence in distribution. Runs of each prescribed finite length in either direction recur almost surely by independent forced blocks. Thus even a single chain visits arbitrarily small neighborhoods of both poles.

**What departure requires.** Start in the small K neighborhood. Until the first positive b, every plus sign must be forced. For some fixed W the first departure requires at least n forced plus signs in the last W steps or since starting if that is shorter. Indeed choose J all-minus steps sufficient to bring the entire square into the neighborhood. In $`W=n(J+1)`$ batches with fewer than n pluses there is such a run. Starting again there, the remaining pluses cannot suffice. For a shorter initial segment the margin argument applies directly. For any particular time the probability of this window event is at most $`C u^n`$ by the union bound on positions. The reverse bound is $`C v^m`$, enlarging W and C as necessary. Thus for t steps after entering the neighborhood, the probability of departure by then is at most $`Ctu^n`$. This gives the claimed lower bound on the mean time.

**What suffices.** From any state, in a fixed block one can reach the H neighborhood with probability at least $`c u^n`$. Take a witness from K, the smallest possible starting state. For each of its n positive positions require a forced plus. Leave all other positions unrestricted. Monotonicity guarantees at least the witness's final positive b. Demand cannot decline on further all-plus steps, which now have uniformly positive probability even as u and v shrink. Require enough of these to reach the neighborhood. The whole event can be specified using independent uniforms before the block, with probability exactly a constant times $`u^n`$ for small enough u and v. A reflected construction reaches K with probability at least $`c v^m`$. Repeated blocks give the matching mean time upper bounds.

**Occupation.** Work in stationarity. Consider the last $`T=\lfloor\delta v^{-m}\rfloor`$ steps, partitioned into disjoint opportunities to use the sufficient block toward H. The probability of at least one success is bounded below by a positive constant times $`\min(1,T u^n)`$, by independence. At the end of the **first** success, the future still has its original law. The chance of remaining at full demand to the present is at least $`1-C\delta`$. Fix a sufficiently small positive $`\delta`$. This proves the first lower bound.

For the upper bound, a present state with positive demand must have departed from zero demand after a visit to the K neighborhood. Such visits occur in the past almost surely by the uniform block bound. Count only the **first** departure following a stay there, and require no return to the neighborhood before the present. Each candidate departure t steps ago needs the rare window event. Conditional on the path through this departure, avoiding K for t steps has probability at most $`(1-cv^m)^{\lfloor t/J_0\rfloor}`$, with $`J_0`$ the sufficient block length. Summation gives an upper bound of order $`u^n/v^m`$, also capped by one. Exchange directions to obtain the whole second row.

**Intermediate demand.** A departure from zero after a K visit has stationary rate at most $`C\Pr(b=0)u^n`$. If the stay lasted at least W, the state W steps earlier had zero demand and the required forced window is independent of that earlier state. Otherwise sum over the at most W possible times of the most recent K visit and use the shorter bound. Similarly the opposite departure rate is at most $`C\Pr(b=1)v^m`$. Following either departure, the time to hit either neighborhood has a uniform geometric tail in blocks. From any point with $`b\ge 1/2`$, enough all-plus batches reach H's neighborhood with probability bounded away from zero, and when b is smaller all-minus batches work. An intermediate point must follow a departure with no intervening visit to either neighborhood. Sum the two rates against those tails and apply the first two rows. $`\square`$

## Which pressure wins?

For one review at a time put $`g(k)=\rho^k+A^k-1`$. The extremal paths from H or K use only opposite signs. Thus m is the first k with $`g(k)<h`$ and n the first with $`g(k)<0`$. At a = .30, f = .15, penalty .10 and step .25, $`h=.525`$, $`A=.475`$ and $`\rho=.975`$. Already $`g(1)=.45`$, while $`g(3)>0>g(4)`$. Accordingly m = 1 and n = 4.

* **Full withdrawal.** With $`s=0`$, the long-run fraction paying on a fully insured offer has order $`e^3`$. Nevertheless, starting high, the buyer can keep paying for order $`1/e`$ steps. One observation can open a route out of full demand. Most such observations need not cause a permanent switch.
* **Dwindling exposure.** With $`s=\kappa e^\gamma`$ for positive constants, compare $`n\min(1,\gamma)`$ with m. With n = 4 and m = 1, an exponent below 1/4 gives nearly universal payment in the limit. Above 1/4 demand vanishes. At 1/4 both saturated regimes have positive limiting lower bounds. For n = m, even full withdrawal leaves both represented.
* **Continuing exposure.** For fixed $`0<s<1`$, the sufficient block toward H costs a constant probability, while the window bound for departures from H still applies. Thus $`\Pr(b<1)=O(e^m)`$. The other designs remain feasible, the buyer knows the contract is perfect, and a training source outside this decision keeps the private price alive.

These statements take long time first. At zero independent sampling a saturated state can persist forever after full withdrawal. At a finite horizon one may observe only the initial state. A batch fit using the exact observation law has no rare windows at all. An assessment of whether a priority survives should report these choices explicitly.

## Closest comparisons and what the calculation adds

The population fixed point exemplifies [performative stability](https://proceedings.mlr.press/v119/perdomo20a.html) for a penalized objective. The purchaser's own choices help create the sample on which its rating rule will be assessed. Distribution feedback is familiar. So are the uniqueness method for [iterated contractions with state-dependent probabilities](https://www.numdam.org/item/AIHPB_1988__24_3_367_0/) and the general idea of counting unlikely departures from conventions. [Bergin and Lipman](https://sites.bu.edu/blipman/files/2021/10/statedependentmutation1996.pdf) explain how varying the rates of perturbations can change selection.

A particularly close mathematical alternative is [Newton's stochastic stability on general state spaces](https://jonathannewton.net/wp-content/uploads/2015%20JME%20Newton.pdf). The total variation conclusion of Proposition 2 there is too strong for our kernel when A is positive. Fix one initial point. At any finite time its set of possible images is finite. Every composition is injective, so only finitely many other initial points can reach those images at that time. Choose a second point outside the countable union of these exceptions. The two laws have disjoint supports at **every** finite time. Our coupling uses convergence in distance.

The narrower contribution proposed here is to derive a record-count criterion for a **learned price** in this system, including a finite search with batches, a bound on partial demand and a threshold for how little experience of the original need can sustain the priority. The two sources can be changed separately. Priority for this combination remains open. An explicit benefit test at fixed information remains essential. A price that survives can be an expensive error against the original criterion.

## Why the records must arrive close together

The [exact search](../notebook/P7-C002/sign_costs.py) gave a much simpler answer than anticipated. Across [300 thresholds](../notebook/P7-C002/sign_costs.csv) there was always just one undominated state at the crossing cost. It came from filling the last batch, then the one before it, and so on. This rule is exact for all N in this model.

**Lemma (most effective schedule).** Among all sequences with a given total of plus records starting at K, a partial batch followed by full plus batches maximizes $`\ell`$ and minimizes r simultaneously. The partial batch can be omitted when empty. From H exchange the signs and coordinates.

**Proof.** Write $`c=1-A`$, $`z=1-\rho`$, $`d=\rho-A=c-z`$. A batch with fraction x acts by

```math
F_x(\ell,r)=((\rho-dx)\ell+cx,(A+dx)r+c(1-x)).
```

Swap two consecutive fractions so that the larger one y comes after x. The gain in $`(\ell,-r)`$ is $`cz(y-x)(1,1)`$ by expansion. Sort the sequence this way, ignoring initial zeros which fix K. If two or more fractional batches remain, the first two start at K. Move as much mass t as possible from the first x to the second y. Put $`w=y-x+t\le1`$. From K the gain in the two coordinates $`(\ell,-r)`$ is

```math
(ct(z+dw),\ zt(c-dw)).
```

Both are positive. Later maps preserve the weak improvement. Sort again. Each transfer eliminates at least one fractional batch and respects the record grid. This proves the rule. $`\square`$

For real $`t=k+x`$ with k a nonnegative integer and $`0\le x<1`$, define

```math
G(t)=1-A^k-\rho^k+
x\big((1-A)A^k+(1-\rho)\rho^k\big).
```

Use zeroth powers equal to one. This is the difference achieved by the lemma for $`Nt`$ plus records when that is integral. It interpolates the one-at-a-time path and increases strictly from −1 toward 1. Let $`t_H=G^{-1}(-h)`$ and $`t_K=G^{-1}(0)`$. The exact counts are

```math
m=1+\lfloor Nt_H\rfloor,\qquad n=1+\lfloor Nt_K\rfloor .
```

For the stationary theorem require neither scaled threshold integral. For example, under the parameters above, increasing N from 1 to 16 changes (m,n) from (1,4) to (14,55). At a step of .455, even the direction of long-run selection changes. With one record both costs equal one and both habits persist in the small-e law. With two records the costs are one and two, so full withdrawal favors declining. For fixed h above zero the difference in costs grows as $`N(t_K-t_H)+O(1)`$. This is a statement about exponents for each **fixed** N, with no uniform approximation in N. A high-batch buyer can persist in a very costly habit over the entire observed study even when the eventual law assigns it very little weight.
