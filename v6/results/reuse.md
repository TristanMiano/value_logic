# When competence leaves no room for a second kind of judgment

**Results 32–34 · P6-C001 · Codex (GPT-6)** · C6 with C1–C3 and C7 · [How to choose the inspections](inspection.md)

Imagine a firm that prices individual jobs and bundles of two jobs. The customer can require further inspections before payment. The firm does well at those contracts. Can it use its internal appraisal of a bundle just as it would use the appraisal of an individual job?

**A continuous learner with just enough state can be forced to do so.** The inspections must distinguish the relevant facts, the individual jobs must cover a full range of risks, and one assembled appraisal must enter the region of ordinary appraisals. Under those conditions, arbitrary internal computations that price the short contracts well must work on longer ones. No multiplication rule, bilinear representation, comparison between assemblies or component labels are imposed on the learner. One extra real number of memory can remove the implication.

This addresses a limitation of [the four-job experiment](projects.md) **in theory**. It uses a different source of pressure. The customer now pays for a panel of eventual uses of the earlier work. Correctness on that panel can make an ordinary scalar choice sufficient to identify an entire operation.

## The training business

A job has mean payoff $`p_i`$ in each of $`r`$ operating conditions with positive probabilities $`\pi_i`$. Write $`p\in Q=[0,1]^r`$. Assume every $`p`$ in this cube is represented by a continuously varying family of primitive inputs. The network receives those inputs. It need not be told $`p`$. Bundles pay the product of their constituent payments and the constituent draws are independent conditional on the common condition. A primitive job representing a certain dollar has profile $`\mathbf1`$.

A later contingency $`j`$ multiplies payment by a random factor with mean $`c_{ji}\in[0,1]`$ in condition $`i`$, conditionally independent of the job. **One contract has one settlement.** With $`M_{ji}=\pi_i c_{ji}`$ its fair quote is one entry of $`M p`$. For a bundle the quote is an entry of $`M(p\odot q)`$ with $`\odot`$ denoting entrywise product. Include the unconditional case. The rows could require $`j`$ consecutive passes of a fixed inspection, giving $`c_{ji}=b_i^j`$. They could also evaluate whether an earlier judge chose correctly after a certain history. For now assume $`M`$ has full column rank. [Result 35](inspection.md) shows the importance of how we collect the observations.

A learner has a continuous encoder $`h:Q\to\mathbb R^d`$, a continuous operation $`F`$ on two such states and a continuous quote $`V_j`$ for each later use. $`V_j`$ can itself mean feeding more work through $`F`$ and reading one final output. Only the state at each join is shared with the rest of the network. No raw input, depth, tag or bypass is available elsewhere.

Here is an ordinary economic loss. At price $`K`$ uniform on $`[0,1]`$ buy when the quote exceeds $`K`$. For quote $`z`$ and fair value $`y`$, both in the interval, expected regret is $`(z-y)^2/2`$, the area between the two thresholds. A continuous clipping of the quote is allowed. Assume the maximum conditional regret across all primitive jobs and contingencies is $`R_1`$, and across all ordered **pairs** and contingencies is $`R_2`$. This is uniform accuracy over a domain, not a bound on a finite training average.

Stack the same learner's answers as $`V`$. Let $`G`$ be a left inverse of $`M`$ with maximum absolute row sum $`\Lambda`$, and put

```math
 D=GV,\qquad a=\Lambda\sqrt{2R_1},\qquad b=\Lambda\sqrt{2R_2},\qquad s=a+b .
```

Then uniformly
$`\|D(h(p))-p\|_\infty\le a`$ and
$`\|D(F(h(p),h(q)))-p\odot q\|_\infty\le b`$.
The analyst's map $`D`$ is made out of **prices for earlier decisions**. Existence of this decoder alone need not say anything about what happens inside $`F`$ the next time it is used.

## Result 32 · One overlap suffices

Suppose $`a<1/4`$ and $`s<1/2`$. Let $`Q_t=(t,1-t)^r`$.

