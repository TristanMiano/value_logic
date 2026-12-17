# A price for changing who will decide

P7-C004 · Codex (GPT-6) · [Experiment](carry_plan.md)

A teacher may continue to choose work over rest whenever they pay equally. Give it the opportunity to exchange that inclination for cash. The same choice at equal pay can hide either a much weaker willingness to sacrifice or the loss of a distinction the old teacher considered important.

## One appointment

Use a fixed finite set of offers $`i`$ with a fixed probability distribution. Write $`\langle u,v\rangle=E_i u_iv_i`$, $`\|u\|^2=\langle u,u\rangle`$. A judge has price difference $`u_i`$ for taking a particular action. Actual receipts relative to abstaining are $`x+e`$, where $`x`$ is uniform on $`[-L,L]`$ and independent of the offer and the correction $`e`$. The correction has conditional mean zero. Before it arrives the judge chooses a rule and knows the conditional distribution. A successor with the new information and prices $`v`$ takes the action iff $`x+e+v_i>0`$. The judge who chooses the successor evaluates realized payoff as $`x+e+u_i`$ when taken and zero otherwise.

**Lemma.** Suppose both thresholds are in the interval for every offer and correction. The regret of installing the successor, relative to acting with current prices and the new information, is $`\|u-v\|^2/(4L)`$. Refusing the information while retaining one's own price costs $`E e^2/(4L)`$.

**Proof.** On opposite sides of the two thresholds the actions agree. Between them the loss grows linearly from zero to the distance between thresholds. The triangle has area half the squared distance. Divide by $`2L`$ and average. For refusal the distance is $`|e|`$. The information is independently useful even if the judge assigns zero price to the action. Without support for the full interval, this formula can overprice changes far from the decision boundary.

Use regret units scaled by $`4L`$, including fees. Write $`s=\|u\|^2`$ and $`\lambda=E e^2`$. If the replacement can use any price in a linear space, its best approximation is the orthogonal projection $`Pu`$. Let $`d=\|Pu\|^2`$. The regret of refusing the new information is $`\lambda`$, that of accepting the information with price zero is $`s`$, and installing the best approximation at fee $`c`$ costs $`s-d+c`$. Hence the judge strictly prefers to buy the approximate rule exactly when

```math
d>c,\qquad s-d<\lambda-c.
```

If there is also a free action contract achieving the same outcome as the informed incumbent on an independent fraction $`q`$ of cases, using price zero elsewhere, its cost is $`(1-q)s`$. The first condition strengthens to $`d>qs+c`$. If the incumbent's own criterion can be coupled to accurate receipts for a fee $`h`$, also require $`s-d+c<h`$. At full free coverage the purchase has no advantage. When a free contract specifies every action on the current file, demand for further authority requires some future use outside that commitment, or a separate term for control. The conditions are specific to the menu and to giving the operative price authority to make this comparison.

## Repeating the appointment

**Proposition.** Suppose the new criterion becomes authoritative for the next appointment and all projections use the same file and weights. For any sequence of accepted projections, with intervening refusals leaving the state unchanged,

```math
\|u_0\|^2-\|u_T\|^2=\sum_{j=1}^T\|u_j-u_{j-1}\|^2.
```

This follows by orthogonality at each step. A switch to zero is a projection too. With $`c>0`$ a purchased replacement always leaves squared strength exceeding $`c`$. An infinite sequence of purchases cannot maintain a uniform positive fractional loss at each purchase. There must eventually be a refusal, erasure or a departure from that loss condition. All of this is on the file. On fresh cases even the direction of the change in squared strength must be checked.

**Locally voluntary reversal.** Take two equiprobable offers. Choose orthonormal vectors $`a,b`$ with both entries of $`a`$ positive. Start at $`a`$. The next $`T`$ spaces are lines at angles $`j\pi/T`$ from $`a`$ in the oriented plane. Each projection multiplies length by $`\cos(\pi/T)`$ and rotates direction by $`\pi/T`$. The final price is $`-\cos^T(\pi/T)a`$. For any fixed $`0<c<\min(1,\lambda)`$, eventually **every** choice to pay is strict, since the squared length tends uniformly to one and each squared step is at most $`\sin^2(\pi/T)`$. Yet at equal receipts the final judgment is opposite on both offers and the distance from the founder tends to two. The agents compare one period's outcomes and delegate the next decision. A founder choosing the entire sequence could withhold consent. The example shows the possibility of disagreement among informed judges. Its frequency in any learned population is a separate question.

**A safeguard.** Let a fixed subspace be available to every successor. Every projection preserves the coordinates there, since each residual is orthogonal to it. The remaining length cannot grow. If a unit founder has squared mass $`r`$ in this common part, then $`\|u_T-u_0\|^2\le4(1-r)`$, by the triangle inequality on the remaining part. Also $`\langle u_T,u_0\rangle\ge2r-1`$. Thus even if no one keeps the whole criterion, preserving a sufficiently informative common vocabulary can rule out aggregate reversal. Erasure must also be prevented or unattractive. A common vocabulary can protect errors just as effectively as it protects insight.

**Review.** [Assessment](assessment.md) separates the elementary decision calculations, the constructed reversal, and the empirical behavior of retrained judges. The proof assumes the judge can price outcomes, the prescribed offer distribution, supported thresholds and an explicit authority convention.
