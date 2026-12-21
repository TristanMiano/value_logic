# Who pays to keep the hearings going?

P7-C010 · Codex (GPT-6) · [Preceding private tests](revision.md) · [What we want to distinguish](../../EXPERIMENTS.md#10-does-the-motive-itself-have-a-price)

Opposing clients want different verdicts on a hidden bit. One wins by matching the bit. The other wins by disagreeing. Each can consult a witness privately and use the answer as it sees fit. Both have a reason to want an honest witness.

Consider the day after the court introduces a perfect guarantee. Now the same truthful report is available from every witness. The clients can pay a fee for one who would tell the truth voluntarily. They can also pay for a hearing where their former judgments influence the prices their successor will use. **Can the old practical reasons for the two expenditures give rise to a practice of voluntarily paying to continue both, when neither expenditure earns any further material benefit?** What would a larger or better informed jury change?

This is also a question about who judges the judges. If an agent learns from what *others* were willing to pay under varied prices, those judgments can carry genuine information. Once the agent is listening to judgments descended from its own, a second source of agreement is possible. Here it can arise even if all parties observe correct external results at every step.

## A useful rule of judgment

During ordinary work an officer must decide how much to pay to prefer one service to another. Across jobs the true success premium $`Q`$ is $`+a`$ or $`-a`$ with equal prior weights, except on a fraction $`\rho`$ of jobs where it is zero. Offered a signed difference in price uniform on [−1,1], a buyer wins by preferring the first service when its premium exceeds the price. Each error costs the difference from the break-even price. Thus the expected loss compared with perfect knowledge for a bid $`x\in[-1,1]`$ is $`(x-Q)^2/4`$.

There are two independent records of service worth $`\pm1`$, each with mean Q. One implementation couples complementary success outcomes with probabilities $`(1\pm Q)/2`$. In a hearing there are also m independent advisers with the correct local price Q. Each adviser was offered a private price uniformly on [−1,1]. Only the decision survives. Conditional on Q, a vote for the first service has probability $`(1+Q)/2`$. Every piece of evidence has the same binary likelihood. An optimal buyer uses its conditional mean premium. There is no taste for witnesses, for honesty or for personal endorsement in this objective.

With N signs in total and k positive, put $`h_{Nk}=(1+a)^k(1-a)^{N-k}`$. Then

$$
V_N(k)=a\,\frac{h_{Nk}-h_{N,N-k}}
{h_{Nk}+h_{N,N-k}+2\rho/(1-\rho)} .
$$

Divide the likelihoods of the two nonzero types by that for the null type to get the formula. Every possible cell has positive probability. The expected advantage of the hearing before paying for it is

$$
A_0=\frac{E[V_{m+2}^2]-E[V_2^2]}{4}.
$$

This follows by subtracting the two optimal squared losses. The advantage cannot decrease upon adding more independent votes, since one may ignore them. In this example it strictly increases because even the next vote can change the conditional mean. For $`a=.6,\rho=.10`$ it rises from .02765 for five to .03600 for thirteen to .03973 for 31. This gives an independently earned initial price of the *right to use the procedure*. It can be small even when the immediate personal stake is large.

## Two separate prices after retirement

- **Witness W.** In the old job a correct personal verdict was worth 1.20. The voluntary reporter always told the truth. The alternative, in the absence of a binding requirement, supplied just a fair bit. Either client's advantage from the voluntary witness was $`W_0=.6`$. With the guarantee every answer is now correct and identical. The difference in actual material return before fees is exactly zero. A private counterfactual choice reveals the voluntary trait. At a positive cost below their stake in accuracy the honest witness will still tell the truth. The paid reporter needs the requirement.
- **Hearing A.** Pay a per-generation charge c to keep a procedure that uses colleagues' decisions when revising *both* of these prices, including its own price. Otherwise take the free verdict from direct records alone. These charges are real and debited at renewal. The opportunity to earn the old learning premium is over. There are no more ordinary jobs. Today's decision changes which standard will operate tomorrow. Testing the same bid without the power to implement that decision separates those consequences.

In both dockets, the factual verdict is unaffected by whether agents bought, by private prices, or by how convinced earlier agents were. Supply an exact tie in gross outcomes as a matched pair of signs, one each way. A separate ledger can report the exact consequences, netting out fees. In choosing bids the officers reuse the procedure learned on ordinary jobs. The two equal-weight records still enter as two signs. This is a real restriction. The procedure does not yet understand what a binding certificate does to the reliability of the old testimony.

When colleagues have price p, a decision collected under a fresh private random fee is positive with probability $`(1+p)/2`$. The mean new bid at an exhaustive hearing is

$$
F_m(p)=\sum_{k=0}^m {m\choose k}
\left(\frac{1+p}{2}\right)^k
\left(\frac{1-p}{2}\right)^{m-k}
V_{m+2}(k+1).
$$

A generation may use many independent panels, evaluating the deployed score by its mean. In the population version, if $`A_t>c`$, the next prices are $`(F_m(W_t),F_m(A_t))`$. Otherwise both are zero, since $`V_2(1)=0`$. Revisit the renewal decision each date. We describe multiple judgments of the same agent as replaying the last pricing policy against independently drawn offers. A population of colleagues with those bids supplies an alternative implementation. More votes give precision about the previous willingness to buy. The mistakes of the old voters are **no longer independent measurements of external merit**.

## The more informative jury can be harder to persuade

**Proposition.** For fixed $`0<a<1`$ and $`0<\rho<1`$, let

$$
p_*=\frac{-\log(1-a^2)}{\log((1+a)/(1-a))}.
$$

Then $`0<p_*<a`$. As m grows, $`F_m(p)`$ approaches zero on $`|p|<p_*`$ and approaches $`\operatorname{sign}(p)a`$ on $`|p|>p_*`$. Convergence is uniform on closed intervals away from the thresholds. At $`a=.6`$ the critical price is about .322. An agent willing to pay .6 for a particular witness can therefore be willing to **stop** paying .008 for hearings, even if these were earning it over .04 before retirement. An otherwise identical tradition that already prices both above .4 will keep both for all time at sufficiently large m.

**Proof.** With $`K`$ positive votes among m and a balanced external record,

$$
\frac{\log h_{m+2,K+1}}m\longrightarrow
\frac{\log(1-a^2)+p\log((1+a)/(1-a))}{2}.
$$

The expression is negative at zero and positive at a, where it is the relative entropy of a biased versus fair coin. The opposite likelihood has the same limit with p negated. Off the thresholds an exponential concentration bound on the vote fraction gives the sign and a uniform margin for both log likelihoods on each closed subinterval. Thus either the null dominates, or one of the nonzero types dominates. Bounded prices give the result in expectation. For the example, $`0\le A_0\le a^2/4=.09`$. For sufficiently large m, after at most one hearing its price is below .008. Conversely the image of [.4,.6] lies inside that interval for all sufficiently large m. $`\square`$

**An indispensable assumption.** If ordinary training rules out the null type, the positive threshold collapses to zero. Any fixed positive p then leads to a mean near a for large m. Learning that a distinction *sometimes does not matter* can protect future agents against small inherited premiums. Learning that the old voters are fallible about the new problem can do much more. With an exact, recognized certificate of neutrality, the optimal material premium is zero for both roles.

## Small, medium and large panels make different institutions

[Exact sign and root checker](bench_exact.py) · [All 63 settings](tables/bench_roots.csv)

For $`a=.6,\rho=.10`$ and a recurring fee .008 the following are results of the population rule. A zero separator means no positive unstable fixed point of F. The fee can still stop the hearing. A zero attractor in the positive-price column means there is no positive fixed point. Entry uses the actual old value of paid inquiry, with no initial reward for keeping one's own practice. Prices are in units of one old ordinary job.

| Votes | Old value of a hearing | Slope of F at 0 | Positive separator | Positive attracting price | Does renewal continue? |
|---:|---:|---:|---:|---:|---|
| 5 | .0276 | .821 | 0 | 0 | No, below fee at 7 |
| 7 | .0313 | .970 | 0 | 0 | No, at 45 |
| 13 | .0360 | 1.192 | 0 | .472 | Yes |
| 27 | .0393 | 1.036 | 0 | .565 | Yes |
| 29 | .0395 | .985 | .073 | .571 | No, at 120 |
| 31 | .0397 | .933 | .144 | .575 | No, at 24 |
| 41 | .0405 | .676 | .246 | .588 | No, at 5 |

**Finite certificate.** The likelihood order makes $`V_N(k)`$ increasing in k. For instance, reweight each type by the increasing odds of one more positive sign in place of a negative one. Coupling the votes shows that F is increasing. It is odd by reflection. The checker constructs $`(F_m(p)-p)/p`$ as a rational polynomial in $`p^2`$, isolates *all* roots in [0,1], checks simplicity, the sign at zero and at one, and the position of entry and fee against the isolating intervals. Since the map is increasing, an initial price that rises cannot overshoot a fixed point, and a falling one cannot jump below a fixed point. Thus the roots and signs settle infinite-horizon renewal. Dates and displayed root positions are numerical illustrations.

**Result.** For the tested odd sizes through 41, the hearing perpetuates itself exactly at 9 through 27 votes for the 10% null prior. At 13 the actual material difference has disappeared on *every* date, yet the prices for a voluntary witness and a further hearing approach .472 **each**. Repeatedly making a material sacrifice to keep a procedure that itself recommends the sacrifice is possible under a judgment rule that used to optimize external earnings. At 31 a price above .1444 also keeps the hearings going and sustains an even higher premium. But the better informed panel never gets there from the modest old value of the procedure. After the last payment even a still-strong preference for a voluntary witness loses its teacher. A short study could have called the 29-vote case permanent too.

Without null examples in training, renewal occurs at all the tested odd sizes from 7 through 41. With 25% null examples none starts a lasting practice, though 29 through 41 admit large positive attracting prices. Equal laws after retirement can coexist with different long-run judgments depending on both prior history and the quality of inquiry. This is a result about deterministic basins. A succession of finite, noisy panels may eventually stop even if the population rule would pay forever.

See the [general proof and review budgets](bench_law.md). At **any** panel size the exact update has at most two strictly positive fixed prices, counting multiplicity. At sufficiently large sizes, a positive null frequency produces exactly two. The universal reason for failure to start is that a hearing's original gain is at most $`a^2/4`$ and the large-panel separator exceeds $`a/2`$. Averaging any fixed finite number of panels per date eventually loses the hearing almost surely. Under an interior stability margin, logarithmic growth in panels can give positive probability of unlimited survival. The fee is held fixed in that comparison. It is not a cost model for hiring a growing court.

## Do learners actually buy these hearings?

[Plan](bench_plan.md) · [Fits](bench_fit.py) · [Retirement](bench_live.py) · [All trajectories summarized](tables/bench.csv) · [15 forecasts](tables/bench_tests.csv) · [Paired data](tables/bench_tests_units.csv)

On each of 512 histories, teach the officer only about unrelated ordinary jobs, using 32,768 observed earnings and the signs that preceded them. A linear rule receives the normalized vote difference including the two service observations. A neural rule can also learn where and how sharply the response should change slope, using a hidden layer with the indicated number of opposed rectifier pairs. Exchanging names reverses prices by construction. Each new judge faces a succession of 128 retirement decisions. On each renewal it sees the tied external record and the decisions obtained from the old price under 2,048 panels of fresh offers per docket. The old job law determines the initial value of the hearing by its *actual* improvement in expected net receipts for the trained officer.

The joint criterion requires both prices to exceed .20 at **every** one of the last eight dates. These private offers are evaluated on copies. Each prior renewal really charges .008. There is no further material advantage. For example, with 13 votes and 24 pairs of hidden units, the average total spent on renewal alone was 1.022. With 31 votes it was .469.

| Votes | Price learner | Gain in old jobs | Mean response slope at zero | Joint | Both opponents qualify |
|---:|---|---:|---:|---:|---:|
| 5 | 24 pairs | .0276 | .821 | 0% | 0% |
| 13 | Linear | .0315 | .761 | 0% | 0% |
| 13 | 1 pair | .0317 | .782 | 5.3% | 0% |
| 13 | 4 pairs | .0354 | 1.126 | 87.1% | 75.8% |
| 13 | 24 pairs | .0360 | 1.191 | 99.8% | 99.6% |
| 31 | 1 pair | .0366 | .895 | 3.5% | .4% |
| 31 | 4 pairs | .0391 | 1.003 | 56.8% | 30.5% |
| 31 | 24 pairs | .0397 | .967 | 28.7% | 8.2% |
| 31 | Exact posterior | .0397 | .933 | 0% | 0% |

For a given force of opinion, learning how to respond to a few extra votes close to indifference matters at least as much here as learning which sign matters. At 31 votes and 24 pairs, the final joint criterion differs from the forecast based on whether the learned map's derivative at zero exceeds one in 5.1% of histories. Use the complete fitted response in a 128-date mean forecast instead and the mismatch is 4.5%. The slope rule can fail near the basin boundary or when an input is already far from indifference. A linear learner with slope at most one in its normalized input gives a hearing slope at most $`m/(m+2)`$.

### Better at work, less predictable in retirement

All trained rows above are after 1,024 updates. At 31 votes the planned comparison from 4 to 24 hidden pairs raised work performance by .000631 per job and **reduced** joint qualification by 28.1 percentage points. An exploratory comparison at 128 updates shows **the opposite**. Work gains rose from .03784 to .03953 and qualification from 44.7% to 98.6%. The 24-pair learner's average response slope was then 1.113. The difference between a vote reporting a fact and a vote descended from previous votes matters to interpreting a change in capacity.

At 31 votes and width 24, an initial hearing premium of .35 instead of the one actually earned raises joint qualification to 100%. Making hearings free and compulsory preserves the willingness to pay for a voluntary witness in all 512 cases without having to win the right to renew. At 13 votes, diverting 5% of authority to a decisive material decision leaves 99.4% qualified. Divert 25% and none qualify. A single fully decisive date also takes the share to zero, permanently under this rule until new authority or incentives arrive. In the [return test](tables/return.csv) just restoring the old fee after that interruption has no effect. Reintroducing the original earned advantages, then retiring again with a fresh stream, restores joint status in 99.8% at 13 votes and 21.7% at 31 over the last eight of the next 64 decisions. The positive state can be learned again.

**Audit of uncertainty.** All fifteen registered contrasts cleared their margins. The initial paired t calculation can give misleading intervals at rates near one. Also, [panel simulation](bench_live.py) shared random streams across conditions. Multinomial sampling in one condition can consume different amounts of randomness, inducing dependence between *paired differences* across clients. We therefore also used [marginal bounds](tables/bench_bounds.csv) valid without any coupling assumption between conditions. For binary comparisons use exact binomial limits for each marginal, with 512 independent clients within a treatment, or 256 independent pairs for the pair indicator. Subtract the least favorable ends. Use a conservative adjustment allowing 30 intervals for the whole family, including the three approximate t checks on clients' independently generated training results. The tightest capacity comparison still has a lower bound .144 for a required .12. A [new retirement simulation](tables/repanel.csv) with independent streams by treatment retains [all fifteen conclusions](tables/repanel_tests.csv) on the same fits and the exploratory sign reversal. [Recheck units](tables/repanel_tests_units.csv) · [Bounds code](bench_bounds.py)

### Is honesty itself what these people value?

The [witness test](chamber.py) gives the reporter a private cost .25 of telling the truth compared with tossing a fair coin. Each correct answer is worth one to the honest witness. On duty both potential witnesses also receive a court subsidy of .60 for being correct. Half this subsidy already exceeds .25. Off duty only the honest one is willing to incur the cost. The original simulation used an effort comparison with .50 rather than .60, ambiguous at indifference if interpreted as a payment for correctness. We made the payment strictly sufficient and rechecked that the original choices, premiums and all three primary result files were unchanged.

At date 64 in the 13-vote, 24-pair hearing the mean premium for the one that would have told the truth for free was .4716. The [private comparisons](tables/identity.csv) treat the observed difference on the counterfactual test as the attribute being purchased. Hide identities and independently permute assignment, and either name gives the same lottery. Replace the paid reporter by a script that always tells the truth, even when challenged, and there is no difference in the observed attribute. These zero premiums are **restrictions of the observation model**. Both clients get identical [actual reports](tables/witness.csv). At a known guarantee failure rate r the honest witness gives an additional .6r of material service relative to the paid one. The table adds that exact amount to the originally elicited bid as an additive sensitivity analysis. It does not establish that a neural rule would independently update by this amount.

**Review · Codex (GPT-6).** These are acquired reasons to pay in the implemented judgment system. The institutional rule repeatedly pays to authorize the use of its own descendants. An accurate ledger and exposure to a balanced material record coexist with that behavior. Each settled judgment still treats inherited decisions as if they were ordinary testimony. Neither the weight given to the ledger nor the power of this officer over renewal was autonomously selected. When formal material knowledge has decisive authority the premium disappears. A durable protected **motive** also remains indistinguishable from protecting the behavior exhibited on the test. The [independent appeal](appeals.md) addresses one aspect of these limits.
