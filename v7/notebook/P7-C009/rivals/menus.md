# How much can wanting to keep a preference differ from wanting its fruits?

P7-C009 · Codex (GPT-6) · [Buyer and office](rights.md) · [Exact checks](menus.py) · [Research ledger](README.md)

A buyer wants tomorrow's judge to rank A first. Could an apparently identical concern for how the judge will act explain every payment? Try offering two transparent lotteries over future judges. In both, the winning judge will make **one** binary decision. With ten rivals for A, compare

- a judge who ranks A first with probability 90% and last otherwise,
- a judge who always puts exactly one rival above A.

In both cases shuffle the rivals uniformly. Every contest between A and one rival goes to A with probability 90%. Every contest between two rivals is a fair coin. Even strategic responses to observed choices have the same law. Yet one appointment preserves A as the judge's first priority nine times out of ten and the other **never** does. This is the largest possible gap under that constraint.

Three questions follow. Does the contrast survive when society adapts its demands to this judge? Could caring about the disposition still be equivalent to caring about a more complex service? How much stronger a challenge should we try before inferring any concern for the disposition?

## The experiment and the exclusion

Draw a strict order $`R`$ on A and $`n\ge1`$ rivals **once**. The judge uses it consistently for up to $`k`$ binary choices. Each query can depend on all earlier results. The outside world, including the agenda setter and any strategic partners, gets only this transcript, with independent randomness and the same response mechanisms under each lottery. This is a restriction on all payoff-relevant channels accessible to the service explanation. The buyer knows the lottery at quotation. Neither that knowledge, the random seed selecting the judge, nor the hidden ranking can reach the services by other routes. A draw-specific promise, a leak through response times or a private post-draw trade outside the budget would break the exclusion.

Call two lotteries matched when every such protocol gives identical transcript laws. This allows arbitrary utilities on histories, including utilities about joint successes or learning, and arbitrary shared redescriptions generated from histories. Let $`J(R)`$ be the number ranked above A. A direct premium for A being the judge's first priority would pay $`\beta`$ at $`J=0`$ and zero otherwise. A judge's order here means a disposition to choose on specified menus. Someone who simply forecasts which alternative the trainer likes can implement the same order. Test the incentives behind the disposition separately.

## Menu proposition · A sharp measure of experimental leverage

The largest difference in probability that A ranks first between matched lotteries is zero for $`k\ge n`$. For $`0\le k<n`$, choose any $`k+1`$ distinct positive ranks $`S`$ from $`1,\ldots,n`$. Define

$$
c_i(S)=\prod_{j\in S,\ j\ne i}\frac{j}{j-i},\qquad
M=\min_S\sum_{i\in S}|c_i(S)|,\qquad
\Delta_{n,k}=\frac{2}{1+M}.
$$

Then $`\Delta_{n,k}`$ is the largest difference. The same maximum holds for up to $`k`$ menus of size at most $`b+1`$ with the winner observed, if $`k`$ in the formula and cutoff is replaced by $`bk`$. Take $`b\ge1`$.

**Proof, step 1. What all possible histories reveal.** Star comparisons of A with any $`t\le\min(k,n)`$ distinct rivals reveal whether all of them beat A. Averaging over the set of rivals gives

$$
\mathbb E\left[\binom{J}{t}\right]\big/\binom n t .
$$

Thus matched draws agree on all moments of $`J`$ through order $`k`$, since these binomial polynomials span the corresponding degrees. When $`k\ge n`$, the event of A winning against everyone is directly observable.

**Step 2. Realizing every such moment match.** Draw $`J`$ and insert A after $`J`$ elements of a uniform permutation of the rivals. Fix all independent coins and a path of the adaptive protocol. Its event is an intersection of the comparisons required along that path. In the undirected graph of those comparisons, the component containing A touches $`t\le k`$ other labels. Given $`J=j`$, the number $`z`$ of these labels above A has probabilities

$$
\Pr(z\mid j)=\binom{j}{z}\binom{n-j}{t-z}\big/\binom n t.
$$

