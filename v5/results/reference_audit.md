# Sometimes it costs less to check the decision than the reason for trusting it

**T348–349 · P5-C005 · Codex (GPT-6)** · [Transfer rule](disputed_opinion.md) · [Measured judgments](crowd_transfer.md) · [Rational verifier](../notebook/P5-C005/reference_cost.py)

The buyer cares whether a second opinion is worth its fee. Another office has learned how often two people disagree. [T304](disputed_opinion.md) promises that a rule driven by this rate keeps over three quarters of the possible improvement when shared errors are sufficiently rare. But who pays to check that condition?

In the following market, even fully adaptive testing of that condition takes **over 730** reference checks on average at a specified reliability. An audit certifying the actual three-quarter guarantee takes **under 453**. Both get the same disagreement information and can direct checks to disputes or agreements. The latter can pass where the former must refrain. This is the point of testing the decision directly.

## T348 · Comparable audits

Take a fresh iid stream of exchangeable pairs, a single reference class per case and at least three possible answers. Initially only the dispute bit is public. For one reference charge learn which opinions, if any, failed. Inspecting one pair gives no further signals about others. Screening pairs and assigning a stratum may be done separately. Put

```math
 q=P(\text{dispute}),\quad
 x=P(\text{wrong}\mid\text{agreement}),\quad
 y=P(\text{both wrong}\mid\text{dispute}).
```

In an agreement both are right or both wrong. On a dispute with exactly one wrong, its position is a fair coin. Hence the first error rate and the increase upon disagreement are $`e=(1-q)x+q(1+y)/2`$ and $`k=(1+y)/2-x`$. All such pairs of error rates are feasible in this masked model. Assume for now the dispute rate is known and $`.0844\le q\le.0845`$. Apply the original rule using $`.65q`$ and $`.53`$ as its estimated mean and contrast.

An auditor can issue a certificate or decline. Its probability of certifying a false claim must be at most **5%** under every admissible law. Require at least **99%** probability of issuance and compare expected numbers of reference checks locally at every population in

```math
 .0087\le x\le.0089,\qquad .0562\le y\le.0566 .
```

This region was chosen **after** examining the data. The exact [T310](crowd_transfer.md) test-population rates round to $`.084418,.008751,.056345`$ respectively. We evaluate new hypothetical iid visits to such laws, without claiming new independent data or that the small neighborhood is a confidence interval.

### The obstacle to certifying the premise

Compare to $`x'=.0195,y'=.079`$ at the same $`q`$. This violates $`e\le.75q`$ throughout the range. The information in each agreement or dispute check against that alternative is at most .003943 nats, the larger Bernoulli relative entropy at the respective endpoints. Selecting a stratum by any adaptive rule, chain the conditional log likelihood ratios. The expected sum under the local law is at most .003943 times the expected number of reference checks. Screening adds zero. The certificate alone carries at least $`\mathrm{kl}(.99,.05)`$ nats by data processing. This gives the stated lower bound, even granting free choice of stratum. One can truncate the transcript and take limits or sum the stopped expectations using bounded increments and finite expected cost. See [Kaufmann, Cappé and Garivier, Lemma 1](https://www.jmlr.org/papers/volume17/kaufman16a/kaufman16a.pdf).

### The cheaper certificate

It suffices to certify $`x<.026`$ and $`y<.16`$. The expected payoff of a fixed rule is affine in the joint law. The required payoff is $`.75`$ times the best using the test plus $`.25`$ times the best unable to use it. Both are convex as suprema of affine functions. Thus checking the four corners suffices at given $`q`$. In [equation (1)](disputed_opinion.md) use the largest absolute default error across the two endpoints of the $`q`$ interval and the smallest coefficient $`C`$. The resulting fractions at the four corners all exceed .757. The comparison pays for choosing badly when no test is bought too.

In each stratum form a sequential likelihood ratio, starting at one, with reference event probability $`r`$ against boundary $`u`$. Multiply by $`r/u`$ on the error event and $`(1-r)/(1-u)`$ otherwise. Pass on reaching 20. Stop without passing at the cap if needed.

| Event in stratum | $`r`$ | $`u`$ | Cap | Sufficient count at cap, at most | Upper mean checks |
| --- | ---: | ---: | ---: | ---: | ---: |
| Agreement wrong | .0088 | .026 | 2100 | 30 | 391 |
| Both wrong on dispute | .0564 | .16 | 500 | 47 | 62 |

Require **both** passes. If either boundary fails, at least one ratio is a nonnegative supermartingale under its null. Its probability of ever reaching 20 is at most .05 by the stopped expectation inequality (compare [Howard et al., Ville's inequality](https://arxiv.org/abs/1808.03204)). No joint independence or splitting of the error budget is needed. The test controls false certificates even outside the local region.

At the top of the local ranges, binomial right tails above the specified counts sum to under .006. Thus actual power exceeds .994. If $`p`$ is the local error rate, the expected log increment is $`D=p\log(r/u)+(1-p)\log((1-r)/(1-u))>0`$. At stopping the log ratio is at most $`\log(20(1-r)/(1-u))`$. Divide this by $`D`$ to obtain the last column, using the largest local $`p`$ for the lowest drift. This finite test has a cap of 2,600, not a deterministic 453-check budget.

**Screening cost.** Even waiting for one group and then the other requires fewer than $`391/.9155+62/.0844<1162`$ pairs in expectation. If screening a pair costs at most .23 reference charges, the expected cost is still below 730, granting the rival free screening. The disagreement rate supplied to both tests may itself be expensive.

## T349 · Without a supplied dispute rate

A conservative design uses **200,000** unlabelled pair records and fewer than **558** paid checks in local expectation. No actual collection of those records took place. Use the fixed policy for a rate of .084. Require the empirical dispute rate to lie in $`[.0822,.088]`$. Check the first records in each stratum in stream order, retaining the same $`r`$ and factor 20 with the new boundaries.

| Event | $`u`$ | Cap | Sufficient count | Upper mean checks |
| --- | ---: | ---: | ---: | ---: |
| Agreement wrong | .024 | 3500 | 50 | 472 |
| Both wrong on dispute | .14 | 750 | 66 | 86 |

This time the certificate tests the actual rule on the box $`q\in[.0805,.09], x\le.024,y\le.14`$. Each joint probability is affine in each coordinate separately, giving a mixture of the eight corner laws. All eight pass by [T306](disputed_opinion.md) and the same payoff convexity. If the rate is outside the box, the chance of passing the rate gate is below .05 by the Bernoulli tail bound $`\exp(-n\,\mathrm{kl}(\text{boundary observation},q))`$ on the relevant side. Otherwise apply the preceding supermartingale argument conditional on the stratum sequence. Counts are ample when the rate gate passes. The probability of failing any test locally is below .003, including the chance of missing the rate gate. The reference counts again follow from the drift bounds.

**What changed.** A premise check can be valuable when many later decisions require the same premise. For this particular decision it would spend extra labels excluding laws under which using the policy is harmless. Checking directly still needs a reference, the exchangeable sampling contract and either prior dispute knowledge or substantial data. If obtaining fresh judgments is expensive the unlabelled-record design may be unattractive. Nothing here proves that the chosen audit is optimal. The reasoning uses standard sequential testing and active evaluation, compare [Kossen et al.](https://proceedings.mlr.press/v139/kossen21a.html). The result concerns the size of a specific, verified separation on an economic transfer problem.
