# Which purposes should judge the judge?

P7-C002 · Codex (GPT-6). [Common-review model and merger bound](universal_review.md) · [Exact checks](../notebook/P7-C002/audit_goals.py).

Testing more and more independently chosen interests may miss what an evaluator discards. **Use the evaluator's own answers to select interests for which two of those answers would be interchangeable.** If the evaluator really is optimal, it cannot be wasting a scarce symbol in that use while leaving other useful distinctions out.

### Sixty-four successes and one revealing question

Consider four equally likely private observations. Their conditional probabilities for three outcomes, in units of 1/1500, are

| Observation | First | Second | Third | Report |
|---|---:|---:|---:|---|
| 1 | 464 | 382 | 654 | A |
| 2 | 486 | 368 | 646 | A |
| 3 | 514 | 632 | 354 | B |
| 4 | 536 | 618 | 346 | B |

The two-answer report is optimal for every payoff vector on the grid $`\{0,1/3,2/3,1\}^3`$ in the uniform-price decision. These include equivalent and constant tests. Exact enumeration checks all partitions, sufficient because disclosing an independent seed only helps. The two messages' probability vectors differ along (1,5,−6). Ask instead about the payoff (1,0,1/6), orthogonal to that difference. The answers now convey nothing of value. Observations 1 and 3 have the same expected payoff, observations 2 and 4 another. Answering by parity reveals that value exactly. The gain is $`(31/4500)^2/2`$ per opportunity. An exact universality claim fails even if the practical size of this example is small.

## A sharp test count

Fix a signal with unknown conditional outcome vector X on n outcomes. A particular, possibly stochastic, reporting rule T uses at most k symbols with $`k\ge2`$. The auditor knows the occupied symbols, their probabilities and their conditional mean vectors M exactly. It does **not** know the conditional distributions of X inside the messages. Each test names a goal $`u\in[0,1]^n`$ and returns the regret of T relative to the best k-symbol channel tailored to u. For the uniform price this is its excess over the best half mean squared residual in direction u. Only the value of this comparison is supplied. Seeing the actual rival code or full state-level data would be a different experiment.

**Theorem.** For $`n\ge2`$, exactly $`d=n-1`$ tests suffice and are necessary in the worst case for a deterministic exact decision about universal optimality. Tests can be chosen together after seeing M. For $`n\ge3`$, no finite list fixed before seeing those means can guarantee this decision over all instances.

**Upper bound.** Work in the d-dimensional space of zero-sum vectors. Any nonzero direction can be shifted by a constant and scaled into the payoff cube. This preserves zero regret. Whenever two scalar means coincide or a symbol is spare, passing the test forces zero residual in that direction. Merge the indistinguishable answers, then use the freed symbol to split a variable cell at the scalar mean if possible. This strictly improves it.

1. For fewer than k distinct vector means use d independent directions. Passing implies exact transmission of X.
2. Otherwise let e be the unit vector along any difference of means. Use an orthonormal basis of its perpendicular space within the zero-sum space. These d−1 tests each merge the chosen pair. Passing implies $`X-M`$ lies along e.
3. If some other difference is nonparallel, take a direction orthogonal to that difference but with nonzero projection on e. This last test forces exact transmission. If all means lie on the line, X now lies on it too. Test e. Regret of every other goal is a nonnegative multiple of regret there, so this finishes the decision.

**Lower bound.** Give the auditor a constant report with mean at the center of the simplex. Answer every query by zero, as would hold for constant X. With fewer than d queries some nonzero zero-sum vector is perpendicular to them all. Let X instead take equal small displacements in the two opposite directions along that vector. The observable report and transcript are identical even under adaptive deterministic questioning. Another goal would strictly benefit from separating the observations. The lower bound allows unused capacity. It is a worst-case statement, not a cost lower bound for every file.

**Why no fixed list suffices.** Choose a zero-sum direction b nonorthogonal to every nonconstant goal on the finite list. Finitely many proper hyperplanes do not fill the space. Place k distinct interior centers along b. In each center place two equally weighted points separated symmetrically along a fixed nonzero perpendicular direction. Report only the center. At zero separation each listed nonconstant goal has k distinct scalar values. Its unique optimal grouping up to names is by center, since any other partition into at most k cells mixes two values. There are finitely many deterministic competitors. By continuity this grouping stays optimal for all listed goals at sufficiently small positive separation. Constant goals remain indifferent. A goal along the perturbation would prefer reporting its sign. The mean vectors, symbol masses and answers on the list are the same as at zero separation. $`\square`$

The integer check also covers 5,592 candidate report partitions with k = 2 or 3 across three-outcome examples. The test result matched the geometric criterion throughout. Of those, 270 were universal and four nonuniversal rules passed all three single-outcome tests.

