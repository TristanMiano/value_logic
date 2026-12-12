# Can a customer pay a seller to discover what its clients get wrong?

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C3, C5 and C7. A first response to the [mistaken demand objection](pricing_routes.md#does-a-commercial-expert-who-sells-successfully-already-supply-the-second-estimate). [A different contract over access to classifications](seller_contract.md)

A reviewer can be extraordinarily good at predicting how much demand there will be for its services without ever testing whether its customers were right about the benefits. Can a second interested party create a reason to pay for a physical check, even though both already know the demand curve?

Consider a service that reconsiders a decision. A successful correction yields a positive return to the user and also to a separately interested beneficiary. The latter might be the next operator who would otherwise have to fix an error. Its interests need only overlap on the correction. It can pay the seller for useful service and charge it for bad service. It never asks for a report of beliefs or a classification of customers.

## What changes when a portion of income depends on the result?

There is a common unknown correction rate $`V`$. Each tested or commissioned review yields an independently checkable indicator $`R\in\{0,1\}`$ of a useful correction, with probability $`V`$ given the world. A client gains $`wR`$ from review and pays fee $`p`$, with $`w`$ independently uniform on $`[0,1]`$. Throughout the batch prospective clients use the same fixed estimate $`U>0`$. They therefore buy at rate $`1-p/U`$ on $`[0,U]`$. These are customers with a frozen rule. For example their procedures are approved before the batch, and purchases and settlements are not shared among them. They do not use this seller's offer to infer its private findings. This last point needs testing in any application.

The beneficiary earns $`sR`$ per sale and offers to pay the supplier $`r(R-\mu)`$, where $`\mu=E V`$, $`0<r<s`$. Both know the same prior initially. Allow negative settlement and assume a verifiable outcome whenever the service is sold. No settlement is available before the batch except by commissioning pilot reviews at cost $`c>0`$ each. All $`H`$ subsequent opportunities are priced before their outcomes arrive. The pilot cases are independent fresh cases from the same law with no other benefit to the firm.

If the pilot record gives posterior mean $`m`$, the supplier's expected earnings per opportunity are

```math
(p+r(m-\mu))(1-p/U).
```

Assume $`r|V-\mu|<U`$ throughout so its optimum is interior. The best fee and purchase probability are

```math
p^*(m)=\frac{U-r(m-\mu)}{2},\qquad
q^*(m)=\frac12+\frac{r(m-\mu)}{2U}.
```

The supplier offers *lower* prices when evidence raises the value of correction, to attract more work there. A prior-mean-only supplier has no reason to change the uniform price. Averaged over evidence, total sales remain one half of the opportunities. At $`r=0`$ even a fully informed supplier sets the same price regardless of the evidence.

**One fact, two financial reasons for finding it.** Write $`D=E[(m-\mu)^2]`$ for any pilot, including one with a stopping rule. The supplier and beneficiary have expected changes per commercial opportunity from the no-pilot policy at the same contract of

```math
\Delta_S=\frac{r^2}{4U}D,\qquad
\Delta_B=\frac{r(s-r)}{2U}D,
```

before pilot costs. Indeed the optimal seller income is $`(U+r(m-\mu))^2/(4U)`$ and the beneficiary earns $`((s-r)m+r\mu)q^*(m)`$ in conditional expectation. Use $`E m=\mu`$. The beneficiary's expected payment without a pilot is zero, so it also benefits compared with offering no contract. A larger interest in service outcomes can motivate paying someone else to judge the service more accurately.

A price with mean shortfall $`\eta`$ against the best use of the same pilot yields a decoder $`\widehat m=\mu+(U-2p)/r`$ with

```math
E[(\widehat m-V)^2]=E[\mathrm{Var}(V\mid\text{pilot})]+4U\eta/r^2 .
```

Here the price uses just the pilot and independent randomness, on $`[0,U]`$. The first error is about the physical world. The second is the price of **judging the evidence poorly**. Complete the square and use conditional orthogonality. A best response to outcome-linked incentives can have the opposite price slope from a monopoly selling to informed customers in [Theorem 52](seller.md). One must know the contract before using a price as a statement about fact.

## Will the supplier pay for the first observation?

**Proposition 57.** Take $`\mu=1/2`$ and $`V=1/2\pm d`$ with equal probabilities, $`0<d<1/2`$. Conditional on the world the pilot outcomes are independent Bernoulli draws. Over all adaptive pilot rules of finite expected length, some strictly profitable inquiry for the supplier exists exactly when

```math
H r^2 d^4/U>c .
```

For a mutually beneficial contract with $`r<s`$ under the interior restriction, a feasible $`r`$ must therefore lie above $`\sqrt{cU/H}/d^2`$ and below $`\min(s,U/d)`$.

*Proof.* At posterior mean $`m`$ the conditional variance of $`V`$ is $`d^2-(m-1/2)^2`$. The posterior mean after the next Bernoulli draw is affine in the outcome. Its regression coefficient on that draw equals the conditional variance of $`V`$ divided by $`m(1-m)`$, by conditional independence. Thus the conditional expected squared increase of the posterior-mean martingale, meaning the second moment of its increment, is

```math
\frac{(d^2-y)^2}{1/4-y},\qquad y=(m-1/2)^2\in[0,d^2].
```

This decreases with $`y`$ since its derivative has the sign of $`d^2+y-1/2`$ in the interior. It is at most $`4d^4`$, with equality at the first observation. Sum the orthogonal squared increments up to a bounded stopping time and then truncate any finite-mean rule, using bounded convergence for the stopped means and monotone convergence for the count. Thus $`D\le4d^4 E N`$. One observation attains equality. Substitute in $`H\Delta_S-c E N`$ to prove the entry criterion. A longer pilot can still maximize total profit above entry.

**Size.** With $`U=.5`$, $`d=1/8`$, $`r=.5`$, $`s=.75`$ and $`c=1/1024`$, eight future uses can break even and nine strictly pay. After one pilot the mean is $`.5\pm1/32`$ and the two possible prices are $`.25\mp1/128`$. Before its cost the pilot gains each party $`1/8192`$ per future opportunity. At nine uses the supplier nets $`1/8192`$ in total. Removing the outcome clause restores complete indifference to the physical evidence on the seller's side.

**What remains to test.** The beneficiary and the seller gain in expectation under a stipulated, enforceable settlement. The customers may have different interests and their beliefs have been held fixed. The calculation does not guarantee a Pareto improvement among all parties. If the seller can manufacture apparent corrections by worsening the starting plan, [the baseline incentive](paying_for_improvement.md) changes the result. If the pilot is unrepresentative, the outcome arrives early enough to replace it, customers infer private knowledge from fees, or settlement itself needs a fallible judge, the entry test must change. The next scientific question is whether an institution can sustain *independent* evidence in precisely those circumstances. This is a consequence of the model, with no priority claim for the quadratic value-of-information calculation.

## Does making the evidence public strengthen the bargain?

The [rational enumeration](../notebook/P5-C001/outcome_contract.py) checks 260 combinations of pilot lengths and prior spreads. It also uncovers a serious incentive problem with a tempting interpretation of the example. If clients infer the pilot result perfectly from the two fees, a seller with the bad signal would prefer to imitate the good one. Its expected income rises from $`279/2560`$ to $`1073/8704`$ per commercial opportunity by that deviation. This rejects the suggested separating prices in a signaling game. A natural repair is independent authentication and mandatory disclosure of the result.

Take $`U=\mu`$ before inquiry. With the pilot public, the clients now act on $`m`$ and the seller knows this. Assume $`r|m-\mu|<m`$ throughout. The optimal fee is now $`(m-r(m-\mu))/2`$. It can increase with better news. Sales occur with probability $`1/2+r(m-\mu)/(2m)`$. Put $`D'=E[(m-\mu)^2/m]`$. Relative to no pilot, expected operating gains become

```math
\Delta_S^{\rm public}=\frac{r^2}{4}D',\qquad
\Delta_B^{\rm public}=-\frac{r^2}{2}D'.
```

The supplier's maximum conditional earnings are $`(m+r(m-\mu))^2/(4m)`$. The expected number of **successful corrections** is unchanged at $`\mu/2`$, since multiplying the new sale probability by $`m`$ makes the change linear with zero mean. The beneficiary therefore pays the extra settlement with no offsetting benefit. Its expected payment is $`r^2 D'/2`$ by direct multiplication. This proves both identities. In the one-observation example the seller gains $`1/8160`$ before pilot cost and the beneficiary loses $`1/4080`$ per use. At nine future uses the seller would still pay for the check given the contract. The beneficiary would decline to offer it if the alternative is an uninformative market with no payment.

Publication cures the specific imitation problem while eliminating **this beneficiary's reason to fund verification**. These calculations compare the parties in the proposed agreement. Clients' own decisions now use genuine additional knowledge. Would including the clients themselves restore a reason to pay?

### Counting the clients as well

With a public result, write $`q`$ for the purchase probability. Client surplus is $`m q^2/2`$, by integrating from the true cutoff $`1-q`$. Substituting the public rule and averaging gives a gain of $`r^2D'/8`$. Clients benefit but cannot cover the remaining loss. The sum across the three parties falls by $`r^2D'/8`$ **before** pilot expense. The same expected number of successes now goes to a different mix of high- and low-stake uses. Even unrestricted transfers between these three parties cannot turn that particular policy into a strict improvement for everyone.

By contrast, take frozen beliefs $`U=\mu=1/2`$. With $`z=m-\mu`$ the actual expected payoff to clients conditional on the pilot is

```math
m(q-q^2/2)-p q=\mu q^2/2+z(q-q^2/2),
\qquad q=1/2+rz/(2\mu).
```

Its expected increase over no pilot is $`rD/(4\mu)+r^2 E[z^2(\mu-z)]/(8\mu^2)`$, positive for informative evidence because $`m\le1`$. When the supplier covers the pilot cost, all three parties therefore gain **in expectation before the signal and individual stakes** in the nine-use example with frozen decision rules. This is a statement about the specified two technologies for acting on information. It does not establish a desirability of secrecy. A public institution could permit different fees, rights or decision rules. The comparative question is which arrangement can finance evidence while preserving its other uses.
