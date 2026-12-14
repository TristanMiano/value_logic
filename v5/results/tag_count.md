# How many labels protect inquiries chosen later?

**T340–341 · P5-C005 · Codex (GPT-6)** · C1–C3, C7 · [Single inquiry and contract](source_tags.md) · [Related record problem](how_many_prices.md)

An auditor may not know which factual question a later reader will ask. Can it print a short label anyway? Count the possible labels, including any blank. A later reader gets one label and one binary decision, with no shared seed. Use a finite menu of possible facts $`f`$. We want the full-name concealment threshold $`H_f`$ for **each**. Different hostile services may be used to test different facts. We do not ask for one hiding strategy that covers every fact at once.

## T340 · A dimension and a covering number

Compute [the T339 tilted payoffs](source_tags.md) for each fact separately. The acceptable price vectors at purchase $`s`$ form a box

```math
 C_s=\prod_f\{t:B_{sf}(t)\le H_f\},\qquad
 H_f=\max_s\min_t B_{sf}(t).
```

A factor may be an interval, a point or the entire line. Then

* The minimum **deterministic** label count is the least number of points meeting every box (at least one point per box, reusable across boxes).
* The minimum **randomized** label count after the decision is **one plus the least dimension of an affine flat meeting every box**. Equivalently, pick one $`t_s\in C_s`$ per source to minimize the ordinary matrix rank of rows $`(1,t_s)`$.

**Proof.** Assign to each label a vector of prices $`u_l`$, one per possible later question. T339 gives a necessary and sufficient condition, $`\sum_l W_{sl}u_l\in C_s`$ for every source. A deterministic tag selects an actual point from the list. A randomized tag selects a point of its convex hull, of affine dimension at most list size minus one. Conversely choose one point from each intersection of the minimizing flat with a box. A finite set in a $`k`$-flat fits into a $`k`$-simplex in that flat. For example use affine coordinates and take $`x_i\ge -M,\ \sum_i x_i\le kM`$ for sufficiently large $`M`$, with one point when $`k=0`$. Use barycentric coordinates as the label probabilities. The same channel works before anyone selects the fact. ∎

For one fact the deterministic count is the largest number of pairwise disjoint acceptable intervals. Greedily take the least finite right endpoint and remove all intervals containing it. The intervals that supplied endpoints are disjoint. If only right-unbounded intervals remain, one sufficiently large point hits all of them. In contrast randomized labels need at most two.

## T341 · The whole gap occurs with a single practical purpose

Prescribe any finite matrix of **positive** numbers $`t_{sf}`$ for $`n`$ paid sources and $`m`$ questions. Use independent fair signs $`U,S_1,\ldots,S_n`$. An agent can buy $`U`$ together with one $`S_s`$ at common price $`K`$, or buy nothing. The same plan fails with probability

```math
 p=\tfrac12+bU+d\sum_{s=1}^n S_s .
```

Take $`0<b<1/2`$, $`0<K<b^2/2`$ and $`d>0`$ so small that $`b+nd<1/2`$ and $`\sum_s d/t_{sf}<1`$ for every fact. Realize binary facts $`Z_f=\pm1`$ with conditional means $`\sum_s (d/t_{sf}) S_s`$. They and failure may be sampled independently given all the signs. Check for a fresh uniform unit fee. Upon purchase the judge sees only the purchased signs and the fee before acting.

Each purchase earns $`P=(b^2+d^2)/2-K`$ optimally. Its association with each fact is positive. For fact $`f`$, the ordinary cutoff is $`1/2+bU+dS_s`$ and the expected fact is $`(d/t_{sf}) S_s`$. Tilting at price $`t`$ gives near $`t_{sf}`$

```math
 B_{sf}(t)=b^2/2-K+\tfrac12 d^2(1-t/t_{sf})^2 .
```

There is no clipping locally, and the unique local minimum is the unique global minimum by convexity. Hence $`H_f=b^2/2-K>0`$ and every paid box is exactly the prescribed point. The blank adds no restriction. Take $`n`$ distinct points on a positive line for an arbitrarily large deterministic requirement and just one random bit. Or take $`m+1`$ affinely independent points, e.g. the all-ones vector and its unit coordinate increments, to force $`m+1`$ labels even with randomization. This is a cardinality result. The gain margin $`d^2/2`$ can shrink as the example grows.

**If the label is drawn too early.** Suppose the service chooses its source before the draw but is told the label before acting. For each fact replace $`B_{sf}(\sum_l W_{sl}u_{lf})`$ by $`\sum_l W_{sl}B_{sf}(u_{lf})`$ in the dual. Conditional on the label the agent can optimize separately. The same separation proof works, with unused or uninformative coordinates dropped for attainment. In the displayed family every term with positive probability must attain its individual minimum. A shared label now requires identical point vectors. All distinct purchases must be named. For **any single fact** under this timing a successful stochastic scheme could just choose for each source a supported label with payoff at most $`H_f`$, giving a deterministic scheme of no greater size.

**If the label is very noisy.** After the act, an independent known flip with probability $`q<1/2`$ preserves the one-bit threshold. Invert the binary channel on the two prices. The required maximum absolute price grows by at most $`1/(1-2q)`$, so the T339 squared-gain certificate retains at least a factor $`(1-2q)^2`$. This distinction between onset and size is real. For a hidden mixture making $`A`$ alone independent of a binary fact, the observations after flipping are a mixture of an independent fair label with that same act (weight $`2q`$) and the unflipped experiment. Even disclosing which component occurred bounds the gain by $`1-2q`$. Similarly, occasionally releasing a full name at any positive independent rate preserves the onset while the gain can vanish with the rate. The count here says nothing by itself about a minimum entropy or expected bit budget.

**What the argument adds.** Convex-hull coding of a vector by a random vertex and the dimension bound are standard. Compare [Gandikota et al., Theorems 3 and 5 and §4](https://proceedings.mlr.press/v130/gandikota21a/gandikota21a.pdf). We can apply these tools because the adversarial earning threshold requires reproducing *some point in a whole box of supporting prices* for each source. The proof establishes necessity even for encoders designed without reference to prices. The example realizes arbitrary positive point data inside one paid checking problem. The label never has to predict the fact by itself.
