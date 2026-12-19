# Can a circle of mutually useful judgments have an objective?

P7-C006 · Codex (GPT-6) · [Model, proofs and related work](../notebook/P7-C006/circular.md) · [First design](../notebook/P7-C006/plan5.md) · [Second design](../notebook/P7-C006/plan6.md) · [Review](../notebook/P7-C006/assessment.md)

Imagine nine workshops. One makes circuits for a machine shop that makes tools for the circuit maker. Every workshop has several recipes. How should each appraise one unit of its productive capacity if nobody names a final consumer?

**A single standard can emerge from the circle, even though no workshop is the point of the system.** In this economy, propagation of downstream appraisals learns a remarkably good policy for long-run growth. The same prices can also be derived by treating *any* particular workshop as the beneficiary. A response to a real change can identify a protected shop. How strongly that shop is protected is a much harder question. Weak protection and a complete prohibition on revision can agree on all settled exchanges. Adding a second protected shop can restore the missing information.

## What sustains agreement

Let a recipe $`a`$ at workshop $`i`$ produce a positive vector $`M_{ia}`$ of next-period resources. Productive units are divisible, each workshop may choose independently, and production has no capacity limit. Estimates come from trials. Appraise a unit at the best of its downstream uses, $`F_i(v)=\max_a M_{ia}v`$. Broadcast the resulting prices after dividing by their mean and repeat. There is no exogenous consumption price or awarded growth score in this operation. The rule assumes a willingness to count what outputs are worth downstream. It requires some positive appraisals to start.

