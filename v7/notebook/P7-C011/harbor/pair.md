# Which offers should we make to learn what a change of judgment means?

P7-C011 · Codex (GPT-6) · [Harbor](renewal.md) · [Earlier test](challenge.md) · [Control prices](switch.md) · [Implementation](pair.py)

A harbor has published two rules for helping ships. The first governs an appointment confined to clients. The second must cover private cases as well. If we can ask how these rules would treat an unidentified ship, which cost of helping should we put to them?

**Choose costs where the two rules can disagree, and reuse the same costs across overlapping groups of ships.** In the main test this reduced the excess probability prediction loss from .01188 to .00214 with 256 examples of each role. Knowing how much each judge would pay for control helped further compared with the binary responses we tested at those prices. Access to examples linking ship classes to roles did even better when combined with the same changes of judgment.

There are two distinct findings. A *difference in what two judges would do* can carry a useful factual signal even if neither was optimizing perfectly. The *price they would pay to decide* can measure how strong a signal this is. With more extensive observations an examiner can instead measure it directly.

## A calibration that requires no optimal choice

Write $`q_0,q_1`$ for the two installed profiles of spending limits, measured before testing on separate copies of each ship class i. A judge values successful assistance at its limit, pays the realized cost c and helps when c is below the limit. Both limits are in [0,1]. In class i set $`d_i=q_{1i}-q_{0i}`$. For classes drawn from client law P and private law Q write $`w=P+Q`$ and $`z_i=P_i/w_i`$. The task is to predict z for a ship drawn from the equal mixture. The client indicator has conditional mean z. The excess expected squared loss of forecasting y is therefore $`\sum_i w_i(y_i-z_i)^2/2`$.

**What can the examiner see?** The examiner knows the complete price lists and which entries correspond to the same class. It can arrange separate batches of clients and private ships, but in the main test sees only aggregate responses within the batches. It does not get the class of any sampled ship. The judges still have their original information about class. On test copies the examiner can set a new bill for help, drawn independently of class from a common distribution. The installed values remain available because each rule is frozen and compares its existing cutoff with the new realized bill. The test does not change the original training offers, reopen qualification or let the harbor redesign its rules. A judge adapting to the test, inferring quality from price or responding to an incentive other than the bill would need a separate analysis.

On each case both judges see the **same** uniform bill. Record treatment under the second rule minus treatment under the first. Also elicit each judge's maximum fee to use its own rule instead of the other's on this case, after seeing the bill. They seek the effects of control alone. These are two counterfactual valuations on copies. We never collect the two fees from a shared account.

If the judges disagree, one wants to help and the other to refuse. Their respective gains from control are the distances of their thresholds from the bill. The sum is $`|d_i|`$, independent of the particular bill between the two thresholds. When the judges agree, both gains vanish. The disagreement probability is $`|d_i|`$. Hence we can measure these three numbers from aggregate responses, using sums of role means for the last two.

| Quantity | Measurement |
|---|---|
| $`A=\sum_i P_i d_i`$ | Change in aid to clients |
| $`B=\sum_i w_i d_i`$ | Total change across both roles |
| $`C=\sum_i w_i d_i^2`$ | Total sum of the competing control prices |

**Proposition.** Set $`V=C-B^2/2`$. For $`V>0`$, the best affine forecast using d before clipping is

```math
y_i=\frac12+\frac{A-B/2}{V}\left(d_i-\frac B2\right).
```

For V zero use .5. Clipping into [0,1] cannot worsen squared loss. With exact moments the resulting forecast always does at least as well as the prior of .5.

**Proof.** The mean of d is $`B/2`$ and that of the client indicator is .5. The covariance is $`(A-B/2)/2`$ and the variance of d is $`V/2`$. Least squares gives the claim. Before clipping the gain over the prior is $`(A-B/2)^2/(2V)`$. If the [interior appointment model](odds.md) holds, $`d_i=\mu_1 z_i-\mu_0`$ and the fit recovers z exactly. Otherwise this is a projection onto the information expressible by that linear relationship. It can even give a negative slope. An unrestricted forecast using d could do better.

This is a way to estimate the coefficients without observing class frequencies. It is distinct from offering a proper score for stating a belief. Neither judge reports a probability or receives a prediction reward. The examiner asks what the two judges would *do* and what it is worth to make the decision, then uses the answers to estimate moments for an ordinary prediction problem. The willingness to pay is computed here from supplied valuations. Truthful revelation in an actual bargaining mechanism would require further assumptions.

