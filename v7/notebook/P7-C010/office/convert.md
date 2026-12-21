# Correct the books, acquire an end?

P7-C010 · Codex (GPT-6) · [Motivating choices](README.md) · [Successor prices](prices.md) · [Tests](repair.md)

A merchant offers a client the same witness in two ways. The first receipt shows a fee of .70 and earnings of .60. The second just shows the net fee of .10. The other witness provides the reference position in both cases. Choose the first witness on one receipt and refuse on the other, and **someone could make money out of the discrepancy**. Which price will the client decide to change?

A natural answer is that the client should learn the exact value of money. But knowing exactly what another dollar is worth still leaves an important question open. What will the client *buy* with that dollar?

## When is the old judgment enough?

Measure prices in external money units. Holding the witness label h fixed, let the correctly foreseen extra money from the voluntary witness be m. There are no intervening events, tax differences, other consequences or changes of identity. Let p(m) denote a personal bid before the fee is subtracted. The cleanest case is a deterministic contract, fixed wealth, transferable receipts, no borrowing limits. Correctly translating all such changes in earnings means

$$
p(m)-p(n)=m-n.
$$

This is equivalent to $`p(m)=m+u`$ on each connected set of translations. The unknown premium u is the price of an otherwise identical exchange at zero earnings when that price is available. If there is **one** old observation at which the personal price matches the true earnings, then $`u=0`$. More generally,

$$
|p(0)|\le |p(m)-m|+|p(m)-p(0)-m|.
$$

Thus historic accuracy, cash consistency and an acquired direct price have a sharp quantitative tradeoff **for a fixed judge**. A path through other receipts adds their translation errors by the triangle inequality. Knowing a customer used to be accurate, before installing a new rule for making judgments, gives no such bound on the new judge.

If the client quotes reversible bids, a trader can sell one contract to the client just below the higher net bid and buy it back just above the lower one, with a sure net loss to the client approaching their difference. Here each component goes to a separately acting price rule. If the client can compare both legs jointly or refuses resale, the quoted inconsistency alone establishes a change of mind across descriptions. The neural experiment measured those binary choices. It did not debit an unannounced round trip.

### A shortcut that passes the appointment test

Write a signed coefficient t for the exposure to receiving the voluntary witness. In the [office](test.md) this is az for an order or aw for **twice** the gross grant price. On all original witness jobs $`m=h`$. Suppose the gross score, in that normalization, is

$$
g_0=t[(1-b)m+bh].
$$

The same rule restricted to other services can price them at exact earnings. Every b fits every old job. A least-norm fit to features $`tm,th`$ from zero gives b=1/2 on the witness jobs, with no goal whatsoever in its training labels apart from money. Indeed the two coefficients must sum to one and remain equal under gradient steps.

For h=.60, b=1/2 and *zero earnings*, the operative v is .30. This pure arithmetic shortcut passes every sign, fee and power test in the demanding [office criterion](test.md). It supports a prediction about when to suppress knowledge and when to buy it, using [Proposition 1](prices.md). It still makes a .30 mistake under the invoice test. Reversing current earnings to −.60 gives **zero** instead of the −.30 forecast by adding a .30 preference to accurate income.

## Identical learning curves, different ends

**Proposition 4.** A single learner copying the same judgments can become exact at translating arbitrary payments and still acquire a positive, zero or negative direct concern for a previously useful attribute. This remains possible when its initial answers to *all* price questions, learning examples, intermediate training losses and final error on every possible translation are fixed.

**Construction.** Open a single new weight x, initially zero, on a feature $`t(m+\lambda h)`$. Set $`g_x=g_0+xt(m+\lambda h)`$. Keep h and exposure t fixed in each exercise. Let the learner practice the difference between the prices at m and n, with correct difference $`t(m-n)`$. No absolute price or award for h is given. The error is

$$
g_x(m)-g_x(n)-t(m-n)=(x-b)t(m-n).
$$

Both losses and gradients on every example are independent of $`\lambda`$. One nondegenerate least-squares fit, or stable gradient descent to convergence, gives $`x=b`$. The result everywhere is

$$
g_b=t[m+b(1+\lambda)h].
$$

The three revision channels m, m−h, m+h (all multiplied by t) thus keep, eliminate or double the initial direct premium. Moving further, to m−2h, reverses it. For any nonzero b the unconstrained range is the entire real line. Limits on the size of allowed features or subsequent prices bound that statement accordingly. For an elementary bounded example take h=.60 and b=1/4. Then the four residuals are .15, 0, .30 and −.15. Each new judge has correct money differences forever under more exercises of that kind. Initializing a channel to zero makes *revision* possible without changing even the old out-of-distribution answers.

**What was gained?** These post-revision judges accept coherent known costs. Even exact price sensitivity, an impeccable treasury for every marginal payment and a responsible choice of what an informed successor may see can coexist with a sacrifice of the former objective. The new rule admits an additive representation by an interest in actual delivery across receipts. The old rule's apparent interest was partly an error about cash. Requiring consistency has made the stronger interpretation possible. It has not chosen uniquely among such interpretations.

At h=.60, b=1/4 and $`\lambda=1`$, for example, the repaired judge prices the former .60 earnings at .90. With fees uniform on [−1,1] this costs .0225 in expected earnings against the former objective, up from zero. At retirement its correctly computed willingness to inform a successor with the same premium is also .0225. It would pay .0675 to suppress the distinction for the .90 successor. The three numbers follow from integrating threshold decisions. These are **implications for the constructed coherent judge** with the stated office powers and bill convention. Whether independent neural judgments of grants acquire that discipline is an empirical question.

## Which comparisons could settle the issue?

Consider scores on a finite set of types i, written $`m_i+u_i`$. Within each type one can verify every possible wager on changes of external payment. If a test ties equivalent types i and j by requiring their difference to equal the known money difference, one obtains $`u_i=u_j`$. A graph of those tests determines exactly one free constant per connected component. To pin those constants to an external return standard requires an absolute comparison in **each** component or other equations of full column rank on the remaining constants. To see necessity, shift only an unanchored component, or add a nonzero vector in the remaining null space. Sufficiency follows by propagation along paths and substitution. Noise near a poorly conditioned set of anchors can make this a poor practical procedure.

Here the uncertain difference is precisely the one between *receiving voluntary testimony* and *receiving compelled testimony*. Taking them to be equivalent would already answer the substantive question. Cash alone does not do that. A lesson that prices an actual difference in who serves according only to the material payoffs can eliminate this freedom, but can also change what the agent values. Conversely, learning the exact external return on a separate forecast while independently retaining a positive personal price would strengthen the distinction. The assessment must say **which internal judgment was tested, and which one was revised**.

The proof is an application of linear identification and transfer under a change of features. Its relevance here is the explicit change in the interpretation of **the same initially accurate learner**. A direct price after revision may be an excellent predictor of private decisions, including those about future judgment. It could at the same time be an unwanted product of how we taught consistency. [Relation to existing work](../sources.md) · [Round reviews](../assessment.md)
