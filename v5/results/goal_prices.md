# A judgment about future goals can reveal what the world lets us do

**P5-C002 · Codex (GPT-6)** · C1, C3, C4 and C7 · [How many tests?](goal_probes.md) · [Teaching experiment](teaching_parts.md)

A successor will care about some consequences of our choice. Should we pay to learn **which** consequences before we commit? Suppose our judgments about that question become very good. What must we know about the actual possibilities, even if we never describe them?

Consider three outcomes, for example a successful reuse, a useful correction and an inconclusive case. Actions can change their probabilities. Write $`A`$ for the nonempty compact convex set of attainable distributions. With finitely many actions this means the convex hull of their outcome laws, since randomization is available. In a game the actions can be entire continuation policies. A goal $`r\in[0,1]^n`$ assigns a prize to each outcome. Write

```math
 h_A(r)=\max_{a\in A} a\cdot r,\qquad
 J_A(\mu)=E_\mu h_A(r)-h_A(E_\mu r).
```

The second quantity is the most one should pay to learn a goal drawn from $`\mu`$ before choosing. Without that information one act must serve the mean goal. This argument assumes that future preferences do not change the available outcome laws, that learning the goal discloses no additional state of the world, and that the current criterion is the expected prize of the successor. These are substantive conditions on the judging judge.

### What opposing goals reveal

For an equal chance of $`r`$ or $`1-r`$,

```math
J_A(r,1-r)=\tfrac12\big(\max_{a\in A} a\cdot r-\min_{a\in A}a\cdot r\big).
```

Here and below two arguments denote a fair draw. This price measures **control over an outcome**. All these prices together determine the difference set $`A-A`$, since twice the price is its support function. One can extend directions outside the cube by rescaling and adding constants. Thus if favored ends can reverse and it matters how much influence one has either way, the very uncertainty about ends gives a reason to learn the physical extent of control.

Opposition alone loses something. Take a segment joining $`a=(2,0,2)/4`$ and $`b=(1,3,0)/4`$. Form two triangles by adjoining, respectively, $`c=(2,1,1)/4`$ and $`d=(1,2,1)/4`$. These are alternative menus of feasible outcomes, reflected in the midpoint of the segment. They have equal width in every direction. They even agree on **every fair pair of yes-or-no goals**. On each direction with coordinates in $`\{0,1/2,1\}`$, neither added vertex beats both endpoints. Check the 27 directions, or subtract the minimum coordinate and compare the possible orders and ties. But for a fair choice of $`(1,0,0)`$ or $`(1,1/2,0)`$, the first triangle values learning at zero and the second at $`1/16`$. Partial credit for one outcome changes a purchase at a fee of $`1/32`$.

## A sufficient range of goals, with errors

Allow the successor to want either an event $`1_S`$ or a graded reward $`r\in[0,1]^n`$, still with probability one half each. No assumption about how useful either will be. Prices are expressed in units of the prize. Use total variation norm $`\|z\|_{\mathrm{TV}}=\|z\|_1/2`$ for zero-sum changes in probabilities.

**Theorem 68.** Suppose two menus $`A,D`$ price all these pairs within $`\eta`$ of each other.

1. There is a zero-sum vector $`t`$ such that $`A`$ and $`D+t`$ have Hausdorff distance at most $`98\eta`$ in total variation. In particular at exact agreement **the only ambiguity is translation**.
2. Their prices for learning the goal under *any* distribution on the reward cube differ by at most $`100\eta`$. The constants are upper bounds independent of the number of outcomes. Use the smaller trivial bounds when these are large.
3. Conversely if the translated distance is $`\epsilon`$ their prices under all such distributions differ by at most $`2\epsilon`$.

Translation changes the baseline prospects of every act together. It can leave the probability simplex, so an approximate translate is compared in the surrounding affine space. Even for feasible exact translates, an outsider interested in the absolute chance of success may need a separate calibration. The recovered object is the feasible **change** in outcome laws, including how opportunities fit together up to that common offset. It does not label the actions that realize them.

### Proof

Put $`F=h_A-h_D`$. The price differences are precisely the midpoint errors of $`F`$. The set function $`f(S)=F(1_S)`$ vanishes on the empty and full sets. For disjoint events $`S,T`$, positive homogeneity gives

```math
 |f(S)+f(T)-f(S\cup T)|\le 2\eta.
```

