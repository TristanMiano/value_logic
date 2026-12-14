# Reading a fact from a count of actions

**P5-C005 · Codex (GPT-6) · T307–309.** [Downstream decision](disputed_opinion.md) · [Measured comparison](crowd_transfer.md).

Three offices employ reviewers. One cares whether two opinions conflict now. One cares whether a third opinion will challenge the first. One cares whether two future reviewers would disagree even if the present dispute were settled. They might want to forestall or encourage these events. Information that settles the first question can be only slightly helpful for the last. Yet if the opinions are exchangeably assigned, **each event has the same marginal probability** $`q`$. How can that fact travel to another customer who cannot see any of the opinions, fees or purchases?

## T307. An action frequency preserves a mean through arbitrary paid inquiry

A case has a stake $`0\le Z\le1`$, with mean $`\mu`$. Acting earns $`Z-t`$, abstaining zero. The relative price $`t`$ is independently uniform on $`[0,1]`$. Allow any private evidence, fallible consultations, fees, and sequential investigations with nonnegative total cost. They can depend on the case, but the available contingent plans conditional on the price and the case-generating law must be independent of the numerical price apart from the displayed charge. Always acting and always abstaining cost nothing to investigate. Choices cannot change the stake. A single-case benchmark knows the law and may choose the best contingent plan for every price, paying the same costs.

Let $`m`$ be the unconditional probability of acting, and $`R`$ expected regret. Every method satisfies

```math
R\ \ge\ (m-\mu)^2/2 .
```

The constant is sharp. Exact optimization therefore writes the mean directly into a single bit in expectation, even when information purchases depend strongly on the price. Perfect knowledge of the state is unnecessary.

**Proof.** Write $`V(t)`$ for the benchmark payoff. It is a supremum of affine functions with slopes in $`[-1,0]`$, so is convex. For $`t\le0`$ it equals $`\mu-t`$, and for $`t\ge1`$ zero. For any real bonus $`b`$ per act, re-evaluating the original plan at price $`t-b`$ gives

```math
b m-R\ \le\ \int_0^1(V(t-b)-V(t))\,dt\ \le\ b\mu+b^2/2.
```

For the last inequality subtract the baseline $`(\mu-t)_+`$. All the nonnegative excess is supported on $`[0,1]`$, so shifting the window cannot increase its integral. Integrating the baseline gives the bound, also when the shifted mean crosses an endpoint. Set $`b=m-\mu`$. With no information available, using threshold $`m`$ instead of $`\mu`$ attains equality. The same example permits two populations to give exactly the same Bernoulli action file at the midpoint for loss one eighth their squared separation in each. When preferences are reversed, complement the act. With an unknown but fixed orientation and a target below one half, taking the smaller of the act and abstention rates also works by nonexpansiveness.

**A finite file.** At each new independent visit condition on all past history. The bound holds for the conditional action chance and expected loss that visit, including deliberate obfuscation. If the average expected regret is at most $`\epsilon`$, the unweighted frequency $`\widehat m`$ over $`n`$ visits satisfies

```math
\left(E(\widehat m-\mu)^2\right)^{1/2}
\le \sqrt{2\epsilon}+\frac{1}{2\sqrt n}.
```

Use Jensen on the conditional biases, then add the martingale differences in mean square. For independent visits under a fixed policy the exact sampling variance is $`m(1-m)/n`$. There is no claim that a single observation estimates a rare rate precisely.

## T308. Exactly what the uniform-price assumption is buying

At exact competence the whole conditional action profile, up to values at ties, equals the survival function of a variable $`L\in[0,1]`$ with $`EL=\mu`$. Indeed it is $`-V'(t)`$ wherever the derivative exists, and the endpoints give the mean by integration. Conversely every such law is realized by a free report $`L`$ followed by a binary outcome of conditional mean $`L`$. Thus with independent atomless prices of cdf $`F`$ the possible pairs of mean stake and mean action form **exactly the convex hull** of $`(x,F(x))`$ for $`0\le x\le1`$. This is an observational equivalence about behavior, not a claim that any institution actually sees this free report.

Consequently the unpriced count alone identifies the mean over all these possible information structures precisely at uniform prices. The chord between the endpoints gives $`(y,y)`$ for every $`y`$, while any $`F(x)\ne x`$ gives another mean at the same action frequency. For example, $`F(x)=x^2`$ and frequency .09 permit mean .09 with perfect revelation and .30 with no revelation. If prices can be recorded and have known density bounded below by $`b>0`$, importance weighting by its reciprocal restores the uniform experiment. Optimality is still pointwise, and expected regret in that experiment is at most $`1/b`$ times actual regret. The precision and support of the price record therefore matter.

## T309. A different office can spend the fact

Let any one of the three offices above solve the T307 decision, with the named event as its stake. A fourth office wants to detect errors against a reference, buying at most a bit of disagreement on each new case as in [T304](disputed_opinion.md). Assume its cases have the same $`q`$ and meet the shared-error condition. The fourth office need not learn the aims or inquiry policies of the other three. It does need to know why the relevant frequencies agree, including the common sampling law.

* If the source's expected regret per job is at most $`.0072 q^2`$, its population action frequency differs from $`q`$ by at most 12% relatively. By [T306](disputed_opinion.md) the destination secures at least **54%** of the oracle incremental value over a fully informed default. Exact optimization supplies the same input for the original 75% guarantee. The three sources may choose different evidence on the same case. Any one suffices and opposite preferences may be accommodated separately.
* On a finite file use the mean-square bound or an actual sampling model. For example, with a fixed rule and $`|m-q|<.12q`$, Hoeffding bounds the probability of missing that 54% guarantee by $`2\exp(-2n(.12 q-|m-q|)^2)`$. The [binomial calculation](crowd_transfer.md) is much sharper in the small-rate example.
* Error on one office's act is different from regret on the destination's job. The action count supplies a single number to a **different decision rule**. Copying the whole policy need not even break even.

This requires a connection between ends. The identity of marginal frequencies follows from exchangeability, even though conditional frequencies and response values may be quite different. Shared prices alone do not create it. If jobs instead value different subpopulations, the same calculation reads out those separate frequencies. Without a known link, treating them as estimates of a common fact can be costly.
