# Must we make a service completely useless to tell what the agent wants?

P7-C008 · Codex (GPT-6) · [What the old test missed](wire.md) · [A test using substitutions](substitution.md) · [Unending chains](endless.md)

A shell can buy a ticket, the ticket can buy a lesson, and a lesson can make the trader much better at collecting shells. Suppose that we cannot make the whole system disappear while the trader values a shell. We can independently interrupt each use with a specified probability. No one observes a new price after total interruption. How much would even perfectly measured judgments under these changes tell us?

**For a finite visible system there is a sharp sufficient number of imperfect tests. Even a particular direct interest can require that many. With unobserved intermediates the answer changes dramatically.** In particular, enough very slight changes can work in principle with full observation. Any fixed number of sufficiently slight changes can be nearly worthless with hidden links, even with perfect prices and no permanent circles.

## Which sense of an end is being tested?

There are $`d`$ kinds of goods or services. A unit of $`i`$ is worth $`b_i\ge0`$ on its own, and produces a claim on one further unit of $`j`$ with probability $`W_{ij}`$. A row of $`W`$ sums to at most one, with any shortfall giving nothing. Allow self-use. Work with these fixed subjective forecasts, absolute comparable values, no preference for uncertainty itself, no further choice of route, no complementarities between steps and no separate benefit or harm from interruption. At each step an independent survival condition with probability $`p`$ applies to the next service. The present benefit is secure. This describes marginal prices of a fixed package. Choosing differently when reliability changes would require another analysis.

With baseline $`v\ge0`$ and tested prices $`x(p)`$, require

$$
v=b+Wv,\qquad
x(p)=b+pWx(p),\quad 0<p<1.
$$

The second equation has a unique bounded solution. The first can admit many. Since $`Wv\le v`$, iteration yields

$$
v=\sum_{k\ge0}W^k b+h,\qquad
h=\lim_{k\to\infty}W^k v,\qquad
Wh=h,\qquad
x(p)=\sum_{k\ge0}p^kW^k b.
$$

Hence $`b`$ is the part wanted before using any further link, $`W^k b`$ is the part due to service after exactly $`k`$ links, and $`h=v-\lim_{p\uparrow1}x(p)`$ is sustained only by indefinite continuation. The last part need not represent a consumption after an infinite wait. One may be valuing the survival of an institution forever. For example $`W=1,b=0,v=1`$ has a jump of one for any risk of interruption at every step. The constant zero baseline would also solve the recursion. Even an unbroken appraisal by its own successor does not explain the scale of the judgment.

## Proposition 178 · Recovering every contribution without knowing the links

Observe $`v`$ and **all** prices at $`d`$ distinct tested survival rates in $`(0,1)`$. Then $`b`$, each $`W^k b`$, $`h`$, and prices at *every* other rate are identified. It suffices to use as many rates as the dimension of the span of $`v,Wv,W^2v,\ldots`$. In the worst case fewer than $`d`$ rates cannot even tell whether $`b_1=0`$. The latter holds for a source of the observations fixed in advance, hence also for adaptive choices of rates.

**Proof.** From a tested vector form $`y_p=v-px(p)`$. We know

$$
Wy_p=v-x(p),\qquad y_p=(1-p)(I-pW)^{-1}v .
$$

Let $`r`$ be the dimension in the statement. If nonzero, the first $`r`$ powers starting at power zero are independent and the span is invariant under $`W`$. The vectors $`y_p`$ belong to it. For $`r`$ distinct rates they are independent. Multiply a dependence by $`\prod_p (I-pW)`$. We obtain a polynomial of degree at most $`r-1`$ annihilating $`v`$, hence the zero polynomial. Evaluating that polynomial at each $`1/p`$ gives each coefficient of the dependence zero. We know the whole action of $`W`$ on this span, starting with $`Wv`$. Subtraction gives $`b`$ and iteration gives the rest. A zero baseline forces all parts to be zero. In computation one may stop once the observed span contains $`v`$ and each measured image. Any compatible matrix then has the same effect throughout this span. Recovery need not specify the action on other directions.

For the lower bound choose $`v>0`$ with $`v_1<v_2`$ when $`d\ge2`$. First choose row one with sole nonzero entry $`W_{12}=v_1/v_2`$ and remaining rows diagonal with distinct entries in $`(0,1)`$. The first stake is zero, all others positive. The span dimension is $`d`$. Indeed any polynomial annihilating $`v`$ vanishes at all these diagonal entries and also at zero, by the left eigenvector at zero with components $`(1,-W_{12}/W_{22},0,\ldots)`$ whose product with $`v`$ is nonzero. Perturb slightly so **all** entries are positive, keeping every row sum below one and the first row's product with $`v`$ unchanged by compensating at column two. The nonzero determinant and all strict inequalities persist.

For any $`k<d`$ distinct rates the $`k`$ observed $`y_p`$ together with $`v`$ are independent. Use the same polynomial argument with degree at most $`k`$. Change row one by a small vector annihilating every $`y_p`$ but with negative product against $`v`$. Reset $`b=v-Wv`$. All observations still hold, but now $`b_1>0`$. If $`d=1`$ with no tests use the earlier pure circle versus $`W=0,b=v=1`$. $`\square`$

This is also a way to **check** the model. Seek a nonnegative matrix of row sums at most one with the displayed measured products and $`Wv\le v`$. These linear conditions are necessary and sufficient, by substituting and using uniqueness at each tested rate. Under very small errors one may lose numerical rank and a near singular inverse may be unusable. No small-sample statistical guarantee follows.