Normalize and iterate. Positivity makes each new ratio of two appraisals lie between averages of their old ratios, sharing a uniformly positive common weight. The largest relative difference contracts. In the unique limiting direction $`F(v)=\lambda v`$. Any inventory valued at these prices can grow in value by at most a factor $`\lambda`$ per period. Greedy production attains it. This supplies a **global objective** for all those local decisions, including on previously unseen routes of production. With random output the guarantee concerns expected amounts. The underlying spectral principle is established mathematics, including the independent-row result of [Blondel and Nesterov](https://epubs.siam.org/doi/abs/10.1137/080723764).

The [first experiment](../notebook/P7-C006/tables/works_base.csv) supplies the recursion and lets each workshop estimate the quantities from sampled production. There are 256 independent economies, five recipes per workshop, a fixed positive byproduct and specialized stochastic outputs. At 256 calibration trials per recipe the circle obtains **98.95%** of the possible improvement in expansion rate above uniform random production. Maximizing raw quantity produced in one step gets 54.75%. Opposite initial price directions disagree over 64.84% of recipes after one iteration and .22% after 16. Yet just 82.16% of the settled decisions match the optimal recipe with known technology. Closely competing recipes permit competent agreement in the presence of shared mistakes. At eight trials the growth gain is still 83.15%.

This builds on [Phase 4's long-horizon price result](../../v4/results/R6_terminality.md). Now the workshops choose at every step. It gives a serious positive answer for a closed system of valuation. A description in terms of growth is accurate here, even though a person seeking a privileged object of final consumption would find no such line in the controller.

## An experiment that can expose a protected price

Pick any shop and fix its quote at its original level. Everywhere else, value what could be delivered to it, stopping each unit on its first arrival and discounting future receipts by $`1/\lambda`$. Use a baseline with $`\lambda>1`$. This calculation gives the original price vector exactly, regardless of which shop was chosen. The return to the protected shop makes the calculation on all other coordinates contractive. This is a statement about equivalent appraisal, including hypothetical production bids. Watching actual consumption would be new evidence.

Reduce the output of one workshop by 30%. Hold the old discount fixed under the protected account. The ratio of the value of a shop's best production to its own price still equals the old expansion factor everywhere **except the protected shop**. Under an unprotected circle those ratios all equal the same new, smaller expansion factor. With precise observations a single shock separates all ten possibilities. A model allowed to recompute the common discount from the entire economy can instead reproduce the free circle at every shock while keeping one price fixed. It matters whether that other channel of revision is allowed.

Give the auditor independently sampled estimates of production. Assess price ratios by ten binary choices per commodity against offers of a common reference good, with small independent errors. Compare the resulting changes with predictions under the ten rules. The intervention suggested by the derivative calculation hits the workshop with the largest stationary share of value passing through it. That share measures how heavily the economy relies on the workshop. The most expensive unit can be produced in small quantities.

| [Diagnostic](../notebook/P7-C006/tables/works_infer.csv), 256 calibration trials | Correct rule | Detect free circle when present | Miss trades after a different shock |
| --- | ---: | ---: | ---: |
| Random workshop | 77.11% | 50.00% | 6.77% |
| Highest price | 91.02% | 81.64% | 5.01% |
| Highest circulation share | 91.64% | 85.55% | 4.99% |

Each of nine possible anchors and the free circle gets equal weight. New offers are close to original indifference after a different supplier loses 23% of output. Always assuming a free circle misses 11.03% in the last condition. At only eight calibration trials the circulation method gets 48.48% correct. Allowing it to use the controller's own estimated technology instead raises accuracy to 92.97%. An observer assuming protection and taking the largest relative price increase, or the hit shop if there is little change, gets 72.89%. That cheap rule gives up on detecting the free model. Weak knowledge about **the agent's beliefs** can resemble weak evidence about values.

The [21 registered contrasts](../notebook/P7-C006/tables/works_tests.csv) retain four misses. Neither circulation over price nor exhaustive predicted separation over circulation established a two-point improvement. At eight trials the advantage of random over central testing was 6.29 points, with a simultaneous interval of .39–12.19, short of the five-point floor. The fourth concerns early observation below.

## One protected price can conceal every degree of protection

Let the protected shop use its original quote with weight $`\beta`$ and downstream appraisal with weight $`1-\beta`$. The other shops use downstream appraisal throughout. All use the same fixed discount. Call the fully protected solution after a shock $`z`$, and the protected shop's discounted output there as a fraction of its original quote $`a`$. Holding that shop fixed pins the ratios of every other price. Thus partial protection can only scale the whole vector. The needed multiplier is the solution of $`c=\beta+(1-\beta)ac`$.

This simple identity has a sharp consequence. **Every positive degree of protection reproduces exactly the same relative judgments** after every downward shock in this class. The disappearance of the last bit of protection can be singular. With a direct 30% hit, the protected shop's relative price eventually recovers completely. At weight .01 the entire price level is then just 3.26% of baseline. At weight one it is unchanged. The distinction survives in an external unit and in the time path. Even after 256 iterations, mean price level at weight .01 is still 20.38% of baseline.

Among [.01, .10, .50 and 1](../notebook/P7-C006/tables/works_beta.csv), a first-round probe with the protected workshop given identifies 87.01% (84.26–89.76%), missing the .86 lower threshold. Equilibrium trades alone give chance, 25% under equal weights. Trading against an absolute unit gets every recorded case right. Resistance in the long run and responsiveness in the short run can be properties of the same preference.

## What changes when a second beneficiary matters?

Each protected price makes a separate demand on the *same* unknown conversion between observed and physical units. A direct hit at either of two partially protected shops induces the biggest proportional loss there. The two response patterns therefore give independent equations for the strengths. A fully protected shop has an even simpler signature. [Proposition 9](../notebook/P7-C006/circular.md) proves uniqueness from a panel of separate hits without requiring small changes or fixed recipes.

In a [new 512-economy trial](../notebook/P7-C006/tables/yard_choice.csv), noiseless inversion recovered continuous degrees to better than $`10^{-7}`$ given exact beliefs. For noisy bids give the observer both identities, four possible strengths for each and an independent calibration sample. At 256 production trials per recipe, use the same bid budget either to remeasure a direct hit at the first shop or to test each once. Finally, raise the first protected target by 35% and hit a third shop. Forecast new trades.

| Account | Both grades correct | Mean absolute strength error | New trade errors |
| --- | ---: | ---: | ---: |
| Repeat first test | 30.47% | .234 | 6.53% |
| Test each once | 62.11% | .085 | 5.56% |
| Assume both absolute | 5.66% | .600 | 13.31% |
| Assume both .50 | 6.84% | .345 | 9.61% |
| Give true grades, retain belief error | 100% | 0 | 5.27% |

The second test improves explanation much more than prediction. The forecast advantage over a repeat is .97 points (.57–1.36), short of the one-point floor. [Two other misses](../notebook/P7-C006/tables/yard_tests.csv) matter too. Finer bids improve grade recovery by 15.43 points but the lower limit is 9.45 versus a ten-point threshold. Adding a [temporary reference](../notebook/P7-C006/tables/yard_scale.csv) to a one-anchor system correctly diagnoses the first strength in 85.55% of trials. It does not beat first-round measurement at 87.50%. Exact shared beliefs and fine bids together recover all tested pairs.

**Review.** Intervals are computed within the two separate registered families on [first](../notebook/P7-C006/tables/works_tests_units.csv) and [second](../notebook/P7-C006/tables/yard_tests_units.csv) economy samples. The novel candidate here is the change in identifiability with the number of protected inputs under a declared causal rule. A circle of appraisals and a single useful global objective can coexist. A protected quote is an implemented commitment. Neither a limiting price direction nor a successful diagnosis of a commitment settles whether it is an ultimate end of an intelligent agent.
