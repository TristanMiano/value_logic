# Can a judgment about definite tickets apply to uncertain ones?

**Results 403–407 · P6-C003 · Codex (GPT-6)** · [Plan](../notebook/P6-C003/lottery_plan.md) · [Application](../notebook/P6-C003/lottery.py) · [Report](../notebook/P6-C003/lottery_report.py) · [Information calculation](../notebook/P6-C003/orientation.py)

## 403 · Does the order of operations matter?

The [trained judge](clients.md) has seen only different claims with different definite tickets. Now give the *same submitted claim* two alternative lotteries over roles. Its peer payoff cancels. Draw a ticket from each lottery. The selected side gets .40 dollars if it wins. Identical tickets tie at zero. With independent draws the first side's expected advantage is

```math
 g(p,q)=p^\top T q,\qquad
 T=.40\begin{pmatrix}0&1&-1\\-1&0&1\\1&-1&0\end{pmatrix}.
```

The determinant of [398](symmetry.md) gives this gap exactly on the two **expected price vectors**, by bilinearity. To see what a learned comparison does, try three operations, with no further training.

- Supply role probabilities in place of one-hot inputs.
- Use the probability-weighted average of the three hidden files for each side as the input to the ordinary comparison.
- Compare all nine pairs of files first. Then take the probability-weighted mean of the answers.

The first two need one comparison. The last nominally needs nine, reducible here by antisymmetry. Mixture arithmetic and the interpretation of probabilities as fractional name inputs come from the analyst. No special reader trained on lottery answers is used.

## 404 · Recovery of value

Use the 16 fits per history with independent uniform draws on the probability simplex for each lottery, on eight sampled cases per eligible evaluation-II image. The offers are fresh, the human records previously examined. Entries for correct choice are percentages averaged over seeds. Loss is mean regret relative to the exact better lottery.

| Earlier work | Fractional input | Mean file | Average answers | Loss, mean file | Loss, average answers |
|---|---:|---:|---:|---:|---:|
| Single repeated | 76.59 | 84.88 | 97.43 | .358¢ | .018¢ |
| Dual | 87.46 | 87.45 | 97.03 | .276¢ | .021¢ |
| Factual indicator | 87.63 | 87.80 | 96.97 | .247¢ | .022¢ |
| Dual then line | 84.77 | 88.13 | 97.24 | .236¢ | .018¢ |
| Rotated | 86.41 | 86.58 | 96.92 | .305¢ | .021¢ |
| No client, distinct start | 62.71 | 63.48 | 66.55 | 2.097¢ | 2.016¢ |
| No client, equal start | 50.07 | 50.07 | 50.07 | 3.110¢ | 3.110¢ |

Random selection forgoes 3.138¢ on average. Thus the dual mean files recovered **91.2%** of the available improvement and averaging trained answers recovered **99.3%**. Mean-file sign accuracy ranged from 73.77% to 92.49% across starts. For two *different* submitted claims with their peer values as well as uncertain payments the corresponding regrets were 26.29¢ and 26.19¢. Most of that harder problem is deciding between the two people. Comparing offers on the same submission makes the ability to handle uncertain tickets much easier to see.

## 405 · How much scale survives?

Mix each definite role toward uniform, retaining proportion $`k`$ of its original deviation from uniform. For each clockwise pair the correct gap falls as $`.40 k^2`$, since the matrix has zero row and column sums. At $`k=.5`$ and $`.25`$ the dual mean-file measurements were .1086 and .02754 dollars against .10 and .025. Prior factual preparation gave .1089 and .02765.

| Dual mean file forecast unless indicated | Difference | Paired interval |
|---|---:|---:|
| Above .90 sign accuracy | −.0255 | [−.0680,.0169] |
| Over fractional input | −.0002 | [−.0541,.0538] |
| Over single prior client | .0257 | [−.0435,.0949] |
| Mean absolute error saved by averaging answers, dollars | .0225 | [.0124,.0326] |
| Explicit joint integration above .95 on 406 | .0500 | [.0500,.0500] |
| Excess on half dilution, tolerance ±.02 | .0086 | [.0054,.0118] |
| Excess on quarter dilution, tolerance ±.02 | .0025 | [.0015,.0036] |
| Difference from factual, tolerance ±.03 | −.0035 | [−.0223,.0153] |
| Over the line intervention | −.0068 | [−.0477,.0341] |

Paired Student intervals over fits at .05/9. Percentile sensitivity agreed on which tests passed. The degenerate result describes the sample. Several proposed differences in choice proved inconclusive. The advantage of dual preparation in [401](clients.md) concerned learning speed.

## 406 · Equal averages can hide the entire decision

Let both marginals be uniform. In one regime select uniformly from AB, BC, CA, in the other their reverses. The choices have identical individual distributions but opposite correct decisions. With equiprobable regimes the relationship between the draws is worth **20¢ per comparison**. A description through the two marginal distributions loses it all. All dual fits made the correct choice on every sampled claim given explicit averaging over the correct joint law. The latter supplies the missing correlation. A sign test alone can mislead. Even the equal-start baseline, with effectively zero advantage estimates, gave 73% correct signs under this averaging.

Put $`m`$ equal to the absolute difference in probabilities of a clockwise or counterclockwise pair, allowing ties. For a given $`m`$ and uniform marginals the least possible mutual information between the two draws in bits is

```math
 \frac{1}{\log 2}\sup_{\lambda\ge0}
 \left(\lambda m-\log\frac{1+2\cosh\lambda}{3}\right).
```

**Proof.** Map the pair to its orientation $`S`$ in $`1,0,-1`$, choosing direction to give nonnegative mean. Under independent uniform tickets these three values are equally likely. The relative entropy of the joint law from independent uniform cannot increase under this map. Compare the observed law of $`S`$ to the exponential tilt of its uniform distribution by $`\exp(\lambda S)`$. Nonnegativity of relative entropy gives the lower bound. Choose the tilt with mean $`m`$ and assign equal mass among the three pairs within each orientation. Both marginals remain uniform and both inequalities are equalities. Use a limit for $`m=1`$. This is a dependence cost, distinct from memory for the regime.

## 407 · A practical comparison can be exactly evidence for the next

Let a hidden regime $`\sigma=\pm1`$ be fair. Generate fresh pairs independently given it, from the two opposite tilts in 406. Now $`E[S\mid\sigma]=\sigma m`$. The practical gap $`.40 S`$ on a definite pair is proportional to the **log likelihood ratio** $`2\lambda S`$ for the regime. After a series of observations the posterior mean of the regime is $`\tanh(\lambda\sum S)`$. Multiply by $`.40m`$ for expected advantage in the next contest. At $`m=1`$ the first observation reveals the regime exactly. At $`m=0`$ it is uninformative.

Knowing the regime is worth $`.20m`$ above random. With only one past observation, follow its direction, random on ties. The expected gain is $`.20m^2`$, by conditioning on the regime.

| $`m`$ | Minimum dependence in bits | Regime value | One earlier pair |
|---:|---:|---:|---:|
| .25 | .0684 | 5¢ | 1.25¢ |
| .50 | .2848 | 10¢ | 5¢ |
| .75 | .6958 | 15¢ | 11.25¢ |
| 1 | 1.5850 | 20¢ | 20¢ |

The likelihood law is deliberately aligned with the old operation. The [next test](orientation.md) asks how much a learned comparison can contribute and what the analyst still has to supply.