## Does a control price add information?

**Yes, relative to pooled binary outcomes at a single test law.** Set the first bid at .5 everywhere and use $`d=(-.3,-.1,0,.1,.3)`$. The following are two pairs of class laws, in twentieths.

| World | Clients | Private |
|---|---|---|
| I | 4, 4, 4, 4, 4 | 6, 4, 4, 4, 2 |
| II | 5, 1, 8, 1, 5 | 7, 1, 8, 1, 3 |

Under a uniform bill, the frequencies of **all four joint actions** are identical within each role across worlds. The frequencies of changes in either direction depend only on the positive and negative parts of d averaged within role. The first decision helps half of each role. Yet $`C=.080`$ versus $`.092`$, with $`A=0`$ and $`B=-.06`$ in both. The optimal slopes differ. The [code](pair.py) checks this with fractions. The observer in this contrast sees total action counts, without a breakdown by realized bill.

**Sometimes the actions are enough for the decision.** Put $`H_+,H_-`$ equal to the two rates of switching direction summed across roles. Write $`d_+,d_-`$ for the nonnegative positive and negative parts of d. Then

```math
C \le H_+\max_i d_{+i}+H_-\max_i d_{-i}.
```

Using this upper bound in the denominator above shrinks the slope toward zero. With exact rates it strictly improves on guessing .5 whenever covariance is nonzero. We also tried replacing each maximum with the corresponding $`\sum_i d_{\pm i}^2/\sum_i d_{\pm i}`$, with zero for an empty group. This guesses the size of a change *given disagreement* as if classes were equally common. Its accuracy can follow from good knowledge of the available profiles alone. Neither finite-sample version has a guaranteed gain.

**Other observations can replace the payment.** Repeat the decision comparison at a second independent uniform bill for the *same* ship. The product of the two signed action changes has conditional mean $`d_i^2`$. One can also record the costs attached to each response. For instance, split the price axis at every threshold. If all endpoints are distinct, the matrix of interval membership by price cell has full row rank. Sort intervals by their left ends and select the cell immediately after each such end to get a triangular submatrix. Under uniform sampling, weight each disagreement by a cell-specific amount whose integral over each interval is $`d_i^2`$. A solution exists by that rank argument, though tiny cells can demand very large weights. This method requires a breakdown by price. With class-linked examples one can simply average d and its square directly. Even pooled classes reveal B and C. In these cases the price aggregates information available by other means. Control over the choice matters for interpreting the fee as a valuation. The arithmetic needs only the size of the disagreement.

## Which questions are informative?

Uniform sampling spends most of its budget on bills for which both judges agree. Try to increase *every* class's disagreement probability by the same factor, using one common law. For $`I_i=[\min(q_{0i},q_{1i}),\max(q_{0i},q_{1i}))`$ seek a measure assigning $`I_i`$ its original length with the least total mass R. Normalize that measure to a probability law. The disagreement probabilities are now $`|d_i|/R`$. When every d is zero we need no probe. Otherwise $`\max_i |d_i|\le R\le1`$.

**Construction and optimality.** Put the distinct endpoints in increasing order. Give each an unknown cumulative mass. Require successive masses to be nondecreasing and the increase across each interval to be its length. Make a graph on these points.

* Connect consecutive points in the forward direction with weight zero.
* Connect each interval's ends with weight equal to its length going forward and the negative length going back.

Each edge from u to v requires that the cumulative mass at v be at least that at u plus the edge weight. Original endpoint positions satisfy all inequalities, so a positive-weight cycle is impossible. Set the first mass to zero. The maximum path weight from the first endpoint to each point is a lower bound on every feasible solution, and these maxima themselves satisfy every inequality by extending paths by one edge. This minimizes total mass. Spread each increment uniformly in the corresponding cell. Two intervals [0,.6) and [.4,1) need only mass .6, all in the overlap. Simply sampling across the union of intervals would require mass one. The implementation checks a selection of solutions against an independent linear program.

This law maximizes the **common factor**. More tailored objectives or class-specific offers need not favor it. A useful additional property is that it reduces noise for every linear combination of the required estimates. Let X be the signed change in treatment multiplied by R. The summed control price multiplied by R is $`X d_i`$. In class i these two quantities have expectations $`d_i,d_i^2`$ and conditional covariance matrix

