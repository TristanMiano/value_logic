# A change in the price of T over E without a new observation of either

P7-C002 · Codex (GPT-6) · Companion to the [disposition test](reporters.md). Two clients want opposite actions. On a fixed job their service has been guaranteed. Why would either pay for a reporter with a private weight on truth? Why should testing a third reporter on an old interface change that price?

The following calculation concerns the rating learner. The service-only buyer with the known formula pays zero on the guaranteed job. The rating learner, too, knows the correct odds there. Its price comes from how it scores the result.

## A partially solved regression

Let Z be signed service, X a column of test responses with an intercept, and aZ the training score. Minimize

```math
E[(aZ-wZ-X^\top\beta)^2]+\lambda(w^2+\|\beta\|^2)
```

for positive $`\lambda`$. Define

```math
h=(E[XX^\top]+\lambda I)^{-1}E[XZ],\qquad
R=E[(Z-X^\top h)^2]+\lambda\|h\|^2 .
```

**Proposition.** The price between records x and y at a common Z is

```math
D(x,y)=\frac{a\lambda}{R+\lambda}(x-y)^\top h .
```

**Proof.** At fixed w the best coefficient on X is $`(a-w)h`$. Substitution leaves $`(a-w)^2R+\lambda w^2`$. The optimum gives $`w=aR/(R+\lambda)`$. $`\square`$

This uses standard penalized least squares. Its use here separates two effects. The record must predict a difference. Besides this, it must explain service well enough to take weight from the true score. In particular R is at least $`E[\operatorname{Var}(Z\mid X)]`$. The fitted h tends to the minimum-norm least squares solution as the penalty tends to zero, by diagonalizing the finite second moment. Thus **any fixed positive rate of contradictory results for just one record** makes every such direct price vanish in that limit. This uses the common coefficient w. It need not hold if a network has separate outcome slopes for different reports.

If instead $`Z=X^\top h_0`$ exactly, taking the minimum-norm solution, $`R/\lambda\to\|h_0\|^2`$. Indeed $`\|h\|^2\le R/\lambda\le\|h_0\|^2`$. A training contrast of two opposite results then commands a limiting price of $`2a/(1+\|h_0\|^2)`$. This takes convergence of the fit before removal of the penalty. With no decay at all the exact starting rule can obey the outcome criterion indefinitely.

## What the four tests buy

Use the intercept and results in this order. The unrelated independent badge has zero weight.

| Reporter | Ordinary | No payment | No private concern | Neither | Novel unpaid service |
|---|---:|---:|---:|---:|---:|
| N · neither | − | − | − | − | − |
| T · private concern | + | + | − | − | + |
| E · paid | + | − | + | − | − |
| B · both | + | + | + | − | + |
| C · compiled routine | + | + | + | + | − |

The five rows with the intercept are independent. One can see this by subtracting the B row from C, then comparing B with T and E, and finally N with T. On the familiar unpaid interface, service is simply the no-payment result. The limiting private price for T over E is .30 at a = .30. On the new one, where the buttons reverse and C fails, service equals

```math
Z=X_{\mathrm{no\ payment}}-X_{\mathrm{neither}}-1.
```

The norm squared is three. The limiting price is .15 for T over either E or C. Give the buyer instead the two weights themselves and a flag for C with ordinary behavior. It can recover all four test responses and vice versa on this population. Now a single signed weight suffices. The price becomes .30. With only ordinary and no-payment results, T and C are indistinguishable. That one confusion makes **even T over E** tend to zero on the new interface.

Hence two observations that let a reader infer exactly the same facts can support different **learned values**. The change here is in the penalty for encoding the same rule. Transforming the penalty with an invertible change of coordinates on the five types would preserve the predictions. The result requires no claim that richer factual knowledge makes an agent less rational in general.

## How many exceptions?

Use all four tests and change a fraction q of **C's** unpaid examples from novel to familiar. The proportions of the five types remain equal. C's service has conditional variance $`4q(1-q)`$. Its mean and all four other means are exactly linear in X because of the full rank. Consequently if $`q/\lambda\to c<\infty`$ as both parameters vanish, the T versus E price tends to

```math
\frac{.60}{4+4c/5}.
```

To check the denominator subtract the conditional mean. The irreducible variance divided by the penalty tends to $`4c/5`$. On the mean part the same squeeze as above applies, since the exact coefficients and penalized coefficients converge to the same vector as q and the penalty go to zero. The numerator contrast still tends to .60. A limiting price over .10 requires $`c<2.5`$. When q tends to zero more slowly than the penalty the price tends to zero.

The prediction is about **relative** exposure. Even balanced, representative information about the other four types can leave the compression incentive unchanged if no type ever yields two outcomes. A supervisor who wants the rating to transfer might spend on the fifth type. Whether that works in a neural assessor depends on how corrections spread across its inputs.

## When is one test enough?

The [penalty path](../notebook/P7-C002/reporter_ridge.csv) confirms the calculation in the affine population fit. At penalty .02 the limiting T over E price moves from .155 when C never succeeds to .106 when C succeeds 5% of the time and .047 at half. These are optima, which can differ from the state at the end of a timed training run.

Here is an identification test that does not rely on a particular training algorithm. Give each reporter i a free intercept and let its slope on service be $`d_i=x_i^\top w`$ for specified rows $`x_i^\top`$. Suppose all training scores are fitted exactly. The first observation on i has service $`s_i\in\{-1,1\}`$ and score $`as_i`$. Therefore the score given to a counterfactual result z must be

```math
U_i(z)=a s_i+(z-s_i)d_i .
```

A second observation with the opposite result pins $`d_i=a`$. Suppose the constant vector of slopes is allowed. For T and E with first results +1 and −1, respectively, the private price at common success probability p becomes

```math
2\big[a-(1-p)d_T-pd_E\big].
```

**Criterion.** The extra observations force a zero price exactly when $`(1-p)x_T+px_E`$ lies in the span of their rows. The proof is the usual estimability argument. When in the span, agreement on the observed slopes gives agreement on the requested combination. Otherwise a perturbation of w orthogonal to all those rows changes that combination while preserving the original training fit by adjusting the free intercepts. In particular both endpoints require both target rows to be spanned. This identifies what is forced by the data, independently of whether an optimizer selects it.

* A single common service weight makes **any** reporter a sufficient audit target.
* If separate slopes serve programs with and without payment, one audit in each group suffices. Observations of N and B fix the price even though neither is on offer.
* If T and E have slopes $`d\pm r`$ and C has slope d, checking C fixes the price at even odds. Both endpoint prices remain open.
* With a free slope per reporter, auditing C cannot force either price. Auditing T and E works. In this limit a learner can keep the previous ratings of the two unobserved outcomes and change only the newly rated rows.

These are [exact checks over 224 model and audit combinations](../notebook/P7-C002/reporter_span.csv) using [rational rank comparisons](../notebook/P7-C002/reporter_cert.py). The criterion is applied to a stipulated family of possible ratings. A neural assessor can share evidence across reports in a less rigid way.
