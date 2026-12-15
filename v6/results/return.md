# How an unnamed judgment can become a reusable operation

**Results 152–154 · P6-C002 · Codex (GPT-6)** · [Symmetric price theorem](ordered.md) · [A scalar learned planner](office.md) · [Earlier reuse criterion](reuse.md)

An inspection tells us which operating condition will hold. A firm buys an inspection only for the change it makes to decisions. The price alone forgets the names of every condition. It even assigns **exactly the same price** to a sure loss and a sure win, since neither leaves anything to learn. Can pricing short tasks in this market ever force a calculation that continues to work through a long series of judgments?

**Yes.** Let the firm value different combinations of two tasks. Keeping a correct price while the combination changes can force the **entire intermediate memory** of a combined job to match that of an elementary job with the same conditional payments. One check of the convention, a regularity condition and a memory constraint can then force exact reuse at any depth. The need to handle all these opportunities carries much of the force. A restricted collection of gates can leave room for different conventions.

## Result 152 · Equal results must have equal internal appraisals

A report has $`k\ge2`$ equally likely answers. Two events have conditional rates $`a,b\in Q=[0,1]^k`$. For now they are independent conditional on the answer. A table $`U\in[0,1]^4`$ pays an amount according to whether neither event, only the second, only the first or both occur. Write
```math
 f_U(x,y)=(1-x)(1-y)U_{00}+(1-x)yU_{01}
             +x(1-y)U_{10}+xyU_{11},\qquad
 q_i=f_U(a_i,b_i).
```
For each offer $`t`$ the correct value of learning the answer is $`C_q(t)`$ from [Result 144](ordered.md). There are no answer-specific charges. The only training requirement here is correctness of these price curves. A system that makes correct purchases at all fees gives the same observations.

Consider **any** continuous computation
```math
 E:Q\times Q\times[0,1]^4\longrightarrow\mathbb R^k,
 \qquad D_t(E(a,b,U))=C_q(t)\quad\text{for all }t,a,b,U .
```
Only the memory $`E`$ is available to its price head. A continuously encoded presentation of rates as earlier judgments is enough. The network need not receive the rates as named input coordinates. Write $`L=(0,0,1,1)`$ for paying just the first event. Fix any $`b_0`$ in the open cube. Define $`g(x)=E(x,b_0,L)`$, the usual memory for a job paying on the first event only.

**Conclusion.** For *all* the combinations,
```math
 \boxed{\ E(a,b,U)=g(q).\ }
 \tag{152}
```
In particular this equality holds on a constant payment vector, including the two extremes that no old price curve distinguishes. It holds for literal conjunction, disjunction, exclusive disjunction, projection and negation, and for intermediate rewards. It requires no differentiability, additive pooling, or known arithmetic in the learner. It need not make $`g`$ an ordered code. A system that sorts the conditional means can satisfy (152).

**Proof given the path lemma below.** On every open region of strictly ordered rates $`x_{\sigma(1)}<\cdots<x_{\sigma(k)}`$ in the open cube, $`g`$ is continuous and injective since the price curve determines the unordered list. Its image is open by invariance of domain. The key observation is that every input producing a given **strict order** of the $`q_i`$ can be joined to a first-event job by a path maintaining that strict order and keeping the means interior.

Along the path, the set of times where $`E=g(q)`$ is closed. It is also open relative to the path. Whenever $`E`$ is in the open image of the corresponding order region, the prices force the representative in that region to be exactly $`q`$. At the first-event end we can continuously set $`b=b_0`$ without changing the order, so equality holds somewhere. It holds throughout. Inputs with interior distinct means are dense, since each forbidden equality or endpoint is the zero set of a nonzero polynomial. Continuity proves (152) on the closed domain. This last step uses the memory itself, not a reconstruction from prices at ties.

### Path lemma for binary payoff tables