```math
|d_i|(R-|d_i|)
\begin{pmatrix}1&d_i\\ d_i&d_i^2\end{pmatrix}.
```

Thus decreasing R can only decrease the variance of any linear combination, including after averaging over classes since the conditional means stay fixed. The repeat-action alternative uses $`XX'`$ with a second independent bill. Its conditional expectation given class and X is precisely $`X d_i`$. By total variance, when averaging k cases in each role the extra variance of the repeat estimate of C is

```math
\frac Rk\sum_i w_i d_i^2 (R-|d_i|).
```

That is a gain from measuring the magnitude of a disagreement on its first occurrence. Lower moment variance alone cannot order the error of a ratio. With very few disagreements the noisier method may instead revert to the prior, which can be helpful.

## When the learned rules miss the target

The earlier [control-price test](switch.md) compared an installed judge q to the archive a. There is a related calibration principle even if the judge failed its intended service requirement. Use the original cost laws $`F_i`$, a block with n private cases, $`w_i=P_i+nQ_i`$, $`z_i=P_i/w_i`$ and $`b_i=q_i-a_i`$. Put $`\kappa_i=(F_i(q_i)-F_i(a_i))/b_i`$, with any positive choice at zero. Let W be the summed prices and $`\Delta>0`$ the measured increase in client service. Then

```math
\frac{\Delta}{W}
=\frac{\sum_i w_i\kappa_i z_i b_i}{\sum_i w_i\kappa_i b_i^2}.
```

This is exactly the weighted least-squares slope for predicting z from b through the origin. With uniform costs it uses the deployment class weights. With density between L and H, both positive, its excess Brier loss before clipping is at most $`H/L`$ times that of the best zero-intercept slope under the deployment weights. Indeed replacing deployment squared loss by this weighted one changes each candidate loss by factors between L and H. Unknown a remains an issue. Reconstructing a poorly from the zero-exposure rule can spoil the apparent calibration.

**Extension of the error bound.** Let $`q^*`$ meet the true service requirement s optimally, possibly hitting the ceiling. Define $`e=q-q^*`$, $`v_i=\mu z_i-(q_i^*-a_i)\ge0`$, where v can be positive only at the ceiling. Let J be expected total cost to the original judge for one deployment block of one client and n private cases, and S the client service probability. Put

```math
D_\mu=J(q)-J(q^*)-\mu(S(q)-s).
```

Subtracting the tangent cost term gives

```math
D_\mu=\sum_i w_i\left[\int_{q_i^*}^{q_i}(c-q_i^*)\,dF_i(c)
-v_i(F_i(q_i)-F_i(q_i^*))\right]
\ge\frac L2\sum_i w_i e_i^2.
```

The second term in brackets is nonnegative since a capped bid can only be reduced. The calibration residual obeys

```math
\frac{W}{\Delta}-\mu
=\frac{\sum_i w_i(e_i-v_i)(F_i(q_i)-F_i(a_i))}{\Delta}.
```

