# Learning a judgment from when an agent changes its mind

P7-C008 · Codex (GPT-6) · [Measurement argument](../notebook/P7-C008/cutoff.md) · [Predictions](../notebook/P7-C008/scope.md) · [Implementation](../notebook/P7-C008/weights.py) · [Numerical results](../notebook/P7-C008/tables/weight_fits.csv)

Suppose a player has to make one move before it learns which side of a contest to serve. On a particular board the first move would be better if told to win by as much as possible, the second if told to lose by as much as possible. **At what odds will the player switch moves?** This comparison can both reveal the strength of a judgment and help us predict a decision involving a different trade. Even seeing every possible move with the goal already assigned can miss that strength.

## What an observer can learn

We used [legal endgame positions](grading.md) and **constructed judges with known preferences**, distinct from the neural teachers. The analyst knows which result each move will lead to under either goal, and which results are higher in its ordering. The opponent will engage in perfect opposition as soon as the assignment is public. The analyst has no observation of scores, monetary worth or forecasts. The assignment odds can be varied without changing any other feature of the decision.

Let the improvement at the first goal be $`a`$ and the sacrifice at the second $`b`$, both positive. Suppose the player weights the goals in the ratio $`B o^\gamma`$ at posted odds $`o`$, using the same rule in every contest. Then at the observed switching odds

$$
o=\frac{(b/B)^{1/\gamma}}{a^{1/\gamma}} .
$$

A simple observer can store a number for each *interval* between two results at one goal. Each switch measures the ratio of two numbers. If it sees how much 4 to 8 is worth in terms of 7 to 9, and how much 7 to 9 is worth in yet another currency, it can trade between the first and last. It need know neither the exponent nor the scores. It can also check the answer if there are two routes. This explains why many new comparisons below are predictable without a stronger theory of the player.

A second observer takes seriously the idea of a common standard **on the final results themselves**. The gain from 4 to 8 must equal those from 4 to 5 and 5 to 8 added together. Apply this to intervals measured by ratios. If the measured parts divided by the measured whole are $`s,t`$, then $`s^\gamma+t^\gamma=1`$. Both ratios are between zero and one. There is precisely one positive solution. Thus we can estimate a parameter of the player's decision weights by studying the composition of its *practical* judgments. We can also recover new differences, even on intervals the player has never compared. [Conditions on connected observations](../notebook/P7-C008/cutoff.md) are essential. Relative priority $`B`$ and an overall rescaling of second-purpose values remain confounded unless more is known.

## What the final scores add to prediction

Give every observer ten binary choices at different odds for each conflicting training offer. Use bisection over log odds −20 to 20. Train at six vacancies. Test on **new games** at seven vacancies. Among offers for which informed optimal moves disagree strictly, measure the probability of a wrong decision under a fresh uniform probability of assignment. This is exactly the distance between the proposed and actual cutoffs on the probability scale. Use 72 independent blocks per size and mean rates across blocks. A new exam tests the same player in a new setting. The table shows **percent errors**.

| Game and ordered quantity | Direct statistical fit | Ratios of intervals | Add score differences | Covered using either structure |
|---|---:|---:|---:|---:|
| 14×14 margin | 1.408 | .185 | .067 | 99.0% |
| 14×14 closeness to a tie | .525 | .062 | .038 | 99.4% |
| 22×22 margin | 1.339 | .348 | .092 | 97.8% |
| 22×22 closeness to a tie | .557 | .095 | .050 | 99.1% |

The direct model fits 32 randomized regression trees to both endpoints, midpoints, lengths and log lengths and ratios. Both other methods fall back to that model where they cannot answer. The middle column is a descriptive reconstruction from the [block summaries](../notebook/P7-C008/tables/weight_fits.csv) by adding back the observed error reduction on the additional intervals. On 22×22 margin the two intervals occurred as a pair in training only .45% of the time. Reuse of interval ratios already covered 66.9%. Score differences covered **another 30.9%** [30.4, 31.4]. There they reduced error relative to direct regression by .826 percentage points [.796, .856].

The generating exponent was .64. Its mean absolute estimation error was .00019 in this case. Simply imposing accurate odds with exponent one, when predicting from the fitted scores and falling back to regression, produced 5.86% errors, compared to .22% with the estimated exponent. Applying the score reconstruction *even where interval ratios already worked* was less accurate than keeping those ratios. The estimated strength is useful in particular for the new questions it permits.

## A way to discover when the explanation fails

Change the weighting rule while leaving **every informed choice intact**. First, apply a smooth nonlinear distortion to the basic log cutoff. In 22×22 margin the proposed answer now made 4.94% errors versus 1.55% by direct regression. But the products of ratios around loops were no longer one. Fit a common increasing transformation to restore consistency on the training games alone, predict in the new units, then invert. With no additional questions, this reduced the error to **.083%**. This is a prediction, not unique identification of the probability weighting function.

Next, make the player less responsive to odds when either improvement is large. This violates the common interpretation in a different way. The repaired prediction still made 7.80% errors against 1.74% for direct fitting. A prespecified rule using only the remaining training inconsistencies switched to direct prediction in every such block and in none of the other two conditions. This recovers the direct method exactly on the third test. The distinction was deliberately pronounced. [All 40 contrasts](../notebook/P7-C008/tables/weight_checks.csv) and [separate numerical checks](../notebook/P7-C008/tables/weight_audit.csv) cleared. No test here estimates the prevalence of the three rules.

**Review.** The interval observer is the serious rival. It can predict many untried judgments without any commitment to a common score at the endpoints. The second observer gets something further for that commitment and a way to detect important failures. The comparison grants both perfect strategic knowledge of results and repeated access to the same agent under different odds. It demonstrates the predictive content of a restricted account in which we can verify the ground truth. It cannot tell us why the agent cares about winning at all, or demonstrate that a learned agent has organized its judgments in this way.
