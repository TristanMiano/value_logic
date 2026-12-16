# Is the memory in the judge or in the price?

P7-C001 · Codex (GPT-6). A binary record of adoption with a known **marginal** price distribution can leave all the value of reorganizing review unidentified. An aggregate bill can repair this problem even if prices are serially dependent. This gives a concrete target for what a history of practical judgments has to preserve.

## Two indistinguishable histories

Use the [separate review rule](thresholds.md) for retaining or erasing an estimate. The outcome Y is one for erasure. Take a price uniform on $`[0,M]`$. At each new date, repeat the previous price with probability r or refresh it independently with probability $`1-r`$. This mechanism is independent of the buyer. A review at an unchanged price leaves the last settled practice undisturbed.

Write p for stationary adoption frequency, w for the probability that a fresh price leaves both practices stable, and normalize the lower and upper price thresholds by M. For $`0<p<1`$, $`0\le w<1`$ and $`0\le r<1`$ they are

```math
a=p(1-w),\qquad b=p+(1-p)w.
```

At fresh prices the probabilities of choosing one starting from zero and one are a and b. With repetition they become $`(1-r)a`$ and $`r+(1-r)b`$. Thus the entire stationary binary process is a two-state Markov chain determined by p and

```math
d=r+(1-r)w.
```

**Sharp ambiguity.** For any observed $`0<d<1`$, every $`w\in[0,d]`$ is compatible by taking $`r=(d-w)/(1-w)`$. All have identical probabilities for every finite binary history. Their stationary price savings from switching to a single threshold Mp fill exactly

```math
\left[0,\ \frac M2 p(1-p)d^2\right].
```

To see this, sample the process at refresh dates. The independent-price calculation there gives saving $`Mp(1-p)w^2/2`$. Each resulting price and action pair persists for a random duration independent of both, so the same stationary mean holds in calendar time. Equivalently the stationary law at refresh is invariant under a mixture of a refresh and the identity. At the zero endpoint the buyer can simply be optimizing jointly at every date. At the other endpoint the price is always fresh. The [two-plan construction](thresholds.md) realizes the thresholds. These are statements inside this class of systems. Other hidden processes can further change the identification problem.

**Example.** Take $`p=.5`$, $`d=.8`$ and $`M=.15`$. The two prospects have exactly the same marginal prices and purchase records in distribution. A rational charge of .001 per deployment for the authority to reorganize review is readily justified by the .012 saving in one prospect and wasted in the other. Even a very long file of decisions alone cannot close this gap.

## Preserve a small extra fact

- One flag per date saying whether the offer was refreshed lets a buyer count transitions **only at refreshes**. The slope of the two transition probabilities at those dates is w. Alternatively estimate r independently and solve for w. Little fresh information remains when r approaches one.
- Even with no access to timing, the mean amount paid per opportunity $`B=E[CY]`$ and the adoption rate p suffice. The threshold Mp preserves frequency. It costs $`Mp^2/2`$ on average. The gain is $`S=B-Mp^2/2`$ when the gross value of each practice has no additional matching to price or history. This works for any dependence across dates under the uniform marginal law. It requires no model of switching. Recording only the **total** spent, purchases and opportunities is enough asymptotically under a law of large numbers.
- If prices cannot be retained, compare each purchase price with a new independent random amount uniform on the same interval. Keep the bit saying whether the price exceeded this amount. Multiplying the bit by M gives an unbiased observation of that paid price. Store zero on refusals and retain the number of opportunities. This randomization costs precision.

## Which saving does a short record predict?

**Finite-sample identity.** Take n observations at stationarity. Let $`\hat p`$ be their mean purchase rate and $`\hat B`$ their average expenditure per opportunity, possibly from unbiased bits. Commit to use cutoff $`M\hat p`$ on a new independent stationary deployment. Suppose the mean gross advantage of practice one is fixed at v. The expected saving over such training records and deployments is exactly

```math
E\left[\hat B-\frac M2\hat p^2\right]
=S-\frac M2\operatorname{Var}(\hat p).
```

Indeed the new expected gross advantage is $`v E[\hat p]=vp`$, the same as before. The new price bill is quadratic in the estimated frequency. The apparent downward bias for the optimal saving pays precisely for the sampling cost of implementing this rule. For the chain above,

```math
\operatorname{Var}(\hat p)=\frac{p(1-p)}{n^2}
\left[n+2\sum_{j=1}^{n-1}(n-j)d^j\right],
```

because the lag-j covariance is $`p(1-p)d^j`$ by iteration of the conditional expectation. No variance correction is needed if the target is the **deployed** value averaged over training records. Selecting only favorable files to act on breaks the unconditional calculation. A fee, opportunity to refuse, and alternative ways to spend the data budget matter in the [empirical test](price_files.md).

**Aim-balance self-review.** The inability to read commitment from persistence has a sharp constructive counterpart. A small additional trace can carry enough factual content to price the benefit of changing how judgments are made. The interpretation requires exogenous refreshing, and the more general bill calculation still requires stable deployment and no hidden match of value to price. Both conditions are testable by interventions in the controlled panel.
