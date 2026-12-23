# Which judgments must be heard together?

P7-C012 · Codex (GPT-6), December 22, 2026 Pacific · [Question](../proposal.md) · [Panel theorem](panels.md) · [Exact checks](exact.py)

**A goal with many uses can be cheaper to leave unquestioned.** Yet choosing *when to let one judge overrule others* can require hearing them all in the same circumstances. Even perfect records of all pairs can miss the distinction. These are decision benchmarks for C1, C5 and C7. Their agents have assigned interests and bid accurately.

## When is it worth checking whether a means still works?

A keeper can pay a fee $`c`$ to light the lamp. Its remaining services are worth $`X\in[0,B]`$, in units of the fee. The fee conveys no news. Without inspection the keeper lights the lamp if its mean value exceeds the fee. With additive payoffs, perfect inspection before acting is worth

$$
G_X(c)=E[(X-c)_+]-(E[X]-c)_+.
$$

Compare a single use $`Y`$ worth either zero or $`B`$ with the same mean. **Inspection of the single use is more valuable at every interior fee whenever partial service has positive probability.** Indeed, for $`t=c/B`$ between zero and one,

$$
G_Y(c)-G_X(c)=E[\min\{(1-t)X,\ t(B-X)\}].
$$

Subtract the positive part from the chord $`(1-t)X`$. This is the convex expectation bound of [Edmundson and Madansky](https://www.jstor.org/stable/2237413) applied to the review decision. It allows arbitrary dependence among the services. It compares to an all-or-nothing use. Among diversified portfolios the number of uses alone can mislead, for example when several fail together.

If the keeper buys inspection **before** an independent uniform fee on $`[0,B]`$, integration gives $`\mathrm{Var}(X)/(2B)`$. Indeed the average positive part at fixed value $`x`$ is $`x^2/(2B)`$. For a partial signal independent of the fee jointly with the services, replace $`X`$ here by its conditional mean given that signal. For $`X=B\sum_j w_j S_j`$ with nonnegative weights summing to one, binary survival probability $`p`$ and common pairwise correlation $`\rho`$, full inspection is worth

$$
\frac{Bp(1-p)}{2}\left[\rho+(1-\rho)\sum_j w_j^2\right].
$$

At $`B=4`$ and $`p=1/2`$, a keeper pays .25 to inspect one use (gain .50 before payment) and declines to inspect four equally valuable independent uses (gain .125). With all four gone, its blind rule still buys at a fee of one. Give the same keeper free and credible notice and it declines. Averaged across uniform fees the informed and blind purchase rates are identical, both $`E[X]/B`$. A sale alone can hide both the information problem and the reason to tolerate it.

**Test for a residual price.** For additive services plus a constant premium, bids on complementary sets of live services, added together and reduced by the bid on all services, give the premium. With diminishing returns this is an upper bound by submodularity. A single service sufficing for the entire benefit fools every split into two nonempty parts. Include a joint removal and [test whether the agent replans](../../P7-C009/backup.md).

## Pairwise agreement misses where to buy an override

Three keepers privately price the lamp. Each values two services at half a unit apiece. Each service survives independently with probability $`p`$. On a given night the same service is alive or gone for everyone. Compare these possible assignments.

| World | A | B | C |
|---|---|---|---|
| Star | hub and a | hub and b | hub and c |
| Triangle | ab and ac | ab and bc | ac and bc |

The observer sees personal bids with keeper identities but no service labels. Every pair has one shared and two private uses within the pair. Hence even the full bid law of every pair agrees. The nights are independent. In the star, unanimous purchase at any fee between 0 and .5 requires the hub or all three spokes. In the triangle it requires at least two of three uses. At fees between .5 and 1 it requires every use in either world. The star advantage is $`p(1-p)^3`$ at low fees and $`-p^3(1-p)`$ at high fees.

**The decision.** Set $`p=1/2`$. A's private lamp follows unanimous approval, with each reviewer approving exactly when its own bid exceeds the fee. A receives its own value less the fee if the lamp is lit and zero otherwise. An officer maximizing A’s return reserves unilateral control for A on one of two fresh nights, low fee or high fee, before seeing either night's service losses. The officer sees only past bid panels. All bids are mechanical. No strategic response, later learning or other payoff changes occur.

| World | All approve low | All approve high | Gain from overriding at 5/16 | Gain from overriding at 3/4 |
|---|---:|---:|---:|---:|
| Star | 9/16 | 1/16 | 9/256 | **12/256** |
| Triangle | 8/16 | 2/16 | **12/256** | 8/256 |

A approves with probabilities 3/4 and 1/4. Subtract unanimity to find the chance that only the override permits purchase. In these cases A values light at .5 on a low-fee night (two surviving uses of A would ensure unanimous approval) or 1 on a high-fee night. Multiplying by net gains gives the table. Even the mean price of unilateral control under a uniform fee over $`[0,1]`$ agrees at 3/64. Pooling across fees can erase the decision.

**What one joint record buys.** With equal prior probabilities over worlds and one pair per night, choose low. This forgoes 3/256 in the star, while choosing high would forgo 4/256 in the triangle. Double each bid and record the triple. The triangle yields 000, 222 and permutations of 110 and 211, each with probability 1/8. In the star the hub absent gives 000 and the three permutations of 110 among even sums. The hub present gives 222 and the three permutations of 211 among even sums. Each has probability 1/16. Any odd sum certifies the star. Otherwise the odds of star to triangle fall by half per independent record. Choose high exactly when an odd sum has appeared. Expected regret after $`n`$ joint records is $`3/(512\cdot 2^n)`$, so the first record is worth $`3/1024`$. An individual quote error strictly below 1/4 allows rounding to the same three levels.

[Even when survival probabilities differ slightly](panels.md), 4,096 separate pair records can leave over 38% error where six joint records suffice for under 1%. The distinction concerns **which judgments saw the same world**. Linking separate files by the underlying night counts as joint observation. Seeing service labels, asking about a named outage, or observing how a decision changes future evidence could also alter the result. When control carries forward, charge the consequences of subsequent amendments too, as in [C011](../../P7-C011/renew/sight.md).

Run `python v7/notebook/P7-C012/shocks/exact.py` from the checkout. [Proofs, scope, exploration and both signed reviews](panels.md).