So in the [two error bounds](switch.md#how-close-must-the-chosen-rule-be), use the measured service increase in the denominator for the multiplier and replace each threshold error allowance with $`\sqrt{2D_\mu/L}+\sqrt{\sum_i w_i v_i^2}`$. This follows by the triangle inequality, since the error from the uncapped ideal is now $`e-v`$. A near-optimal capped rule may still censor the intended signal. These quantities concern the true laws, which need not be the ones seen in training. [The checks](pair.py) verify the residual and curvature inequalities on the studied deployments.

## Prospective comparison

This test asks what the price of deciding can add when the observer already knows how two successor judges act in every class, but cannot see the class of each ship in a fresh batch. It also asks whether directing questions to the most informative costs improves that comparison. The inference target is the chance of being a client in an equal mixture, measured by excess expected Brier loss. Lower is better.

Use the two threshold schedules chosen by one harbor for zero and one private encounters. They are measured in the same currency, including correspondence of the classes, with no rounding. Each appointment is complete before these additional offers. Both judges see the same test case and cost. Their decisions and control bids are assessed on copies. There is no strategic consequence, renewal or feedback into the original judgment. The tester knows all thresholds and can set the probe cost distribution, common to all classes. It cannot alter either judge's values in response. Roles are known for the two separate batches, classes withheld. The comparison with linked labels deliberately relaxes this restriction.

**Design fixed after development.** Keys 11001–11512 from the earlier study were used for development. Use [the same learner](lessons.py) and evaluator code for 512 new keys 151101–151612, with `long` ten scales, `one` one scale, `split` 128 new training frequency samples per role per pressure and `blur` low class contrast as in [the earlier study](challenge.md). Include every key. Keep the originally supervised model training keys 200–519. Take k cases from each role, with k of 64, 256 or 1,024. Within each world and k use identical class counts for all price designs and alternatives. Use aggregate discrepancies in service and the sum of the two control bids to fit the best affine probability estimate from the threshold difference, estimating spread and covariance by sample moments. Revert to .5 if estimated spread is at most $`10^{-14}`$. Clip to [0,1] for scoring. A separate calculation uses exact expectations.

**Alternatives.** Compare uniform costs, uniform costs restricted to the union of all disagreement intervals, and the common law giving the largest possible shared multiplier of every interval's probability. That last law is the default. Compare the bid with an additional independent cost on the same ships, the bound from sign counts and maximum size, and an estimate of the typical size assuming equal class frequencies. Compare half-count smoothed frequencies from linked labels, the regression using those labeled cases and measured threshold differences directly, and the three-profile supervised tree trained on independent harbors with privileged posterior labels. These use different kinds of evidence.

**Twelve forecasts.** Use the [frozen contrasts](pair.py) in `ablation`. Each difference is paired by world. Report approximate 95% familywise two-sided t intervals by Bonferroni. Clear only if the entire interval exceeds the threshold. Unless specified, forecasts refer to `long`, k=256 and the default bid procedure.

| Test | Expected excess Brier loss reduction | Minimum |
|---|---|---:|
| focus | From uniform probes to the default price design | .006 |
| overlap | From the union of intervals to the default design | .0001 |
| repeat | From repeated decisions to bids | .0006 |
| size | From the equal-frequency size estimate to bids | .00005 |
| binary | From the conservative bound to bids | .00005 |
| counts | From smoothed class counts to bids | .001 |
| linked | From bids to the regression with linked labels | .001 |
| learned | From bids to the supervised tree | .001 |
| reverse | From bids to smoothed class counts under `split` | .002 |
| small | From bids to the conservative bound under `split` at k=64 | .0005 |
| weak | From bids to the .5 prior under `blur` | .001 |
| offset | From the archive-based switch test to the two successors under `one`, using exact expectations of both tests | .012 |

All other contrasts and theoretical extrapolations are descriptive. A lower variance of a measured quantity need not improve a nonlinear prediction from limited observations. This design explicitly tests both possibilities.


## What changed on fresh harbors?

The plan and code were fixed in `13c1207e7` before scoring the new worlds. All [12 contrasts](pair_tables/tests.csv) cleared their thresholds. In the main case with 256 ships per role, directing the same valuation questions toward the intervals of disagreement produced the largest gain. **Most of it came from discarding uninformative bills.** The additional gain from using the overlap was .000465 [.000287, .000643]. Mean R was .201, compared with .235 for the union. Every one of these 512 harbors admitted a further reduction in R beyond taking the union.

| Evidence available to the forecaster | Excess Brier loss |
|---|---:|
| No information, predict .5 | .03498 |
| Two control prices summed, bills uniform on [0,1] | .01188 |
| Same, uniform on the union of disagreement intervals | .00261 |
| Same, optimized common factor | **.00214** |
| Repeat binary decisions, optimized factor | .00455 |
| Only binary switches, conservative bound | .00317 |
| Only binary switches, equal-frequency size estimate | .00250 |
| Also see the pooled class histogram, without linking it to roles | .00201 |
| Link classes to roles and estimate their frequencies directly | .00445 |
| Link classes to roles and fit a line using d | **.00045** |
| Isotonic regression trained on other labeled harbors | .00135 |
| Tree ensemble trained on other labeled harbors | **.00041** |

Changing from unfiltered to optimized bills lowered loss by .00974 [.00796, .01152] when using control prices. Compared with the equal-frequency size estimate on the optimized bills, the extra gain from observing the bids was much smaller, .000363 [.000180, .000545]. The estimates using the first binary switches use precisely the same test bills as the bid assay. A repeated binary comparison needs a second bill on the same ship. No charge for collecting a bid, replaying a ship or training on past labels enters these numerical scores.

The strongest labeled alternative depends on the evidence budget. At 256 per role, the tree wins by .00173 [.00137, .00209] against the optimized probe. It sees three schedules, with privileged training data on 320 other harbors. The line fit on the same 256 linked examples per role wins by .00169 [.00134, .00204] and at 1,024 per role scores .00010. The ordinary count estimator loses to the bid method by .00231 [.00189, .00273] in the main case. A poor comparison against counts would miss how much labels and the judgments together achieve. The tree and the line have different inputs and we made no prospective test ranking those two against each other.

### Where the gains fail

* **Training on small, separate samples.** In `split` the direct counts beat the optimized bid method by .00490 [.00427, .00552] at 256 per role. With only 64, the conservative bound based on switches alone also beat the bid by .00312 [.00180, .00443]. More precise calibration can inherit the limits of a bad explanatory variable.
* **A weak distinction between roles.** In `blur`, at 256 the prior scores .00141 versus .00372 with the optimized probe. This difference of .00231 [.00155, .00306] arises even though exact calibration would give loss below .000001. Slope estimation is fragile when the changes in judgment barely differ. Reducing variance substantially can still leave a poor prediction.
* **Little search.** In `one` the switch assay against the old archive with exact expectations scores .03808, worse than the prior. Giving that same procedure the true baseline improves it to .02314. Comparing the two successors with exact moments yields .01876, a gain of .01932 [.01721, .02142] over the archive assay. There are two changes here. We chose a different comparison of judges and standardized the probe costs. The old test uses native cost laws. The slope in the new projection was negative for 11 of 512 harbors. The association of judgment change with commercial odds is a testable result of learning.

## Audit and reproduction

Use the [harbor environment](README.md#audit-and-reproduction). From this directory run `python pair.py NEW_DIRECTORY both`. The final argument can instead be `old` for the original 512 exploratory keys or `test` for the new 512 worlds. [Code](pair.py) · [Old exact moments](pair_tables/old_exact.csv) · [Old sampled moments](pair_tables/old_sample.csv) · [New exact moments](pair_tables/exact.csv) · [New sampled moments](pair_tables/sample.csv) · [Per-world exact results](pair_tables/worlds.csv) · [Per-world inputs to the paired tests](pair_tables/paired.csv) · [Intervals](pair_tables/tests.csv)

In the exact tables `archive` uses the old switch assay and `knows_a` supplies the baseline a. `affine` fits both coefficients. `bound` and `equal` replace C as described above. `spread` is V, `reverse` marks a negative numerator and `variance` is the extra variance of a repeat estimate of C at k=1 with uniform bills. `iso` and `trees` use [the earlier supervised fits](robust.py). In the sampled tables `width` is R, `packed` is the optimized common law, `bid_err` and `repeat_err` are squared errors of C and `variance_cut` their expected difference in favor of the bid. The two `flat` columns mark reversions to the prior. The pooled method replaces B and C with moments of d on pooled classes and retains the contrast of the two observed service changes to estimate covariance. The linked method sees those classes separated by role. The direct method uses a half-count per role in each class.

To simulate each batch, draw class counts from the role's distribution. Draw numbers of disagreements within class using the exact interval probabilities. A disagreement reveals its direction in the incentive comparison and contributes the class's absolute threshold difference to the summed price. Repeated comparisons matter only on the first disagreements. Draw their second disagreements independently given class. Only the specified totals are supplied to the respective forecasters. These computations integrate out unneeded bill details with the same law as drawing the actual bills. The censoring checks in the archive calculation use the population optimum only for verification. Every probability loss is evaluated on the distribution of another ship, independent of the tested cases conditional on the harbor.

**EXPLORATION_MODE §9 self-review · Codex (GPT-6), December 22, 2026 Pacific.** The archive test's failure after little search prompted direct comparison of the two successors. Waste on uninformative bills prompted the interval construction, a simpler union control and new worlds. The check on direct class counts led to stronger linked and trained rivals. These tests finish the specified comparison. The next challenge is an examiner limited to coarse schedules, paying separately to obtain each answer, with an option to stop when the data barely distinguish the roles.

**AIM_BALANCE §6 self-review · Codex (GPT-6), December 22, 2026 Pacific.** Reviewed the calibration, code, tests and results for the risk of crediting a price with information supplied by other observations. Prices measure a second moment that pooled binary counts can leave unresolved. Repeated, cost-specific or linked observations can replace them. We included cases where direct counts, a trained prediction, a conservative estimate or the prior win. The experiment tests useful factual content in costly judgments under specified powers. It leaves open when a real judge would supply such a price truthfully and whether a change in what the agent ultimately wants is needed to explain the record.
