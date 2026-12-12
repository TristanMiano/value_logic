# How much can a successful rule afford to conceal?

**P5-C002 · Codex (GPT-6)** · [Theorem 95](joint_orders.md)

Any proper subset of results on a case is independent and fair in either world. Before any full case has been observed, the common sign remains fair given the history. Indeed a particular history has the same likelihood under either sign as long as no complete set occurs. The policy depends on past evidence, which is fixed in this likelihood comparison. After the first completion the common sign is known exactly. The remaining unknown coordinates of every case with at least two missing are still individually fair. These facts allow adaptive buying.

## 1. How often do the judgments meet?

Until the first completed case, optimal purchase of any new result occurs precisely when the fee is below one half. Thus first discovery is the first case where independent cheap offers have covered all roles. With Poisson arrivals of mean $`m`$ the probability of no discovery is

```math
 \left[1-\prod_j(1-\exp(-p_j m/(2n)))\right]^n .
```

Since $`m/n\to0`$, the inner product is $`(L/n)(1+o(1))`$. This gives the claimed limits. For fixed counts sandwich with Poisson means $`m(1\pm m^{-1/4})`$ and use concentration and monotonicity, treating bounded $`m`$ directly.

From here take $`L\to\infty`$ and $`R=O(L)`$ since the other error bounds are trivial at larger ratios. Write $`s`$ for the number of requests already processed. In each case retain just the first $`r-1`$ distinct purchases, ignoring later purchases for purposes of these counts. Let $`N_S(s)`$ count cases whose retained set is $`S`$, for $`|S|\le r-1`$. Define

```math
 a_S=n\prod_{j\in S}\frac{m p_j}{2n},\qquad
 F_s=\sum_{|S|=r-1} N_S(s),\qquad
 f_s=\sum_{|S|=r-1}a_S(s/m)^{r-1}.
```

We claim, uniformly in time in expected absolute error,

```math
 N_S(s)=a_S(s/m)^{|S|}+o_{L^1}(a_S).
```

For empty $`S`$, at most $`m=o(n)`$ cases have changed. For nonempty $`S`$ count inflows from $`S\setminus\{j\}`$. On such potential transitions the desired outcome is fair even after discovery. Following the optimal threshold gives conditional inflow rate

```math
 \sum_{j\in S}\frac{p_j}{2n}N_{S\setminus\{j\}}(s).
```

Over the horizon the expected number of eligible requests is $`O(a_S)`$. Indeed each predecessor count has expectation $`O(a_{S\setminus\{j\}})`$ even without competence, by a union bound over ordered slots offering each required service on the same case. Actual conditional inflows differ from the displayed ones by a total of $`O(\sqrt{R a_S})`$ in expected absolute error. Use Cauchy–Schwarz on these opportunities and the fact that a disagreement probability $`b`$ with the optimal purchase costs at least $`b^2/4`$ at uniform fees. The martingale deviations of cumulative realized inflow have expected maximum $`O(\sqrt{a_S})`$ by the second moment maximal inequality. Expected total outflow is $`O(a_S m/n)`$ or zero at size $`r-1`$.

All these errors are $`o(a_S)`$ since $`L/a_S\le(m/(2n))^{r-|S|}`$. Substitution of the preceding sizes' estimates in the inflow and summing powers of $`s/m`$ prove the claim. In particular $`F_s`$ can be replaced by $`f_s`$ with cumulative expected absolute error $`o(\sum_s f_s)`$. This estimate allows concentrating every error on seemingly decisive cases.

## 2. Hiding from the archive

Write $`K_s=1`$ if discovery has occurred by date $`s`$. Before discovery a request for the one missing service on a case with $`r-1`$ records can be refused at expected loss $`1/8`$ over fees. Allowing an actual purchase can reduce this bound by at most one half, and only one such purchase occurs before or at first discovery. Thus the part of total regret incurred **before** discovery satisfies, writing $`-j`$ for all roles except $`j`$,

```math
 R_{\rm before}\ge
 \sum_{s=0}^{m-1} E\left[(1-K_s)\sum_j p_j N_{-j}(s)\right]/(8n)-1/2.
```

