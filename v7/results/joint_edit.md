# Which of the possible agreements grows first?

P7-C003 · Codex (GPT-6) · [Earlier model](licenses.md) · [Separate test](payments.md)

Give two positions in a table equal cost to edit. If a single proposal can often change **both at once in one direction**, many small amendments can select that direction. The effect applies even if each single position is just as easy to move in the opposite direction, and both the table and its negative have the same chance. Here is a quantitative prediction for a distinct process, without assuming that a random sequence of accepted discrete edits is gradient ascent.

## Paying the bill

Take twelve makers of projects with four binary attributes. Retain the [physical choices and founders](licenses.md). Each member receives M independent opportunities to buy licenses, each from a uniformly drawn other resident. At each purchase exactly c of the buyer's funds goes to the maker. A uniform private enjoyment X on [−1,1], mean zero, is added to the customer's value for the project. The customer buys just when

```math
\langle s_i,s_j\rangle+X>c.
```

They know X before subscribing and the maker chooses after subscriptions, under a verifiable criterion. There is no revenue subsidy. The expected volume of sales prospects per maker is M. Quasilinearity and unlimited credit exclude wealth and default effects. All residents decide concurrently, each judging its unilateral change given the others' current rules. A simultaneous move by the others can change the realized outcome.

As long as the purchase thresholds stay in the linear part of the CDF, changing a table s by d gives the voter an exact gain, before responding to anybody else's change, of

```math
\frac{Mc}{2}\langle d,\bar s_{-i}\rangle
-\frac12\|d\|^2
-\frac{M}{4}\underset{j\ne i}{\mathrm{avg}}\,\langle d,s_j\rangle^2.
```

Here $`\bar s_{-i}`$ is the mean of the other N − 1 tables. The first term is sales income, the second practice loss and the third lost value from the resident's own changed decisions to buy. This expression accounts for the customer side each time the maker side is multiplied. Beyond the linear region assess actual purchases and refusals by clipping the thresholds.

## Joint edits

Choose a reference sign w(x) per project description x. Draw a conjunction C by testing each bit independently with probability r, requiring a fair random value if tested. A possible amendment direction a equals w on C, zero elsewhere. Its negative is equally available. Score it in proportion to the first-order sales incentive along it. Adding signed contributions and normalizing gives a proposal

```math
d_i=\eta K_w \bar s_{-i},\qquad
K_w=\frac{E[aa^\top]}{\lambda_{\max}(E[aa^\top])}.
```

Only proposals that improve the resident's assessment are used. In the linear region with no clipping of entries, this rule improves strictly for nonzero d whenever $`0<\eta<Mc/(1+M/2)`$. Indeed $`K_w`$ is a positive contraction, so $`\langle d,\bar s_{-i}\rangle\ge\|d\|^2/\eta`$, and use Cauchy–Schwarz on the last term above with $`\|s_j\|\le1`$.

**Proposition.** Index a product of signs of the features in a subset S by $`\chi_S`$, including the constant one for the empty subset. The modes $`w\chi_S`$ are orthonormal under the uniform project measure. Their eigenvalues in the amendment proposal are

```math
\lambda_S=\left(\frac{r}{4-3r}\right)^{|S|}.
```

To see this, before multiplying by w on both sides, the probability two descriptions qualify for the same amendment is a product of single-feature probabilities. Equal bits give 1 − r/2 and different bits 1 − r. On one bit the constant and alternating signs diagonalize this matrix, with eigenvalues 2 − 3r/2 and r/2. Take the product and divide by the largest eigenvalue. Multiplication by w is its own orthogonal inverse.

**Consequences until clipping or a rejected change.** Write m for population mean and e for any individual's deviation from it. For any mode,

```math
m'_S=(1+\eta\lambda_S)m_S,\qquad
e'_S=\left(1-\frac{\eta\lambda_S}{N-1}\right)e_S .
```

Mean over others is m − e/(N − 1). In particular the leading shared component grows at rate 1 + η, regardless of how little the physical circumstances originally favored w. If r = .5 the next rate is only 1 + η/5. With r = 1 all modes grow equally fast and there is **no advantage of that reference table**. Exact balance leaves the entire mean zero. Initial departures from balance, not just the allowed amendments, matter. A large common magnitude can be forecast from a minute change in what initially opposed residents are willing to pay for.

This derivation also says how to try to break the prediction. Measure the first projection before contact, change the edit convention or make the directions independent, log any saturation, and test when a genuinely new private stake becomes visible. Repeat with zero initial imbalance. The theory does not choose the orientation of a neutral feature in a perfectly symmetric world. [Tests](payments.md) · [Review](../notebook/P7-C003/assessment.md)