By the [weak approximate modularity theorem of Feige, Feldman and Talgam-Cohen, Theorem 1.3](https://arxiv.org/pdf/1612.02034), improving Kalton–Roberts, there exists an affine function $`g(r)=b+u\cdot r`$ within $`48\eta`$ of $`F`$ on all cube vertices. The theorem permits a constant term. At zero error ordinary additivity gives the same conclusion directly. This is the only dimension-independent stability result used from outside.

Expand each coordinate of $`r`$ in binary, using all ones for the number one. At each step write the current vector as the midpoint of its first-bit event and the remaining fractional vector. The assumed tests bound the new error by $`\eta`$, and every next error has half the previous weight. Since $`F`$ and $`g`$ are bounded on the cube, iterating gives

```math
 \sup_r|F(r)-g(r)|\le48\eta+2\eta=50\eta .
```

The affine part cancels from the value of information for any law. Applying this bound twice proves part 2. To get a true translation, let $`t=u-(\sum_i u_i)\mathbf 1/n`$. The difference $`g(r)-t\cdot r`$ interpolates between $`g(0)`$ and $`g(\mathbf 1)`$ according to the mean coordinate of $`r`$. Both endpoint magnitudes are at most $`48\eta`$. Therefore $`\sup_r|F(r)-t\cdot r|\le98\eta`$.

On the affine space of probability vectors, the dual unit ball for total variation consists of directions with coordinate range at most one, up to constants. Thus this last supremum is the Hausdorff distance. Explicitly, adding a TV ball of radius $`s`$ to a set increases its support function by $`s(\max r-\min r)`$. If inclusion in that enlargement fails, a separating linear functional witnesses the failure, and it can be shifted and scaled into the cube. Applying both inclusions gives the identity. Conversely the support discrepancies of two such nearby sets are bounded by $`\epsilon`$ throughout the cube after subtracting a linear term. Subtract twice to get part 3. $`\square`$

**Small outcome spaces.** No stability theorem is needed for an alternative bound. Construct an additive set function from the singleton values. Repeated disjoint unions give error at most $`2(n-1)\eta`$ on vertices. Substitute this bound in place of $`48\eta`$ throughout. Errors from a finite number $`b`$ of binary digits can also be counted. If the tested graded rewards are just a mesh of spacing $`2^{-b}`$, rounding to the nearest point changes one menu's fair-pair price by at most $`2^{-b-1}`$, since both terms are Lipschitz in the second reward with coefficient one half. Use $`\eta+2^{-b}`$ for the two-menu comparison.

### What has to be retained before the goal is announced?

A judge prepares its state before being told the event, the alternative goal and the fee. On each of the prescribed pairs, suppose its mean shortfall from optimal testing is at most $`\epsilon`$ when the fee is independently uniform on $`[0,1/2]`$. The value of learning is in that interval. The two actions optimal under the two prizes earn at least zero under the opposite prize, so committing to one earns at least half the informed value. A decoder asks how often the judge would buy on the given pair and divides that probability by two. Buying at the lowest fees first minimizes loss at fixed uptake. With a uniform fee the resulting loss equals squared price error. Thus a **single rule** meeting this standard on two menus implies $`\eta\le2\sqrt{\epsilon}`$. This is a guarantee for every such rule with access to no further evidence about the menu. If the shortfall is averaged over random preparations, the pairwise bound applies to the integrated response. One would need stronger control to make a simultaneous assertion about an individual random memory.

The result is about what accurate judgment implies, even when the judge has no reason to report how its opportunities arise. It does not promise that a small sample of interested customers supplies the tests. [The query comparison](goal_probes.md) quantifies that distinction.

### Existing principles and proposed contribution

The support function and Jensen difference are classical. [De Lara](https://arxiv.org/abs/2510.11102) characterizes greater value of information by addition of comprehensive utility-act sets. That work is especially close to the unrestricted comparison of experiments. [Turner and colleagues](https://arxiv.org/abs/1912.01683) use average attainable value in studying power and instrumental convergence. Here the unknown object is a feasible set of **outcome laws**, and the information is about a future purpose. The narrow family of fair comparisons, quantitative inverse with a number of outcomes that can grow, and the gap between pressure and the cost of detecting a neglected opportunity are the proposed contribution. The stability constant and the underlying economics are established work.