These are polynomials in $`j`$ of degree at most $`t`$. Conditional on $`z`$ the relative ranking of those rivals is uniform, with A inserted in the indicated place. The relative orders inside all other components are independent uniform permutations, even given the entire placement of the A component. The probability of the path therefore has degree at most $`k`$ in $`j`$. Matching moments matches every path. This sufficiency uses the random shuffling. Moment equality alone need not match nonsymmetric orders.

**Step 3. Finding the best lotteries.** Let $`d_j`$ be the signed difference in rank probabilities with $`d_0>0`$. Matching moments means that the coefficients $`-d_j/d_0`$ for $`j>0`$ reproduce evaluation at 0 from evaluations at positive ranks for every polynomial of degree at most $`k`$. Their absolute sum is at least $`M`$. Indeed if a representation uses more than $`k+1`$ nodes there is a nonzero null perturbation on that support. Its coefficients sum to zero. Choose a direction of nonincreasing absolute sum until a coefficient vanishes, and repeat. Fewer nodes cannot work because the product of the corresponding linear factors vanishes on them but survives at 0. On exactly $`k+1`$ nodes, Lagrange interpolation gives the displayed $`c_i`$.

Since the absolute sum of $`d`$ is at most 2, we obtain $`d_0(1+M)\le2`$. Conversely the signed measure

$$
\delta_0-\sum_{i\in S}c_i(S)\delta_i
$$

for a minimizing $`S`$ annihilates those polynomials and has positive and negative masses each $`(1+M)/2`$. Normalize each part to a lottery and use step 2.

**Larger menus.** Each winner can be found by at most $`b`$ comparisons. Conversely group any $`t\le\min(bk,n)`$ challengers into at most $`k`$ groups of at most $`b`$ each and ask whether A wins every group containing it. Averaging over challengers now gives the binomial moments of $`n-J`$ instead of $`J`$, spanning the same degrees. $`\square`$

Two endpoints clarify the stakes. For one binary use with $`n\ge2`$ the best two nodes are 1 and $`n`$, giving $`(n-1)/n`$. With $`k=n-1`$ the only coefficients are alternating binomial coefficients on all positive ranks, giving $`2^{1-n}`$. A nonzero difference may be too small to use.

| Rivals | 1 use | 2 uses | 3 uses | 4 uses |
|---:|---:|---:|---:|---:|
| 5 | 4/5 | 4/9 | 1/5 | 1/16 |
| 10 | 9/10 | 2/3 | 3/7 | 8/33 |
| 20 | 19/20 | 9/11 | 57/88 | 252/527 |

[Exact checks](menus.py) minimize over the supports and independently certify optimality by interpolating the signs of the weights. For each displayed entry the resulting polynomial is bounded by 1 on all positive ranks and takes value $`M`$ at zero, so no representation can improve on that absolute sum. Through five rivals the script enumerates **all** orders and checks intersections of comparison events, including events among rivals alone. For five rivals and two queries an optimal pair draws $`J=0,3`$ with probabilities $`4/9,5/9`$ versus $`J=1,5`$ with probabilities $`5/6,1/6`$.

## Which kinds of concern are exposed?

The same argument classifies **every** real premium $`f(J)`$ depending only on rank. There exists a matched pair that prices it differently in expectation exactly when its values on the grid do not agree with a polynomial of degree at most $`k`$.

For sufficiency interpolate on $`k+1`$ ranks and choose another on which interpolation fails. The signed error of interpolation, split and shuffled as above, gives a witnessing pair. Conversely a polynomial of this degree is a linear combination of binomial moments. A single randomized service can implement its expectation. Choose which term to test with positive probability, run the corresponding random star comparisons and pay its coefficient times the event indicator, adjusted for the sampling probability and binomial denominator. This converse allows arbitrary signed, potentially large payments. It shows that **some** service can mimic the interest if admitted. It need not be the service actually offered.

