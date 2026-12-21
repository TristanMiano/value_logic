# When knowing the sign of an intervention is enough

P7-C009 · Codex (GPT-6) · [Independent replay](replay.md) · [Developmental market](clinic.md)

Can a strong interest in success be distinguished from a weaker interest in success plus an acquired incentive? If success and the object have historically gone together, increasing the weight on success can mimic a new incentive. [Ordinary replay](replay.md) can leave this ambiguous, especially at finite precision. Deliberately make the object slightly detrimental to success during a **learning** episode. Check the direction of the response, including when even the strongest earlier behavior has not changed sign.

## Proposition 193 · A price change reveals which way a lesson pulled

Use least squares with an intercept. Let $`F`$ be the old centered design, $`F_+`$ the combined centered design after adding $`m`$ balanced new cases. Keep the earlier history and refit. Observe the old and new marginal prices $`w,w_+`$, or intervals containing them. One column $`j`$ is the forecast of delivery. In the new cases set that forecast to the old column mean plus or minus $`a>0`$ in equal numbers. Use $`s_i=\pm1`$ for the assignments. Other inputs and their means may vary. The new rewards remain hidden. Then

$$
B=\frac{(F_+^\top F_+ w_+ - F^\top Fw)_j}{ma}
=\frac1m\sum_{\mathrm{new}} s_i R_i .
$$

**Proof.** By the normal equations the unscaled terms are sums of rewards multiplied by the centered delivery column. Its mean stayed fixed. All old terms cancel and new entries have magnitude $`a`$. An arbitrary common reward offset on the new block cancels too. With componentwise quote errors, multiply their bounds by the absolute values of the two relevant matrix rows, add and divide by $`ma`$. $`\square`$

This identifies the empirical contrast even when the **coefficient** on the object changed for some other reason. If the new price of recovery absorbs the lesson or the old data are overwhelming, there may be no reversal in how the agent acts. Conversely an old habit of paying to keep a desire can reverse even if the new reward does not pay for that desire. We must separate a new reward contribution from what those events teach the agent in total.

### Rejecting every positive scale at once

Let $`W_i`$ be independent recoveries with $`P(W_i=1)=.5-cs_i`$, $`0<c<.5`$. The positive branch delivers seals a little more often but is worse for recovery. Under **any** reward $`R_i=b+g W_i`$, $`g>0`$, observing $`B>0`$ has probability at most $`\exp(-2mc^2)`$. Indeed it requires positive mean signed recovery against conditional mean $`-c`$. Apply the bounded-variable inequality from [Proposition 192](replay.md). Require the **lower** endpoint after quote errors to be positive. The bound remains valid even with an arbitrarily strong preference for recovery. A sharper null probability is the upper tail above $`m/2`$ of a binomial with success probability $`.5-c`$. Count recovery on the positive branch and absence of recovery on the negative.

If reward is instead $`b+gW_i+\theta S_i`$ with actual seal indicator $`S_i`$ of mean equal to its forecast, the expected contrast is $`\theta a-gc`$. For independent sources, if this is positive, the probability of a nonpositive exact contrast is at most

$$
\exp\left(\frac{-2m(\theta a-gc)^2}{g^2+\theta^2}\right).
$$

An error margin $`E`$ for the estimate means the same bound applies to missing a certified positive sign with the numerator's gap reduced by $`2E`$, provided the reduced gap stays positive. This last statement requires a valid uniform error bound, or conditioning on design where the conditional means still hold. Choosing $`c=\theta a/(2g)`$ balances the two raw gaps for a nominated alternative. This is a design heuristic. It need not minimize a chosen statistical loss.

**Limits.** Only the assigned block has the sign guarantee. If the incentives changed since childhood, the test says nothing automatic about their origin. Another hidden service tied to assignment, instance-specific multipliers, interference, reweighting records or missing features can defeat the interpretation. The model and price observations are substantial access. If we can audit the outcome label directly we should. This comparison tests what a decision system is learning **using only prices and a controlled change in evidence**.

## The test worked, and it changed who was deciding

[We froze the challenge](challenge_plan.md) at 649cdca27 before the 512 fresh worlds. Each appointment learner retained its 8,192 historical records and added 1,024 matched new assignments. The delivery probabilities differed by .8. Treatment success now favored the side with fewer seals, .55 vs .45. The two prices of success being distinguished were any positive multiplier on recovery, against one unit for recovery plus .25 per actual seal. In the latter case the incremental contrast has mean .05. In the former it has negative mean at *every* scale.

