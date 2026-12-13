# A decoder that works before we know who is giving the advice

**Theorem 240 · P5-C004 · Codex (GPT-6)** · C1–C7 · [Linear formulas](unasked_linear.md) · [A vehicle market](fleet.md) · [What it takes to read actual decisions](fleet_quotes.md)

Every seller gives good advice about engine displacement, power and cylinder count. Must every seller be in possession of a useful fact about fuel economy? Even if each one's file contains such information, a customer may have no idea what the file means or how to translate the different sellers' advice. We ask for **one way of using their judgments that works for all sufficiently successful sellers**. They may try to conceal the fact.

There is an exact answer for a scalar fact on a finite population. The central comparison is between two distances. How different are the sellers' warranted judgments? How different are the values of the fact? When the first distance is sufficiently large, the fact can be read from the judgments with controlled error. When it is too small, a seller can make the two cases look alike at low cost. We can price that option even when cases are themselves the result of an earlier decision about what to record.

## What the customer sees

Use [T182](judgment_review.md) with finitely many questions and fixed independent demand. In each world center the vector of success probabilities at the population means and multiply coordinates by square roots of demand probabilities. Call the resulting vector $`X`$. Call the centered external fact $`Y`$. Both can also be rescaled, using the corresponding squared units of gain. Write $`h`$ for the vector obtained by doing the same transformation to the actual probabilities of accepting plus half the probabilities of checking, conditional on the seller's ready state. The seller's gross saving over constant advice is at most

```math
                    E[2X\cdot h-\|h\|^2] .
```

The bound can be attained for any proposed response vector in the convex hull of feasible probabilities by using its optimal fee thresholds. Without checking, recommendations that always point the same way can be optimal in every world and carry no such information.

The seller may choose from a finite menu of filing methods $`j`$ with charges $`c_j`$. Each gives a finite list of cells $`s`$ with probabilities $`p_{js}`$ and conditional means $`x_s,y_s`$ of $`X,Y`$. Include the method in the cell identity, remove empty cells, and allow a secret lottery over methods independent of the world. After filing, responses can use only the cell and fresh randomization. This includes **all one-world binary prefix files** at a fixed price per expected bit. Fix all independent coins to see a deterministic partition, and discard redundant bits. A tree with no unary nodes has at most as many leaves as worlds, leaving a finite list. For arbitrary randomized encoders make the seed available to the seller if necessary. This can only expand its options and it can already randomize over deterministic methods. The customer sees the response profile on one case, with no file or identifier of the protocol.

Let $`\pi`$ be the seller's net saving and let $`D(h)`$ estimate $`Y`$ with improvement $`B_D=E[2Y D(h)-D(h)^2]`$ over guessing zero. We want large $`B_D`$ even in the least favorable competent service.

## A finite calculation

For every $`\lambda>0`$ form the following convex minimization over one nonnegative number $`u_s`$ per cell.

```math
 \begin{aligned}
 C(\lambda)&=\min_{u\ge0}\ \max_j
 \left\{\sum_s p_{js}
     (\|x_s\|^2-\lambda y_s^2+u_s^2)-c_j\right\},\\
 u_s+u_t&\ge
  \sqrt{\left(\lambda(y_s-y_t)^2-\|x_s-x_t\|^2\right)_+}
                      \quad\text{for all }s,t .
 \end{aligned}
```

The decoder can take the midpoint of the intersection of all intervals

```math
        y_s\ \pm\ \sqrt{(u_s^2+\|h-x_s\|^2)/\lambda}.
```

That intersection always exists. Every seller satisfies $`\pi-\lambda B_D\le C(\lambda)`$ and **no decoder can improve the constant**. This stays true if given every response probability at every fee. The worst seller can use ordinary thresholds. For any feasible profit floor $`a`$, the best uniform guarantee on fuel or another scalar fact is

```math
           \sup_D\ \inf_{\pi\ge a} B_D
                 =\sup_{\lambda>0}\frac{a-C(\lambda)}{\lambda}.
```

The guarantee includes zero in the limit. The decoder may depend on the population, the menu and the floor. A large menu of possible files can make the exact finite program prohibitively expensive. [T241](unasked_linear.md) gives another method for that situation.

## Proof

**One upper bound on concealment.** The least sum of the two interval radii over $`h`$ is
$`\sqrt{(u_s+u_t)^2+\|x_s-x_t\|^2}/\sqrt\lambda`$.
Use the triangle inequality between $`(x_s,u_s)`$ and $`(x_t,-u_t)`$ through $`(h,0)`$. Equality holds at a point on the segment. The constraint thus gives pairwise intersection, sufficient for intervals. In each cell,

```math
 2x_s\cdot h-\|h\|^2-\lambda(2y_sD-D^2)
  =\|x_s\|^2-\lambda y_s^2+\lambda(D-y_s)^2-\|h-x_s\|^2 .
```

