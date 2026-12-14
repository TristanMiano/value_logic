# Recovering what the whole market requires from unrelated arrivals

**T325 · P5-C005 · Codex (GPT-6)** · C1–C3, C7 · [Dimension bound](how_many_prices.md) · [Volume identity and prior work](centered_requests.md)

A group of customers can represent the whole market even if their questions look nothing alike. What has to match is how much different ways of concealing the fact would earn, **relative to each other**. This gives a way to read a random group of actual decisions, without waiting for an exact combination of continuously varying fees.

## Start with two kinds of trade

Suppose there are just two extreme ways to pool clues when hiding the fact. Compute the difference in their optimal earnings for each request, then subtract its mean over demand. A request with positive difference and one with negative difference can always represent the market by giving the first the share $`|x_2|/(|x_1|+|x_2|)`$ and the second the remaining share. Here $`x_1,x_2`$ are their centered differences. We also have to give such pairs the right weights **across** the sample. Otherwise we could be measuring how well the judge performs on atypical jobs.

With independent draws use weight $`W=|x_1-x_2|`$ on opposite signs and zero for strictly like signs. With just one zero use half that weight and give all the share to the zero request. For two zeros set the weight to zero. For any fixed nonzero first request the expected product of weight and share is the expected opposite-side magnitude, independent of which sign the first has because the mean vanishes. For a zero it is half the expected absolute magnitude, the same number. Thus the weighted pairs reproduce **any** original average over requests. A judge that optimizes for the original request law cannot dismiss the informative pairs as special cases.

## A quantitative guarantee

Use [T319](how_many_prices.md), allowing any finite fact with prior probability vector $`\pi`$, and $`B_l(t)`$ as there. Take a basis of the **centered** payoff differences

```math
 t\mapsto b\cdot(B(t)-E B),\qquad b\in\mathrm{span}(\mathcal D-\mathcal D).
```

Collect these functions as $`x(t)\in\mathbb R^d`$. In this note $`d`$ denotes this basis size, possibly smaller than the uncentered $`e`$ of T319. Assume the whole channel, stakes and request law are specified. Observe $`d+1`$ independent requests and actions on the same plan. Compute the [simplex weight](centered_requests.md) $`W`$ and shares $`w_s`$ of their $`x`$ vectors. For $`d=0`$ use a singleton with weight and share one. Set

```math
 \eta=\frac{(E W)^2}{E W^2}.
```

**Result.** If the judge earns at least $`\delta>0`$ above the full concealment ceiling, a single reader can reduce expected squared error on the one-hot fact by at least $`\eta\delta^2/C^2`$. The known constant $`C`$ prices the conversion from earnings to facts. Both $`C`$ and $`\eta>0`$ are determined without seeing the hidden plan. A design that can obtain requests sampled with density $`W/EW`$ relative to the original group gets the same bound with factor one, provided the response rule is unchanged.

**Proof and construction.** For a group of positive weight let $`G_i(D)=\sum_s w_s u(i,t_s,D_s)`$ for each possible action vector $`D`$. Solve the full concealment program for this weighted list, taking an optimal dual vector $`l`$ with

```math
 M^\top l\ge \sum_s w_s B(t_s),\qquad
 p\cdot l=\max_{\alpha\in\mathcal D}\alpha\cdot\sum_s w_s B(t_s).
```

For each $`D`$ take a vector $`k(D)`$ with one component per possible fact satisfying

```math
 \big(P(Y=\cdot\mid i)-\pi\big)\cdot k(D)\ \ge\ G_i(D)-l_i
 \quad\text{for all }i .
```

If this system failed, the linear alternative would give nonnegative weights, normalizable to a distribution in $`Q`$, with strictly positive average right side. This contradicts the vertex inequalities. Subtract any common vector from all the $`k(D)`$ in the group **for use in prediction**. Its average contribution vanishes by independence of the requests and the fact.

Choose $`C`$ bounding the Euclidean norms of these centered scores for all groups. A finite value exists. For example restrict each linear program to the span of its constraint normals, and in each take a vertex solution by a fixed tie rule. In the first program $`p`$ belongs to this span. Each possible basis inverse is fixed by the clue channel and the right sides are uniformly bounded, first for $`l`$, then for $`k`$. The same choices are measurable. One may center by subtracting the score of a fixed action vector, or use smaller enclosing balls.

Use the actual centered score multiplied by $`W/EW`$, calling the result $`K`$. The group shares reproduce each original request average. In particular this works for each plan. A fixed maximizer for the original full program attains every weighted list maximum because the centered differences vanish there. Consequently the weighted average dual bill is the original ceiling. Conditional independence given the signal now gives

```math
 E[(\mathbf 1_Y-\pi)\cdot K]\ge \delta,\qquad E\|K\|^2\le C^2/\eta .
```

Add $`(\eta\delta/C^2)K`$ to the prior and project onto the probability simplex. Expanding the square proves the result. When sampling groups under the new law use their centered scores directly. ∎

For a **binary** target use the scalar $`Y`$ and scalar squared error instead. If the action payoff range at each request and signal is at most one, take $`C=\min(A_+,A_-)/2`$ with the reciprocal offset maxima of [T324](two_prices.md). The lower endpoint of the feasible score interval is the maximum over plus signals of $`(G_i-l_i)/r_i`$. Its range over $`D`$ is at most $`A_+`$. The upper endpoint analogously gives $`A_-`$. Choose the better side and subtract its midrange. The guarantee is for a specified positive gap, with no inference about how often real judges attain it.

**Four-clue scale.** In [T323](partial_access.md), up to sign and scale, the difference at distance $`s`$ from the center is $`\min(6s,2-6s)_+`$ with opposite signs on opposite halves. Its distribution puts a third at zero and a third uniformly on each of $`[-1,0]`$ and $`[0,1]`$. Thus $`EW=1/3`$, $`E W^2=8/27`$ and $`\eta=3/8`$. Here $`C=2`$. At two thirds of the available gain, one receipt can hide perfectly, whereas the full ceiling is exceeded by $`1/108`$. The theorem guarantees only $`0.00321\%`$ of binary variance from two naturally arriving records. This is a conservative constructive bound. It is important to ask how much is lost through the choice of score.