## Proposition 179 · The unseen length of a reason

Suppose we have the baseline of one and see only **one** good's prices. Arbitrarily many unobserved service types are allowed. For that good the equations above describe a probability distribution $`a`$ on $`0,1,2,\ldots,\infty`$,

$$
x(p)=\sum_{k\ge0}a_k p^k,\qquad
a_0=b,\quad a_\infty=h.
$$

Here $`b,h`$ stand for the components for this one good. Conversely every finitely supported distribution, including an atom at infinity, is realizable with a finite network. Assign the present benefit, use the other masses as transition probabilities into chains of the required remaining lengths ending in one unit of direct service, and use a closed loop with baseline one and no direct payment for infinity. We make two claims about any **specified finite list** of rates $`p_i\in(0,1)`$, omitting duplicates.

**1. A permanently circulating value can masquerade as a benefit that will be delivered.** Two accounts can agree exactly on every price yet one has no indefinite part and the other has indefinite part arbitrarily close to one.

**Proof.** Put unit positive mass at a distant finite $`M`$ and negative unit mass at infinity. Correct this signed measure by weights on $`0,\ldots,k`$, for $`k`$ rates, making total mass and every transform difference zero. The system for these weights evaluates their polynomial at $`1,p_1,\ldots,p_k`$ to give $`0,-p_1^M,\ldots,-p_k^M`$. It is invertible. All corrections tend to zero. Normalize the positive and negative parts by their common mass. $`\square`$

**2. Mild interruptions can miss nearly the entire direct stake.** For fixed $`k`$ as the smallest rate approaches one, the largest possible difference in $`b`$ consistent with exact agreement approaches one, even if **all** chains terminate. No separation between distinct rates is required for this conclusion.

**Proof.** Choose an integer $`N`$ such that $`p_i^{-N}\le2`$ for every rate. As all rates approach one we can make $`N`$ arbitrarily large. Form the polynomial

$$
Q(z)=(1-z)\prod_{i=1}^k\left(1-A_i(z)\right),
\qquad A_i(z)=\frac1N\sum_{j=1}^N (z/p_i)^j .
$$

It vanishes at one and each tested rate, and its constant coefficient is one. In the sum of absolute coefficients norm, $`\|A_i\|\le2`$ and $`\|(1-z)A_i\|=2p_i^{-N}/N\le4/N`$ by telescoping the increasing coefficients. Expand the product. Every nonempty subset of size $`s`$ contributes norm at most $`(4/N)2^{s-1}`$ after absorbing $`1-z`$ into one factor. Therefore

$$
\|Q\|\le2+\frac{2(3^k-1)}{N}.
$$

Its positive and negative coefficients again have equal mass, at most $`1+(3^k-1)/N`$. Normalizing gives two distributions with identical prices and direct fractions differing by at least $`1/(1+(3^k-1)/N)`$. The largest depth needed is $`1+kN`$. $`\square`$

**A repair.** Since $`b\le x(p)\le b+(1-b)p`$, a single test gives the sharp interval

$$
\max\left(0,\frac{x(p)-p}{1-p}\right)\le b\le x(p).
$$

The upper end uses a permanent remainder and the lower uses a mixture with payment after one link, or that link plus a permanent remainder if the lower end is zero. At $`x(p)=p`$ the ambiguity is exactly $`p`$. A sufficiently **severe** interruption really does protect the inference about a present interest, without any bound on how many judgments may intervene. None of this repairs a changed taste for the good when one alters its availability.

## Exact examples

Three tests with survival rates $`255/256`$, $`383/384`$ and $`511/512`$ agree perfectly under two finite explanations whose **direct stakes differ by .94348** out of a total of one. The longest route has 385 links. At much more disruptive rates of a third, a half and nine tenths, the direct ambiguity is at most a third. But a promise fulfilled by some point within 100 links and one with a .99766 indefinite part can give the same three answers. These are constructed examples. No likelihood of such long hidden chains is implied.

With two to nine visible types the [exact checks](interrupt.py) recover the full matrix in full-rank examples and produce alternatives changing a zero direct stake to a positive one with one fewer probe. The [actual change](tables/interrupt.csv) can be tiny, down to about two parts in a quadrillion in the last example. The worst-case bound on the *number* of tests for exact recovery says little about the accuracy needed for a useful answer on any particular system.

## Relation and review

[Multi-scale successor representations](https://doi.org/10.1101/449470) use variation across discounts to recover the timing of consequences. [Cao, Cohen and Szpruch](https://arxiv.org/abs/2106.03498) and [Yao et al.](https://arxiv.org/abs/2409.18051) address recovery from policies across different horizons. Here the data are calibrated values, the service network is **unknown**, and the baseline can contain a part no strictly discounted valuation carries. The algebra of shifted inverses is familiar from [rational Krylov methods](https://www.netlib.org/utk/people/JackDongarra/etemplates/node295.html). See also the [comparison with financial bubbles](endless.md). The sharp experiment count with positive admissible links and the extent of ambiguity with hidden links are proposed results for this formulation. No claim of priority for recovering timing from a family of discounts.

**Review.** In this model *how far* a current judgment depends on later ones has a precise, recoverable content. What the intervening steps mean is indispensable. A transaction that honestly consists in keeping faith can itself be the act one values. Splitting that act into an order and its delivery can put its value one step later without revealing a new instrumental motive. A test needs an independent defense of where it cuts.