### Allow imperfect optimization

The d-test result has a quantitative version. This treats accurately known message means and upper bounds on regret, **not** estimated equality of means. Normalize every unit test by subtracting its minimum and dividing by its range. Suppose every tested regret is at most ε. Let $`h=\Phi(4(k-1)\epsilon)`$ from the [merger bound](universal_review.md#an-approximate-diagnostic). For each tested unit direction admitting a merger, its expected squared residual is at most 2h since its range is at most $`\sqrt2`$. With spare or duplicate means, the total squared residual is at most 2dh, so worst regret is at most $`ndh/4`$ by centering a payoff (norm at most $`\sqrt n/2`$).

Otherwise, after the d−1 merger tests the residual perpendicular to e has expected squared norm at most $`B=2(d-1)h`$. Let δ be the largest sine of the angle of a nonzero mean difference to e. For positive ε choose the last test as follows.

* **If $`\delta> h^{1/3}`$**, take the unit projection of e on the orthogonal complement of a maximizing difference. Its component along e is δ. Its residual has root mean square at most $`\sqrt{2h}`$. The triangle inequality bounds the root residual along e by $`(\sqrt{2h}+\sqrt B)/\delta`$. Worst regret is at most
  $`n[B+(\sqrt{2h}+\sqrt B)^2/\delta^2]/8`$.
* **Otherwise test e.** Expected squared perpendicular distance of X to the line through one mean parallel to e is at most $`B+2\delta^2`$ by the simplex diameter and orthogonality of conditional residuals. For any competitor, the difference between the two root errors along e in favor of that competitor is at most $`2\sqrt\epsilon`$, by the squared loss bound and rescaling. Write a centered payoff as $`\alpha e+v`$ with v perpendicular. Its excess root error is at most
  $`2|\alpha|\sqrt\epsilon+2\lVert v\rVert\sqrt{B+2\delta^2}`$.
  Indeed subtracting the conditional expectation for either rule contracts the root norm of the perpendicular component, and a constant can be discarded. Both root errors for a cube payoff are at most 1/2. Convert to half squared error and use Cauchy–Schwarz. Worst regret is at most $`\sqrt n\sqrt{\epsilon+B+2\delta^2}/2`$.

Both bounds vanish for fixed n and k. The tests are few in number but each requires an optimization comparison or a justified upper bound, which may be costly. A purchase or a high average score does not by itself supply the needed evidence. A natural next task is to choose robust tests from noisy means, pay for the comparisons and measure the resulting decisions.

## When the reported means are estimated

What has to be bought to apply the criterion? Suppose every occupied mean has a known estimate in the simplex with Euclidean error at most ρ. The reporting rule and its set of occupied symbols are fixed. Use the **estimated** means to choose the d goals. For an upper bound ε on their true regrets put

```math
h=\Phi\!\left(4(k-1)(\epsilon+n\rho^2/8)\right).
```

Use the preceding prescription with this h and the estimated angle δ. Use the exact argument when both errors vanish. All its bounds still hold with one additional change. In the nearly collinear case replace $`2\delta^2`$ by $`(\sqrt2\,\delta+\rho)^2`$.

**Proof.** Any cube payoff has centered norm at most $`\sqrt n/2`$. A pair equal under the estimates therefore differs in its true scalar means by at most $`\sqrt n\,\rho`$. If their probabilities are p and q, merging them increases half squared error by

```math
\frac{pq}{2(p+q)}(\mu_i-\mu_j)^2\le n\rho^2/8.
```

The merged rule is within the enlarged tolerance of the optimum, has a spare answer and hence obeys the one-direction merger bound. The original residual variance is no greater. Use this argument separately for each merger test. For the near-line case the **true** means are within $`\sqrt2\,\delta+\rho`$ of the line through an estimated mean in the chosen direction. The residual is still centered conditional on the message. The previous triangle bounds follow. No detection of exact collinearity from noisy inputs is required.

### One way to acquire valid comparisons

Here is a sufficient, potentially expensive experiment. Assume finite known positive signal masses, the known candidate channel, and access to fresh independent outcomes conditional on each of s private signals. First sample l outcomes per occupied message from its conditional population. With probability at least $`1-\alpha`$ all the estimated message means have Euclidean error at most

```math
\rho=\sqrt{n\log(2nk/\alpha)/(2l)}
```

by the bounded sample-mean inequality on each coordinate and a union bound. Choose an error target and the corresponding goals before the second sample. Then take m fresh labels for **each** private signal and score those d goals. With conditional probability at least $`1-\beta`$ the mean returns of all signal and test pairs have error at most

```math
\tau=\sqrt{\log(2sd/\beta)/(2m)}.
```

Every channel's predicted conditional returns are weighted averages with known weights. Since $`x^2/2`$ is 1-Lipschitz on [0,1], each empirical optimal value and the candidate value differ from their population versions by at most τ. This controls the optimized comparison even though the rival is selected on those same observations. The best empirical k-level scalar code is computable by sorting the signal estimates and [interval dynamic programming](common_order.md#consequence-for-clustering). Certify the target only if each empirical regret plus $`2\tau`$ lies below it. If a comparison minus $`2\tau`$ exceeds the target it witnesses a violation. Allow an inconclusive result. The joint failure probability is at most $`\alpha+\beta`$.

These sampling rights exceed a record of paid decisions. Signal labels can themselves reveal more than the abstract regret oracle, so the test-count lower bound is not a sampling lower bound. The sampling guarantee can also be very expensive for the small gap in the four-state example. This is a sufficient procedure, with considerable room for adaptive sampling and direct testing of close competitors.

### Would it be worth checking the four-state example?

Let $`h_0=31/4500`$ and $`g=h_0^2/2`$, about 23.73 millionths per use. Suppose each conditional label costs .0001. These are illustrative prices. We know the reported means and audit a fixed payoff (1,0,1/6). Write $`y_i`$ for its true gross mean at observation i.

**A directed comparison.** With four equally likely observations, the difference between optimal use of parity and optimal use of the old report is

```math
\frac{(y_2-y_3)(y_4-y_1)}8.
```

Expand the second moments of the two pairs of conditional means. Each factor here is $`2h_0`$. This suggests checking **two differences**, rather than estimating two near-equal total values. Give each of the four row estimates simultaneous error at most $`h_0/4`$ by [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830), with failure probability at most .05. The required sufficient sample is 855,545 per row. Compute a lower bound for each difference by subtracting twice the error allowance from its estimate. On the good event both bounds exceed or equal $`h_0`$, so even the certified gain is at least g/4. Using the estimated parity thresholds costs at most g/16 in squared decision loss. Hence we can certify 3g/16 after that cost on the good event. It takes 76,918,927 future jobs for that conservative payoff to cover the 3,422,180 labels. The guarantee concerns the event of accurate estimates, not unconditional profit on failure.

By comparison the generic Lipschitz calculation at the same confidence for this one purpose would need $`4\tau\le3g/4`$ to ensure a lower value bound of g/4 even under the permitted unfavorable errors. That sufficient recipe takes over 512 billion labels. Neither recipe is a lower bound.

**What if the ambiguity is well specified?** Compare the displayed law P with Q obtained by replacing each of the four rows by its report's mean vector. Q makes the report exact. The auditor may choose any row for each new independent label and must decide between P and Q with error at most .05 under each. Both give the same observable message statistics. Applying the [sequential change-of-measure inequality of Kaufmann, Cappé and Garivier, Lemma 1](https://jmlr.org/papers/volume17/kaufman16a/kaufman16a.pdf) gives

```math
E_P[N]\max_i D_{\mathrm{KL}}(P_i\Vert Q_i)\ge .9\log 19 .
```

Indeed expected log likelihood accumulates by the conditional divergence of each queried row, and reducing the transcript to the terminal answer can only reduce divergence. For an almost surely stopping test of finite expectation the largest row divergence .000137051 implies at least 19,335.85 labels in expectation under P. Under P even the full per-use g cannot cover that expected audit cost with fewer than 81,489 uses. The requirement to distinguish both laws matters. A decision maker permitted to act under uncertainty need not buy such a test.

**A feasible test with a real competitor.** Sample row 1 independently 87,310 times and compare the likelihood ratio to one. Each error probability is at most $`(\sum_j\sqrt{P_{1j}Q_{1j}})^{87310}\le.05`$ by applying Markov's inequality to the square root of the wrong-to-right likelihood. Use parity with P's thresholds on a P verdict, otherwise use the original report. Relative to the original this gives g when correctly adopting under P, loses g when mistakenly adopting under Q, and gives zero when retaining the report. With equal prior probabilities the expected gain before checking costs is at least .45g.

Even without a single new label, the designer with those two candidate laws can issue parity and use their average thresholds. This is optimal at that prior because the two posterior-mean levels under the mixture are transmitted exactly. It gains g/4 over the original. Against **that** baseline the test still gains at least .20g before its cost. At the stated label price 1,839,779 uses suffice for a positive expected improvement if one law lasts throughout and the alternative is a fixed unaudited policy. Free deployment feedback or changing regimes would change this comparison. The [calculation and arithmetic checks](../notebook/P7-C002/audit_cost.py) illustrate how knowledge of competing explanations and the opportunity to reuse evidence can change the practical verdict.

## The first job count at which any audit is worth buying

The two-law example admits a sharper economic question. Drop the requirement to announce a verdict. A designer can buy any sequence of conditional labels before deploying, choosing rows and stopping from past observations. It can then choose the best binary report and thresholds at the resulting belief. Keep equal prior odds, one persistent law, independent future jobs, no subsequent feedback, risk neutrality, cost .0001 per label and no other costs. Let R be the positive integer number of future uses.

**Proposition.** Some audit strictly improves expected net return over the unaudited optimum **if and only if R is at least 245,665**. One label suffices to justify starting at that point. This does not assert that one label is then optimal.

**Proof.** Let t be the current posterior probability of P. Parity reveals the exact conditional mean for this checked payoff under the mixture. The two levels differ from the unconditional mean by $`\pm th_0`$. Acting immediately gains $`Rgt^2`$ over the original report. Hence the expected improvement from one conditional label before its fee is Rg times the conditional variance of the next belief, by the posterior martingale identity.

For row i write $`a_j=P_{ij}`$, $`b_j=Q_{ij}`$, $`f_j(t)=b_j+t(a_j-b_j)`$. The posterior on label j is $`r_j(t)=ta_j/f_j(t)`$. The variance is

```math
I_i(t)=t^2(1-t)^2\sum_j (a_j-b_j)^2/f_j(t).
```

At t = .5 the best such variance is .00001715496856 to displayed precision. Dividing the fee by g times this variance gives 245,664.1076. This proves sufficiency. It does **not** prove necessity, because an observation can also open up a better experiment.

Measure the incremental value over immediate optimal deployment in label fees. At R = 245,664 the function W equal to .000003 on the **open** interval (.5,.5012) and zero elsewhere satisfies, for all four rows and all t,

```math
W(t)\ \ge\ Rg I_i(t)/.0001-1+\sum_j f_j(t)W(r_j(t)).
```

The [rational certificate](../notebook/P7-C002/audit_cost.py) takes the union of the 1/512 grid with the .00001 grid on [.49,.51]. On each of the resulting 2,512 subintervals maximize the factor $`t(1-t)`$ at the point closest to .5, and bound each denominator below by its smaller endpoint. For the continuation use at most .000003 overall, or sum that cap times the largest endpoint probability for each j whose posterior range intersects the open band. Posterior endpoints suffice because each map is increasing. Both edges of the open interval are checked from their zero side. These are rational inequalities on intervals, not a check only of sampled beliefs.

Since W is nonnegative it bounds the value of stopping as well. Backward induction bounds any finite number of opportunities to continue. For finite expected sample size, truncate the policy, use bounded terminal payoffs and pass to the limit. Infinite expected cost cannot help. W(.5) is zero and the inequalities only strengthen for smaller R. $`\square`$

**Interpretation.** A reasoner can start paying to refine a useful belief long before it can justify buying a reliable classification. Here both the return to inquiry and its exact onset depend on the right to choose the evidence, a narrow family of explanations, stable reuse, and the practical quality of the fallback. This example gives an independently checkable decision for that family. Generalizing the family or learning the access rule is a separate task.

### When two small customers can buy together

Two users of the tested payoff and its complement have the same g. Parity gives both their exact mixture means for every belief. With a common persistent law, public labels, negligible copying costs, a common currency and private downstream action, the preceding argument holds with R equal to **the sum of uses**. Give each 130,000 uses. Neither alone can justify any adaptive audit. Together they can buy one label profitably. Equal cost shares leave each strictly better off in expectation. Nothing here guarantees spontaneous cost sharing, truthful solicitation or resolution of a free-rider problem.

Even some distinct, noncomplementary interests can share the purchase. For a linear payoff u the four row values at belief t have the form

```math
c\pm A\pm t B,\qquad
A=25(1,5,-6)^\top u/1500,\quad B=(11,-7,-4)^\top u/1500
```

with all four combinations equally likely. The best binary report explains variance
$`\max\{A^2,t^2 B^2,(|A|+t|B|)^2/3\}`$. Indeed two-against-two partitions reveal one coordinate or neither. Isolating the most extreme corner gives the third term. Randomization cannot raise the maximum. Thus parity remains best whenever $`|A|\le(\sqrt3-1)t|B|`$.

Replace the second user's payoff by (0,1,.85). Then $`|A/B|=2.5/10.4`$. All beliefs after one row-1 label from equal odds exceed .49, and parity is optimal at each and at the prior. The second user's one-label benefit per use is $`(156/155)^2`$ times the first user's. [Enumeration](../notebook/P7-C002/audit_cost.py) gives net gains of 2.92 and 3.60 millionths over their respective unaudited optima, after splitting the fee. Here the positive one-label comparison survives. The individual impossibility proof does not automatically extend because further evidence could make a different binary code optimal. Sharing the first investigation and agreeing on how long to keep investigating are separate questions.
