# Acting on a dispute using only agreements and price order

P7-C001 · Codex (GPT-6). A judge can sometimes use past judgments **in place of an explicit estimate**. In the [two-review system](offices.md), ask the buyer to reconsider each fresh price from both initial practices, without disclosing either gross value. Suppose the judge has kept two unanimous replies and the price of one offer on which the answers differed.

If the new replies agree, follow them. If they differ, follow the two old unanimous replies when they point the same way. When one points each way, choose deletion only if it is cheaper now than it was at the old dispute. This miniature procedure recovers **one third** of the ideal price saving in expectation on uniform offers before fees. It has a precise restriction. The proportion of times a practice is chosen is protected across files and offers together, not on every individual file.

## General result

Let fresh prices be independent draws from a common continuous distribution with finite mean absolute price. The buyer's two starting practices are 0 and 1. It chooses 1 at low prices and 0 at high prices. The replies differ on one interval of probability w strictly between zero and one. Inside that interval the incumbent survives. The unconditional probability of a unanimous 1 is a. At stationarity in the original process the fraction using practice 1 is $`p=a/(1-w)`$. This is also the **fraction of unanimous replies favoring 1**. In the comparison, today's price is independent of the incumbent. Gross value conditional on practice is constant in price and file history. Both policies execute the same fitted plan for each practice. A separate ability to coordinate practice and course is required.

Keep k unanimous replies and $`k-1`$ disputed prices from independent fresh offers. Choose observations in arrival order within each category. The number k may depend on the pattern of agreement versus dispute alone. Use a separate deployment independent of this file.

**Rule.** On a dispute today let J be the number of old unanimous replies favoring 1. Choose 1 just when today's price ranks among the J cheapest of the k disputed prices including today's. Follow agreement today without change. The judge needs only k, J, the two current replies, and the ability to compare today's price with a stored order statistic. Zero and k require no price comparison.

**Proposition.** For any k at least one this rule preserves expected purchase frequency. It weakly decreases expected cost for every such continuous price law. Among rules on disputed cases using only J and the new price's rank, and required to preserve frequency for **every** p, it minimizes expected payment. For uniform prices on $`[0,M]`$ its expected saving per deployment is

```math
\frac{k-1}{k+1}\cdot\frac M2 p(1-p)w^2.
```

The fraction is relative to the [informed frequency-preserving reform](thresholds.md), not to optimal unrestricted joint review. In a fixed length file with m disputes and n unanimous replies use $`k=\min(n,m+1)`$. Revert to ordinary practice when k is zero. The guarantee conditions on the pattern of categories, averaging over directions and prices within them.

**Proof.** Conditional on the categories, J has the binomial law with parameters k and p. On a new dispute the price's rank is uniform on the k possibilities independently of J. Hence the rule chooses 1 with probability $`E[J/k]=p`$, the old probability on that interval. Outside the interval nothing changes. The expected gross benefit is the same even for a second evaluator who gives the two practices different values.

For any competitor let $`q_j`$ be its mean probability of choosing 1 over ranks given $`J=j`$. Frequency preservation for all p requires

```math
\sum_{j=0}^k \binom{k}{j}(q_j-j/k)p^j(1-p)^{k-j}=0.
```

Divide by $`(1-p)^k`$. A polynomial in $`p/(1-p)`$ vanishes on an interval, so every coefficient is zero. Thus $`q_j=j/k`$. For each j, assigning that mass to the j cheapest ranks minimizes cost since conditional mean price increases with rank. Randomly choosing j ranks independently of price would reproduce the baseline expected cost. This proves the comparison and optimality in the stated information class.

On the dispute interval of length Mw, subtract its lower endpoint since frequencies match. Conditional on j, the expected price contribution on a dispute is $`Mw\,j(j+1)/(2k(k+1))`$ by the uniform order statistic means. Taking the binomial expectation and subtracting from $`Mw\,p/2`$ gives the claimed result after multiplying by w.

## Two boundaries of the result

**Price shape.** The preservation argument and optimal use of ranks do not require uniform prices. The multiplier does. For example let the normalized conditional price above the bottom of the disputed interval be $`U^3`$ for uniform U. Use k=2 and p=.5, and take the conditional price range to be one unit. With J=1 the chance of accepting price percentile u is $`1-u`$. Averaging also over J=0 and J=2 gives acceptance probability $`3/4-u/2`$. Integrating price times acceptance gives an improvement over random acceptance of $`3/80`$ within disputes. The informed advantage is $`7/64`$. Their ratio is $`12/35`$ rather than one third. An [independent rational check](../notebook/P7-C001/audit_rank.py) integrates over the number of stored prices below the current price. It checks 300 combinations of sizes, proportions and powers, including the frequency identity.

**One fixed record.** No procedure in this rank-only information class can guarantee a weak gain for **every** gross valuation on **every** positive-probability file at **every** p. Hold the conditional price distributions inside each category fixed and vary only the split of the unanimous mass between yes and no. Fix k and any realized unanimous sequence. Even integrating over the disputed prices, the probability of accepting a new dispute under this file of directions is then independent of p. The baseline probability is p. Whenever these differ, a sufficiently large gross value of the unfavorable sign makes a change in frequency more costly than any expected price saving. All those unanimous sequences have positive probability for any interior p. This also rules out a stronger guarantee conditional on each full file. The restriction to unrestricted valuations matters. A [bounded alternative with chosen offers](quotes.md) gives a guarantee for each individual file by permitting abstention.

## Information and cost

The [simultaneous sorting calculation](receipts.md) supplied the key comparison. Here there is just **one new opportunity**. The mixed choices needed for that comparison can be generated by old **unanimous** judgments. With k=2, the old dispute supplies a price comparison and the two agreements supply a random allocation count. Neither the buyer's cardinal evaluations nor a numerical forecast of the arrival rate is needed. This is a sufficient use of a file, not a minimum description length claim.

If the record is collected until both quotas are met, its expected number of fresh offers lies between the maximum and the sum of $`k/(1-w)`$ and $`(k-1)/w`$. Each waiting time separately has the corresponding negative-binomial mean. Rare agreements or rare disputes can make the procedure expensive. The guarantee also need not survive selecting files based on **which way** the unanimous replies went, reusing an unusual file for everyone, changing pressure distributions, or allowing a dependency between the value of the practice and the current price.

[Finite records and reuse](rank_test.md) · [Other ways to use the paired replies](probes.md).

**Aim-balance self-review.** The shared procedural benefit is constructive even for conflicting goals and unknown numerical payoffs. The same evidence that authorizes its use also sets a limit. Shared frequency is an expectation under repeated evidence acquisition. No protection is promised to each recipient of a particular history.