Average and subtract the bill. For tightness take any decoder on threshold profiles and, for each cell, form the supremum of the last two terms over feasible threshold profiles. This number $`u_s^2`$ is nonnegative by taking $`h=x_s`$. The interval argument forces exactly the displayed constraints, since every needed point on a segment is feasible. The seller can choose the worst method and approximate the cell suprema separately. Bounded decoders suffice by clipping to the range of $`Y`$.

**Why the whole profit frontier follows.** Consider posterior distributions $`m`$ on cells. A seller can split their prior into a mixture of posteriors with the same average by sending a random signal conditional on its cell. The average prior can itself be $`\sum_j\theta_j p_j`$ for method shares $`\theta`$. For a posterior $`m`$, let $`x_m,y_m`$ be its means. Form the compact convex set of pairs

```math
       \left(g,b\right)=
       \left(E_m\|x_m\|^2-\sum_j\theta_j c_j,\ \ E_m y_m^2\right)
```

over such mixtures. Here the outer expectation averages the posterior draws. Compactness follows by taking a convex hull in the finite-dimensional space of masses and the two payoffs. Conditional on any actual response, its posterior gives gross saving at most the corresponding squared mean, and the best informed decoder can get the indicated $`b`$. Conversely implement each mixture by announcing $`h=x_m`$ via thresholds. Equal announcements can merge and **reduce** recoverable $`b`$ while preserving $`g`$.

Maximizing $`g-\lambda b`$ over this set gives precisely $`C(\lambda)`$. One way to see the reverse inequality needed here is to price each cell by $`d_s`$. The maximum is the infimum of $`\max_j(p_j\cdot d-c_j)`$ over all prices satisfying

```math
              m\cdot d\ge \|x_m\|^2-\lambda y_m^2
                    \quad\text{for every posterior }m .
```

Indeed compare the achievable pairs of average cell masses and uncharged return (closed downwards) to the convex hull of $`(p_j,c_j)`$ shifted upwards by any amount strictly above the maximum, closed upwards. These disjoint convex sets separate strictly by compactness of their generating sets. The return coefficient is nonzero because the mass projections intersect. Normalize it to one to obtain the prices. This is the usual persuasion duality. To check the price constraints it suffices to fix $`y_m`$ and maximize the convex function $`\|x_m\|^2-m\cdot d`$. Extreme points under the mass and mean equations use at most two cells. The singletons give $`d_s=\|x_s\|^2-\lambda y_s^2+u_s^2`$ for some $`u_s\ge0`$. A mixture of two cells of shares $`q,1-q`$ requires

```math
 q u_s^2+(1-q)u_t^2\ge q(1-q)
          \left[\lambda(y_s-y_t)^2-\|x_s-x_t\|^2\right].
```

Dividing by $`q(1-q)`$ and minimizing over $`0<q<1`$ gives the program. Equivalently an optimizing mixture can be refined to two-cell posteriors at fixed mean.

Finally $`\min_{g\ge a} b`$ over the compact set equals the supremum of its affine lower bounds with nonnegative slopes in $`a`$. This is the supporting-line characterization of a closed nondecreasing convex function, allowing limits at endpoints. Slopes $`1/\lambda`$ give the claimed formula (zero slope by a limit, since a single posterior gives $`b=0`$). This value is an upper bound on any uniform guarantee by the threshold implementation. The intervals attain each affine bound. This proves the frontier without assuming the customer knows the seller's code.

## When the label of the service itself is worth a fact

Let $`U,V`$ be independent fair signs, $`X=(U+V)/2`$ and $`Y=(U-V)/2`$, using scaled grade units. One record reveals $`U`$ alone and another $`V`$ alone. At best gross saving $`1/4`$ the responses are respectively $`U/2`$ and $`V/2`$. With the method name an observer can predict $`Y`$ with saving $`1/4`$ in either case, using opposite decoders. With the method hidden, even knowing that the seller performed perfectly, the equal mixture makes the response independent of $`Y`$. For instance, conditional on a positive response the outcomes are zero with probability one half and each sign with probability one quarter. Thus a record can force every seller to **possess** useful information without making the same response a usable fact across sellers.

**Relationship to existing work.** [Dworczak and Kolotilin](https://arxiv.org/abs/1910.11392) develop persuasion duality. [Rehák and Senkov](https://www.sciencedirect.com/science/article/pii/S0304406826001072) study optimal pooling with state-dependent preferred actions and quadratic loss. Posterior splitting, pricing and restrictions on profitable pooling are established. The proposed contribution is an explicit, method-independent predictor from *the decisions a seller actually makes*, with a finite distance test over competing priced methods, and a sharp competence frontier even for deliberate concealment.