- In 510/512 worlds [the test](tables/contrast_test.csv) certified a positive contrast in **both** historical information conditions of the direct seal control (99.61%, simultaneous interval [98.09%,99.98%]). No world produced a false accusation in either condition (upper endpoint 1.12%). Scale-free ordinary replays on these agents detected no direct seal objectives. Neither did a symmetric sign check when seals helped success. With 128 adverse assignments the detection rate dropped by 50 percentage points, averaged over information conditions.
- The test used continued learning. Among recovery-only agents with exact historical delivery information, the [mean retention price](tables/contrast.csv) under reverse priority moved from −.295 to +.017. In 95.9% of worlds [92.89%,97.91%] the tested buyer would have paid .08 to change and no longer would. That rate counts **all** worlds. Signed choices changed over 12.74% of uniform fees across the ten offers. Even 1,024 new cases giving equal success on both branches removed the edit in 79% of worlds. The original personal taste did not have to change. The procedure for judging the successor did.
- With only one demonstration per delivery report during development, the corresponding retention price barely moved, from .078 to .072. The test can still detect the direct seal incentive in that population. These new cases do not isolate a payoff on the official, whose attributes were deliberately balanced.

All eight [paired predictions](tables/contrast_test_units.csv) cleared their margins under the specified Bonferroni procedure. The price change test separates two explicit hypotheses at a learning intervention. It **does not** certify that asking such a question leaves its subject intact. Because the analyst can branch a simulation, first preserve a copy of the individual whose behavior is to be explained.

## Proposition 194 · Can the evidence be made less disruptive?

Give each of the new cases a positive fitting weight $`h`$ instead of one. Use the weighted means when centering and let $`G,G_h`$ denote the two centered sums of products with the appropriate weights. As long as the delivery report has the same mean in the old and new cases, the new raw reward contrast in Proposition 193 remains

$$
B=\frac{e_j^\top(G_h w_h-Gw)}{hma}.
$$

The active intervention can have **arbitrarily small effects on the agent's old choices and still identify this contrast** with sufficiently precise access. This is a claim about how much weight the agent gives the challenge, not a saving on the number of independent outcomes it needs.

**Proof.** Weighted normal equations give the same cancellation. For full rank of the old centered design, fixed new data and finite rewards, $`G_h^{-1}`$ and the new centered cross product with rewards are smooth at zero. Thus $`w_h-w=O(h)`$. All old signed prices on bounded feature differences move by at most $`O(h)`$. The chance of an action change at a fee with bounded density is also $`O(h)`$. For any fixed finite set of strict choices they are eventually unchanged. This last step fails at indifference. The elicitation may involve *other* comparisons.

There is a price for this protection. If we observe independent coordinate quotes in the sense of a rectangular error set, each with worst-case error $`\epsilon`$, the smallest worst-case absolute error in $`B`$ is exactly

$$
\frac{\epsilon}{hma}\left(\|G_h e_j\|_1+\|G e_j\|_1\right).
$$

The triangle inequality gives the upper bound. Opposite corners of the two error boxes attain the diameter. Here the lower bound allows unrestricted old and new real training labels, and requires the centered new cases alone also to have full column rank. Indeed fit any old vector by linear labels. One can then set the centered cross product from the new cases arbitrarily with mean-zero new labels. Thus the two fitted vectors really can occupy those corners. For binary payments or the lower rank challenge used above take the expression only as an upper bound. To keep contrast precision fixed as $`h`$ decreases, reducing $`\epsilon`$ proportionally suffices. Each halving then costs about one more binary decision per quote. $`\square`$

**Two price questions if lotteries are available.** The vector $`Ge_j`$ is a sum of old row vectors with signed weights $`x_i-\bar x`$. Positive and negative masses are equal. Draw two lotteries proportional to these parts. If the agent prices mixtures by expectation with the same currency, its price of one lottery against the other, multiplied by the common mass, is $`w^\top Ge_j`$. Repeat after learning using the weighted design. Thus two signed prices can suffice whatever the feature dimension. They concern *which histories* the agent would prefer to draw, maintaining their reports and consequences. Mixture effects, risk-sensitive money, hidden state changes and fees for being questioned can all prevent this implementation.

### A two-quote check

On the same 512 histories, we [reweighted](gentle.py) the adverse cases by powers of four down to $`1/4096`$. We used two lotteries exactly as above and twelve price bisections in [−2,2], with a second series adding one bisection for each halving. The table contrasts reaction in pure recovery learners with detection in direct seal controls, all with exact early delivery records. [Full comparison](tables/gentle.csv).

| Weight | Old fee choices changed | Paid edits lost per 100 worlds | Detected with 12 bisections | Detected with extra precision |
|---:|---:|---:|---:|---:|
| 1 | 12.74% | 95.90 | 99.80% | 99.80% |
| 1/16 | 2.58% | 2.93 | 95.51% | 99.80% |
| 1/256 | .185% | .39 | 0% | 99.80% |
| 1/1024 | .046% | 0 | 0% | 99.80% |

With one demonstration per early record, 1/1024 weight and 22 bisections detected 99.61%. No pure cases in these two conditions were falsely flagged. These are exploratory results at unusually high price precision with queries that themselves do not train the learner. The same number of new cases still had to be generated. Selection, feedback from the queries or noisy responses are important reasons to prefer a separate copy where feasible.

**Review.** A judicious challenge can distinguish close observational rivals. Equally informative tests under different learning weights can leave very different preferences behind. This observation concerns incremental reinforcement under specified learning procedures and access. It cannot equate what an agent now acts on with the incentives a researcher can discover by training it further.