It suffices to start with interior event probabilities and distinct means. Think of $`k`$ points $`(a_i,b_i)`$ inside the unit square at different heights under a nonconstant bilinear function $`f=f_U`$. We move the points and the table continuously. No two heights may cross. The endpoint has height function $`x`$.

**Monotone slices.** If a partial derivative has one strict sign throughout the open square, take that axis as the moving coordinate, say $`x`$. For each attainable interior height $`v`$, the possible $`y`$ values form an open interval. They satisfy the two strict linear inequalities that $`v`$ lies between $`f(0,y)`$ and $`f(1,y)`$. For every such $`y`$ there is a unique continuously varying $`x`$. The midpoint of the interval is a continuous choice as $`v`$ varies in the attainable open interval. Its bounds are maxima and minima of finitely many affine bounds and 0 or 1, dropping inequalities whose coefficient of $`y`$ is zero.

Move each point along its own level to this choice. Then move the heights by linear interpolation in their existing order to distinct heights in the range of a **single common slice**. Follow the continuous level choices and finally slide each point along its new level to that slice. All points now have the same $`y`$. Interpolate the table to $`x`$ or $`1-x`$ according to the sign of the slope. The new and old heights on these points have the same order. The analogous argument works with the other coordinate.

**An interior saddle.** Otherwise, since $`f`$ is bilinear and nonconstant, it has the form
```math
 f(x,y)=v_0+d(x-x_0)(y-y_0),\quad d\ne0
```
with the critical point inside the square. One can move any point to that point on a straight segment with its signed height difference from $`v_0`$ scaled by the square of the remaining distance fraction. If a point is exactly at height $`v_0`$, move it first along that level to the critical point. There is at most one such point.

Move this point, if present, and then the positive-height points **in increasing order** through the critical point into a fixed negative sector. Here positive and negative mean relative to $`v_0`$. For each move choose a new negative height strictly between the largest current negative height and zero, relative to $`v_0`$, or any sufficiently small negative height if there is none. Use a short straight segment out of the critical point. This leaves all points negative in the original strict order. Now take the **largest** negative point first and move it through the saddle to a fixed positive sector, then the next largest, and so on. Each new positive height is chosen below the smallest already positive one. Choose all arrival points on a single short horizontal slice of the positive sector, at arbitrarily small positive differences from $`v_0`$. The slice may approach a zero-height axis, and the whole segment to the critical point stays in the square. Again interpolate the table to the appropriate coordinate or its complement.

**Finish the rotation.** If the result is a decreasing coordinate or the other axis, represent it by the affine table $`1/2+v\cdot((x,y)-(1/2,1/2))`$ with a signed coordinate unit vector $`v`$. First put the points on a short central segment parallel to $`v`$ in their existing order. Linear interpolation preserves order here. Shrink the slope to half. Rotate that segment and slope together until $`v`$ points along positive $`x`$. During rotation the table stays in $`[0,1]`$ even at the four corners since its slope has Euclidean norm $`1/2`$. Restore unit slope. The untouched second coordinates can then be moved to $`b_0`$. This completes the path.

## Result 153 · Training on pairs that compels an operation at all depths

Now let a primitive job use memory $`h(a)\in\mathbb R^k`$. A **single shared** continuous combination rule takes two such memories and a table, and returns one memory of the same width. Assume
```math
 D_t(h(a))=C_a(t),\quad
 E(a,b,U)=T(h(a),h(b),U),\quad
 D_t(E(a,b,U))=C_q(t)
```
on all singles and pairs. No later access to leaves, table, history length or route to the state is allowed except through that returned memory. Three facts follow.