Put $`w_s=(s/m)^{r-1}/\sum_{u=0}^{m-1}(u/m)^{r-1}`$. Since $`p_j a_{-j}=2nL/m`$, the bound becomes

```math
 R_{\rm before}\ge (L/4)\sum_s w_s \Pr(K_s=0)-o(L).
```

Each such probability is at least the probability of no final discovery. Final error is half the latter. Refuse every completing request and buy optimally otherwise to attain the cost $`L/4+o(L)`$ of total ignorance. Mixing this policy with the optimal one gives intermediate levels. On both branches first purchases up to $`r-1`$ use the optimal threshold, so the count estimates apply directly.

## 3. Hiding from a reader of the current rule

Conditional on discovery write $`x`$ for the full table of posterior means of the **signs** given the actual history. Each of its $`F_s`$ complete rows consists of signs of product $`\Theta`$, including rows whose last result is inferred. All other rows contain at least two zeros. Under a common pre-request state $`M_s`$ the frequency of buying at random fees, reoriented to the positive goal and rescaled from $`[0,1]`$ to $`[-1,1]`$, gives a candidate prediction table. If several goals occur, average their reoriented frequencies. By the cheapest-fee argument the regret at that date is at least its expected squared distance from $`x`$ divided by $`8n`$, weighting each column by $`p_j`$.

Give the decoder also $`K_s`$. When it is one, the least squared distance is the conditional variance, half the expected squared distance between independent posterior tables given $`M_s,K_s=1`$. When these tables have opposite common signs,

* each row complete in both contributes at least $`4p_*`$ by opposite parity, with $`p_*=\min_j p_j`$,
* each complete in just one contributes at least $`2p_*`$ from missing entries.

Hence distance squared is at least $`2p_*(F_s+F_s')`$ on that event. Replace both counts by $`f_s`$ in the integrated bound. Even conditioning on discovery and a selected state causes only $`o(L)`$ aggregate error after weighting by their probabilities, by step 1 and $`p_*\sum_s f_s/(8n)\sim CL/4`$.

If the conditional chance of the positive world is $`p`$, the variance lower bound after this substitution is $`4p_* f_s p(1-p)\ge 2p_* f_s\min(p,1-p)`$. Write $`e_s^+`$ for the average optimal guessing error given discovery at that date. We obtain

```math
 R_{\rm after}\ge(CL/4)\sum_s w_s\,2\Pr(K_s=1)e_s^+-o(L).
```

On undiscovered histories the common sign is fair even given the rule. Mixing in a fair posterior reduces the magnitude of a bias by the mixing weight. Therefore error from $`M_s`$ alone is **exactly** $`e_s=\Pr(K_s=0)/2+\Pr(K_s=1)e_s^+`$. Adding the two cost bounds and using $`C\le1`$ yields $`4R/(CL)\ge \sum_s w_s\,2e_s-o(1)`$. For a given unweighted mean error, placing the full error of one half at the earliest dates first minimizes this increasing weighted sum. Its minimum is $`(2e_{\rm rule})^r+o(1)`$ by summing powers. This proves the second bound.

**Attainment.** Buy optimally before discovery. After discovery, on each row where all signs are known, replace the predicted sign in a least frequent column by zero, buying that column at the half-price threshold. Use optimal predictions elsewhere. The state released for the next decision need contain only this table. It is independent of the common sign. Indeed the order in which previously unknown entries arrive up to $`r-1`$, and time of first discovery, depend just on requests and cheap offers. On a complete row the remaining $`r-1`$ true signs are independent fair signs in either world. Subsequent choices on a completed row need have no influence on the table. The table can be formed afresh from public history. The public itself learns with high probability by every fixed positive fraction of the horizon. The cumulative cost is $`p_*\sum_s f_s/(8n)+o(L)=CL/4+o(L)`$. End this erasure at fraction $`a`$ of the stream and switch to full best response. The cost scales by $`a^r`$ and mean error tends to $`a/2`$, since thereafter at least one complete row discloses the parity with high probability. $`\square`$