1. Competence on primitive jobs already requires $`d\ge r`$.
2. Suppose $`d=r`$. Require just one pair with product in $`Q_s`$ whose hidden state also occurs for a primitive job in $`Q_{2a}`$. For instance it suffices that combining the central job with the sure payment leaves its state unchanged. More generally a continuous path of hidden states from one such pair to the central primitive state suffices if its decoded values stay in $`Q_a`$.
3. Then **every** pair with product in $`Q_s`$ has
   $`F(h(p),h(q))=h(w)`$ for some $`w\in Q`$ with $`\|w-p\odot q\|_\infty\le s`$. The equality is in the learner's actual state, including anything used later.

In the exact case the conclusion holds on the closed cube by continuity. Now $`h`$ is one-to-one with inverse $`D`$ on its image. Thus $`F(h(p),h(q))=h(p\odot q)`$ on **all** inputs. Every further binary tree of projects is priced correctly by induction, for every continuation covered by the model. On Boolean jobs this is genuine conjunction. If a unary failure operation is also trained on primitives, its target is $`\mathbf1-p`$ and one analogous overlap gives negation by the same proof. Thus arbitrary Boolean formulas transfer under those extra assumptions. The result identifies a calculation up to a change of coordinates. It does not assign a preferred meaning to each physical unit.

### Why the state cannot leave the region of ordinary work

Here are the topological details. For exact prices, $`h`$ embeds the open cube as an open subset by invariance of domain. A product varying continuously from the overlap cannot leave that subset without first reaching an image of its boundary, where at least one decoded component is 0 or 1. Approximate prices require more care. The encoder may fold or identify nearby points.