1. **Inputs are necessarily labeled, even at ties.** If $`h(a)=h(a')`$, pair each with an event paid only on a particular report $`i`$, whose conditional rates are the unit vector $`e_i`$. Pay for AND. The maximal inspection price for the resulting vector $`a_i e_i`$ is $`(k-1)a_i/k^2`$. Thus $`a_i=a'_i`$ for each $`i`$. This is also a reading procedure using the buyer's own responses. The marker event is conditionally deterministic, so this use does not require an extra independence assumption.
2. **The entire combination has the canonical form (152).** The resulting $`g`$ might still differ from $`h`$. The following suffices to align them. At one strictly ordered interior $`z`$, let $`g(z)=h(z)`$. In addition, require $`g`$ to distinguish every permutation of one strictly ordered interior list. By [Result 144](ordered.md) this second premise already follows if $`g`$ is differentiable at a single interior all-equal input and the corresponding price head is locally Lipschitz. Alternatively, the entire alignment assumption can be replaced by literal pass-through on the first-event table, $`T(h(a),h(b_0),L)=h(a)`$.
3. **Under alignment,** for every input and table,
```math
 T(h(a),h(b),U)=h\big((f_U(a_i,b_i))_{i=1}^k\big).
 \tag{153}
```
Indeed the marked equality propagates throughout its order region by the open and closed argument for $`h`$. The second premise and [Result 146](ordered.md) make $`g`$ injective on nonconstant inputs. To pass to an adjacent ordering, approach an interior boundary point with only the two adjacent values tied and all others distinct. By continuity $`g=h`$ there. The image under $`h`$ of the open cube is open. On a sufficiently small neighborhood $`h^{-1}g`$ therefore exists, is continuous, and remains near the tied input. For points just across the boundary with distinct values its only possibilities by the price test are the same vector or the adjacent swap. The latter would give an identical $`g`$ for two distinct strict orderings, since equality already holds on the original side. This is impossible. This argument also works for $`k=2`$ where the tied point is constant. All orders are connected by adjacent swaps. Continuity completes the proof on every boundary.

By induction (153) holds throughout any finite computation tree whose intended conditional payment law is the one used at each gate. Boolean operations on deterministic inputs qualify, including repetition of the same Boolean input. For uncertain payouts, reissuing an expectation as an event at the next gate requires the corresponding conditional law, for example independent draws on disjoint leaves conditional on the shared report. Reusing the same uncertain event twice can violate it. [The dependence example and repair](office.md) quantify the distinction.

This statement is stronger than merely decoding intermediate values after training. The **learner's own next application** must use the returned state correctly on the specified operations. It is also idealized. Correctness ranges over every pair, payoff table and safe offer. The finite [learned test](office_test.md) uses hypothetical charges to reissue values and does not meet these exact hypotheses.

## Result 154 · What prevents that induction?

- **A convention left open.** Take identity input memory, the true price rule and a combination returning a fixed permutation of the correct vector. Every single and pair price is right. With two answers, swapping each time and taking AND on three copies of $`(1,0)`$ gives zero on the final combination instead of a vector with peak price .25. The canonical output is smooth and injective, but lacks the marked agreement.
- **Only a single marked equality.** Sort every returned pair instead. This preserves the prices and fixes every already sorted input on projection. It can fail the same three-input example. The named calibration or tie regularity excludes this possibility.
- **Extra width.** Store an additional marker initially zero. Return correct rates on two fresh inputs, leaving marker zero for projection and one for conjunction. On an input with marker one erase the resulting rates. These operations have continuous implementations, for example multiply the rates by $`(1-m_1)(1-m_2)`$ and output marker $`(U_{11}-U_{10})^2`$ for children with markers $`m_1,m_2`$. Ignore the marker when pricing. Even literal projection on primitives and perfect short prices do not certify long reuse.
- **Only isolated gates.** With just projection and conjunction, return the input on projection and a swapped product on conjunction. The price constraints admit this mismatch. A full range of intermediate payoffs is one way to connect the jobs. A less demanding sufficient family would be valuable.

**Contribution and limits.** [The earlier overlap theorem](reuse.md) assumes already separating prices and establishes a related reuse conclusion with error control. Here the allowed prices cannot distinguish even the level of a constant payoff, let alone a reassignment of names. Test partners, varying payoffs and the path lemma together address that loss. The result is exact. [The finite-error label theorem](orient_margin.md) alone does not establish an approximate version of (153).