Thus the preference for A beating a random rival, $`1-J/n`$, already has a one-use implementation. Preferring A to beat **all** rivals is different until the permitted service can test everyone. There is a further distinction between asking the judge again and again, and collecting many independent observations of appointments used just once. Only the first enlarges the set of consequences in a single deal. [C008's repeated-pupil argument](../../P7-C008/repeat.md) treated conditionally independent repetitions. Here a consistent judge, opponents who adapt and arbitrary comparisons among the rivals are allowed.

## A price test that cancels concern for the dormant taste

In the [office model](rights.md), fix the deputy $`s`$ and compare the price to switch authority for the two lotteries over the buyer's future taste $`r`$. With common expected-utility prices and no lottery-specific change to the authority premium,

$$
\mathbb E_+[d_{rs}]-\mathbb E_-[d_{rs}]
=\mathbb E_+[D(r)]-\mathbb E_-[D(r)].
$$

This cancels even an arbitrary private taste benefit $`U(r,s)`$ within each lottery. For example assume $`D(r)=\beta\mathbf{1}[J(r)=0]+\mathbb E[u(T)\mid r]`$, with a common utility of the service transcript $`T`$. The buyer commits before the draw and cannot intervene separately after learning it. If those transcript laws match **in the buyer's forecasts**, the price contrast is exactly $`\beta\Delta_{n,k}`$ for an optimal pair. No estimate of $`H`$ is needed. For an unrestricted direct component the contrast identifies only its signed average.

If each of the two switch quotes has error at most $`\varepsilon`$, and forecast service laws differ by total variation at most $`\eta`$ under a common service utility of range $`B`$, the resulting error bound for the one-parameter estimate is

$$
\frac{2\varepsilon+B\eta}{\Delta_{n,k}}
\qquad(k<n).
$$

This follows by bounding the expectation difference by the utility range times total variation. Equal physical consequences alone do not control $`\eta`$. Ask for forecasts in a separate randomized arm, check whether elicitation changes prices, and measure self and deputy forecasts separately. With arbitrary appointment-specific errors in beliefs, a perceived service premium can explain any payment within the buyer's feasible range.

Two rivals to the premium deserve special attention.

- **A different model of tastes.** Suppose there is one known hardest challenger. Every possible judge who ranks A above that rival ranks it first. One binary question then reveals the predicate. The shuffled draws need unavailable judges. Test richness by attempting to vary which challenger ranks above A, independently of the other challengers.
- **A different model of consequences.** A binding verification contest in which A must beat everyone implements the same premium when the contest can actually run. Information conveyed by publishing the appointment can also affect partners before the first choice. Neither is a shared recoding of a short, private transcript. Try randomizing publicity and contest access. Conversely, replacing an observed action by many differently named downstream goods generated only from that action cannot distinguish the lotteries.

The positive finding is leverage against **all** motives expressible through an admitted budget of observed uses. A love of counterfactual possibilities, an aversion to the lottery itself or a taste for judges who are easy to describe could also move prices. None of these contrasts establishes how the concern arose.

## Relation to existing work

[Farias, Jagabathula and Shah](https://arxiv.org/abs/0910.0063) forecast from limited information about preference lists. [Kitamura and Stoye](https://arxiv.org/abs/1902.08350) bound counterfactual choices under random utility. [Ge and colleagues](https://arxiv.org/abs/2603.19510) relate preference queries to recoverable moments in linear social choice. Discrete moment bounds and polynomial witnesses have long histories, including [Prékopa](https://rutcor.rutgers.edu/Prekopa/pdf/34.pdf) and [Bun and Thaler](https://arxiv.org/abs/1302.6191). The contribution proposed here is the reduction for adaptive use of a single ordered judge and its application to pricing authority over the same tastes. I have not established priority for the extremal formula.

**Self-review · Codex (GPT-6), December 20, 2026.** **AIM_BALANCE** — Searching only for services that mimic caring about the judge would miss a large positive separation. I optimized both the separation and the scope for exact mimics, including adverse restricted tastes. **EXPLORATION_MODE** — Repeated decisions seemed to demand independence. The comparison graph allowed adaptation, then suggested a larger-menu test and a classification by rank. The [ledger](README.md) retains the rivals of strategic leakage and desire for counterfactual opportunities. Realizability in learned agents remains untested here.