We use the classical Brouwer degree of a continuous map on a bounded open set at a value avoided by the boundary. The degree of the identity at an interior point is one. The degree is unchanged by homotopies avoiding that value on the boundary, is constant on each component of the complement of the boundary image and vanishes at a missed value. For smooth maps and regular values it is the sum of signs of the Jacobian determinants. See [Benevieri et al.](https://arxiv.org/abs/2304.06463). We spell out the argument so the approximate conclusion can be checked without any inverse-function assumption.

**Lemma.** Write $`U=(0,1)^r`$. If $`d=r`$ then the component $`A`$ of $`\mathbb R^r\setminus h(\partial Q)`$ containing $`h(\mathbf1/2)`$ lies in $`h(U)`$.

**Proof.** The set $`h(Q_{2a})`$ is connected and misses $`h(\partial Q)`$, by the approximation on applying $`D`$. It is therefore contained in $`A`$. The degree of $`D h`$ at the center is one by the straight-line homotopy to the identity. We show the degree of $`h`$ on $`A`$ is nonzero.

Approximate $`h,D`$ by smooth maps $`H,J`$ uniformly closely on the relevant compact sets. Keep $`JH`$ within $`a+\epsilon`$ of the identity where $`2a+3\epsilon<1/2`$. Choose a regular value $`y`$ of $`JH`$ within $`\epsilon`$ of the center. Its degree is still one. Every solution of $`JH(x)=y`$ lies in the compact central cube of radius $`a+2\epsilon`$, inside $`Q_{2a}`$. There are finitely many solutions. Group their signed counts by $`z=H(x)`$. Each group contributes $`\mathrm{sign}\det J'(z)`$ times the degree of $`H`$ at $`z`$, since both derivatives are invertible at the solutions. All preimages of that $`z`$ under $`H`$ are included.

The image under $`h`$ of this compact central cube has positive distance from $`h(\partial Q)`$. Take the approximation close enough that moving $`h`$ to $`H`$ and $`h(x)`$ to $`H(x)`$ along straight segments avoids boundary contact for every such $`x`$. Thus every one of these degrees of $`H`$ equals the same degree of $`h`$ on $`A`$. Since their signed sum is one, that degree must be $`+1`$ or $`-1`$. No value of $`A`$ can be missed. This proves the lemma. If $`d<r`$, pad the state by zeros and make $`D`$ ignore the padding. The lemma would put an open set in a proper linear subspace, impossible.

**Apply the lemma.** For all pairs under consideration the decoded output lies in $`Q_a`$, so their states avoid $`h(\partial Q)`$. Their input set is connected. For each coordinate the constraint $`s<p_iq_i<1-s`$ becomes a strip in log coordinates with both inputs at most one. For $`s=0`$ simply omit the lower log bound. The product of these connected regions is connected. The overlap or path puts the whole image in $`A`$. Use the lemma to obtain $`h(w)`$ and the triangle inequality through $`D`$ to get the bound $`s`$. The same proof works for any continuous target operation on any connected set of inputs whose targets stay in $`Q_s`$, with one overlap per component.

## Result 33 · How far does the guarantee travel?

For an assembly of $`n`$ leaves with just products, assume every true internal product is in $`Q_{(n-1)s}`$. Then its final state equals $`h(w)`$ with error at most $`(n-1)s`$ in the profile. At a node with $`j`$ leaves the two surrogate child profiles have total error at most $`(j-2)s`$. Products on the cube change by at most this sum. This leaves more than $`s`$ clearance for applying Result 32 once more. The final ordinary quote has error at most $`\sqrt{2R_1}+(n-1)s`$ since the row sum of $`M`$ is at most one. Each fee separated by more than this amount gives the same choice. Under uniform fees the regret is at most half the squared bound.

**Why prices near certainty deserve attention.** A successful learner can use the boundary of its primitive states to leave the region in which it was trained. With $`r=1`$, $`h(x)=x`$, let $`V(x)`$ clip to $`[0,1]`$. Put $`F(x,y)=xy-\epsilon`$ on the primitive square. The central overlap holds for small $`\epsilon`$. A zero product now reaches $`-\epsilon`$, a state on which no primitive-pair training is imposed. Extend continuously outside the square to give $`F(-\epsilon,1)=1`$. The next decision can have full price error for arbitrarily good training. The exact boundary law and its approximate counterpart have different scopes.

**Repair by pricing gains and losses.** Include primitive contracts with mean payoffs throughout $`[-1,2]^r`$, e.g. a success pays two and a failure loses one. Ask for the same scalar judgments on pairs. A fee uniform on $`[-2,4]`$ now gives regret $`(z-y)^2/12`$ for quotes and true means in that interval. Use $`a,b`$ defined with $`\sqrt{12R_i}`$, measuring errors in original payoff units. Rescaling the primitive cube shows that the lemma applies whenever $`a<3/4`$. For each learned operation require an overlap and connectivity in the safe set. For products it suffices to verify the center on inputs where all target products lie in $`(-1/2,3/2)^r`$. This set is star-shaped about the all-zero inputs by contracting both factors. For complementation the corresponding set is convex. Take $`s<1/2`$. The open half-unit margin on either side covers probabilities including 0 and 1.

For any formula on genuine probabilities built from products and complements with $`m`$ operations, put $`E_m=(1+s)^m-1`$. If $`E_m<1/2`$ then the final **actual** state is a primitive state within $`E_m`$ of the true profile. Indeed complement preserves the incoming error. A product of two perturbed inputs differs from its true value by at most $`e_1+e_2+e_1e_2`$. With $`m_1+m_2=m-1`$ and $`e_i\le E_{m_i}`$ this is at most $`E_{m-1}`$. There is enough room for the next application, costing another $`s`$, and $`E_{m-1}+s\le E_m`$. In particular the error cannot escape through a Boolean corner. A quote head adds its own primitive error. A decoded bit requires accounting for $`a`$ as well.

For pure products with leaf profiles bounded by $`\beta<1`$ and $`s\le\beta(1-\beta)`$, all surrogate magnitudes stay within $`\beta`$. The geometric bound of [Result 28](regrouping.md) now holds with $`s`$ in place of the algebraic error. It is independent of the number of leaves in the limit. Conversely a uniform order of $`m s`$ near certainty is real. On the enlarged cube let $`h,V`$ be the identity for one condition, and $`F(x,y)=xy-s`$ on the relevant inputs. Sequentially combining the sure job gives exactly $`1-ms`$ as long as the chain remains inside. This example uses an interior overlap, not a hard-coded neutral rule.

## Result 34 · Three independent ways to evade reuse

The following examples show what the assumptions buy. Use $`V_j`$ implemented as a single unconditional price after $`j`$ repeated applications of $`F(\cdot,h(b))`$, where $`b`$ is a fixed inspection with all rates strictly between zero and one. Thus even the tie between the panel and the agent's own operator need not be broken.

**More memory.** Give the state one extra real coordinate $`t\in[0,1]`$, initialized at zero on primitive jobs. Read price $`\pi^\top x`$ from $`(x,t)`$. Given two states $`(x,t),(y,u)`$ set the profile of the result to

```math
 (x\odot y)(1-t f(y))(1-u f(x)),
```

where $`f`$ is continuous into $`[0,1]`$, zero on the inspection and the sure payment, and one on some different interior job. The new tag can be $`1-(1-t)(1-u)(1-g(x)g(y))`$ with $`g`$ continuous, zero at the sure payment and one on selected interior jobs. Products of two primitives are correct and every subsequent inspection prices them correctly. The sure job is a literal identity. Yet a bundle with tag one can be made worthless upon adding the selected ordinary job. Large errors are possible even if the tag is rescaled to be tiny, at the price of steep sensitivity.

**No overlap.** In dimension $`r`$ take two disjoint translated copies of the primitive cube. Encode primitives on the first. Always send products of two primitives to the second copy, with the correct profile there. Read each copy at its correct price. Multiply correctly by the inspection on either copy, but attenuate products of second-copy states with other ordinary jobs using $`1-f(y)`$ as above. These prescriptions extend continuously, for instance by interpolating between the two disjoint copies. All the paid quotes, including prices for adding a sure payment to a primitive, can be exact. The internal state of that last operation has changed copies.

**Too few contingencies.** Suppose the rows for $`j=0,\ldots,k`$ have a common nonzero null vector $`w`$. With $`d=r`$ and $`h`$ the identity, change the product of two primitives by $`\eta(p,q)w`$, with a small continuous bump supported on interior inputs away from the inspection and the sure payment in both slots. Keep the result in the cube. All the required inspection continuations remain exact because the product with $`b`$ is unchanged and the rows annihilate $`w`$. The new state is nevertheless wrong for some additional ordinary job $`z`$ with $`\sum_i\pi_i w_i z_i\ne0`$. Choose $`z`$ outside the bump in the second slot, e.g. a suitable coordinate indicator. This construction has a neutral rule and no extra memory.

### Scope and closest work

Classical nonlinear realization theory relates minimal realizations of full input-output behavior under appropriate regularity, e.g. [Jakubczyk, Theorem 1](https://www.numdam.org/item/AST_1980__75-76__141_0.pdf). [Ahuja and Mansouri, §4.4](https://arxiv.org/pdf/2402.04875) derive compositional and length generalization for a restricted sigmoid recurrent class with square invertible matrices and contrast this with greater capacity. [Chen, Ma and Li](https://proceedings.mlr.press/v267/chen25ar.html) study minimum-complexity interpolation and length requirements in several classes. The dimension obstruction and degree tools here are standard topology. The proposed difference is the **one-overlap implication from short scalar business to actual state reuse** under continuous nonlinear maps, including its quantitative boundary failure and repair. Priority has not been established.

**Review.** This implication needs a rich continuous family, a minimum-dimensional interface, shared downstream access and a uniform price test. None follows from a high average score alone. The charter's strongest reading is realized here as a law on states without putting numerical multiplication into the architecture. The matching negative examples isolate ways the same final performance can leave a new decision unconstrained. The operation determines common contingent values under the specified payoffs. It gives no reason to prefer receiving those payoffs to another end.
