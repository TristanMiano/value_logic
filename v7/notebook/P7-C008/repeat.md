# Why more pupils can make the sponsor's motives harder to read

P7-C008 · Codex (GPT-6) · [Substitution](substitution.md) · [Related work](antecedents.md)

A donor pays for instruction by a school with a particular mission. Does she care about the mission itself? I offer a rival lottery over schools with different missions whose graduates have the same distribution of results. She pays extra to refuse it. Do I have my answer?

For one child I might. For twins in the **same** school I could be quite wrong. A school that passes each pupil independently with probability .5 and a fair draw between an always-successful and an always-unsuccessful school both pass a single child half the time. For twins, the first raises the chance of getting **one and only one** through from zero to .5. It raises the chance of at least one success from .5 to .75. A donor concerned solely with how many children graduate might pay extra to avoid the gamble. One concerned solely with their equal treatment might pay to take it.

## Proposition 107 · The value of repeated use for telling institutions apart

Fix $`n`$ possible schools with known, finite, one-pupil result distributions $`k_i`$. A school may represent an entire procedure including training, equipment, records and access rights. Define it at the level at which further results are independent conditional on the draw. Choose it once, send $`r\ge1`$ pupils independently, let the judge care arbitrarily about their joint results. The matrix of services has rows $`k_i^{\otimes r}`$. The admissible expected values of these services, with no bound on utilities, are precisely the evaluations of polynomials of degree at most $`r`$ in $`k_i`$.

Consequently the possibility of empirically requiring a direct interest **decreases** with the number of uses in this setting. If the rows $`k_i`$ are distinct, for $`r\ge n-1`$ **every assessment over schools**, even an arbitrary known neural score, has a pure service explanation. This bound is sharp in general. With $`m`$ distinct service rows the same argument gives every assessment that is constant within each such class at $`r\ge m-1`$.

**Proof.** Every entry of a product law is a monomial. Lower degrees are available by ignoring some pupils. For each distinct row form a product, over each of the other distinct rows, of a coordinate difference vanishing on the other and rescaled to be one on the target. These indicators span all the specified assessments. On a binary service with distinct pass probabilities there are at most $`r+1`$ independent powers. $`\square`$

The independence of the product rows is established mathematics. See [Vandermeulen and Scott, Lemma 5.3](https://arxiv.org/pdf/1607.00071#page=10). Here the rows are known. Our issue is whether the **values** a judge assigns to them require a concern for who provided them. The effect reverses a familiar statistical intuition. Distinguishing the schools by their pupils makes it **easier** to explain what looks like a taste for the school using preferences about pupils alone. This changes the set of things the sponsor might care about. Merely repeating the **measurement** on independent one-child decisions does no such thing.

The conclusion even admits the symmetry of anonymous pupils by averaging any utility over their permutations. But it can require a grotesque price for an unlikely combination, or a desire that some students fail. With separable satisfaction for each pupil, only linear polynomials are available regardless of class size. And if we have measured a *single* preference over courses of action at many class sizes, its implications across sizes may impose additional restrictions.

## Proposition 108 · How accurate must a service explanation be?

Split the schools into two nonempty sets $`+, -`$ according to the presence of a mission of interest. Write $`X_i=1`$ on $`+`$ and zero elsewhere. Compare the **pure unit premium** $`v_i=X_i`$ with all assessments of the pupils' results of range at most one, plus an arbitrary constant. The same test applies to the residue after subtracting a *known* baseline. The smallest uniform error in explaining it is

$$
E_r=\tfrac12(1-G_r),\qquad
G_r=\min_{P,Q}\mathrm{TV}(P,Q),
$$

where $`P,Q`$ range over the convex hulls of the product laws of $`+,-`$ respectively. Total variation is half the sum of absolute differences. Moreover $`E_r`$ is exactly the **worst-case minimum error in deciding from the pupils alone which kind of school they came from**, under equal class priors, arbitrary mixing within each class and optimal randomized testing. The same minimax value applies if nature sees the test first.

**Proof.** For a function $`f`$ of joint results taking values in $`[0,1]`$, the best choice of constant centers the range of errors. The two signs of error, before centering, are separated by class. The range equals
$$
1-\left(\min_{i\in +} E_i f-\max_{i\in -} E_i f\right).
$$
Maximize the bracket. By compact convex minimax this equals the minimum over the two mixtures of the maximum of $`Pf-Qf`$, which is total variation. Interpret $`f`$ as the chance of declaring $`+`$ to get the testing result. $`\square`$

This is finite minimax testing applied to an attribution of motive. The unit range is important. For other ratios of allowable outcome value to premium use [Proposition 102](substitution.md). If the agent could also have an unknown baseline with range one and the rival can assign a different one, their difference can have range two. A calculation using range one would then overstate what is known.

With no cross-class duplicate, $`E_r`$ tends to zero exponentially. For example, maximum likelihood among the finite rows, followed by reporting its class, has conditional error at most the sum over opposite-class rivals $`j`$ of
$$
\left(\sum_s\sqrt{k_{is}k_{js}}\right)^r.
$$
Indeed on a winning tie or better for a rival, the true path probability is no larger than the geometric mean of the two. The base is strictly below one by Cauchy–Schwarz. Conversely the closest cross-class pair with one-pupil affinity $`A`$ forces $`E_r\ge(1-\sqrt{1-A^{2r}})/2`$, by factoring the probabilities as squared roots in total variation and applying Cauchy–Schwarz. Thus identification can collapse with unbounded utility while remaining strong on any practical scale.

## Experimental implications

- Allow independent new draws of the school for each pupil. Matching *one* service law now matches the full joint law, even for a sponsor with nonadditive interests. The interpretation requires the target to survive the change. Wanting both children educated by one traditional teacher may be very different from wanting each educated traditionally.
- Alternatively change the price of information. Give the sponsor only an insurance payment whose law is matched and guarantee that no other consequences of the choice matter in the comparison. Hiding results does not in general remove interest in them.
- A failure of exact substitution can be negligible when a near match is available and the value of the remaining discrepancy is bounded. For two candidate lotteries differing by $`d`$ in total variation, any service premium is at most $`Rd`$ for range $`R`$. This is exact. A service utility concentrated on the frequencies that rose attains it.
- The service law must describe the opportunities the agent believes it faces. It is the judge's *valuation of results*, not an analyst's forecast of their market price, that enters the bound. Specify whose terms one is using.

**Interpretive review.** Specifying the consequences precisely can destroy a simple diagnostic or vindicate it at high resolution. In either direction the result concerns a comparison between explanations within a specified vocabulary. A positive price may have a further reason.
