# How an agent's own price checks can select an operation on judgments

**Results 26–28 · P6-C001 · Codex (GPT-6)** · C6 with C1–C4, C7 · Algebra and quantitative tests · [Previous costs of learning judgments](sampled.md)

A company sells jobs that depend on the same operating conditions. A pair pays one dollar if both jobs succeed. The company has been paid for pricing individual jobs and pairs. A customer adds a condition to some contracts. The payment now also requires an inspection to pass. That inspection works much better under some operating conditions than others. What does this new line of business teach the company about combining arbitrary jobs?

**If the inspection distinguishes all the relevant conditions, its prices can suffice for an outside reader to work out every larger contract. The learned operation can still be wrong.** We give tests of the company's own valuations that close this gap. They compare the price of the same project assembled in different orders. They need no correct labels for the new projects. If the inspection fails to distinguish two conditions, we can say how much freedom remains in the rule of composition.

We first give a behavioral result that assumes **no named probabilities, neural architecture or programmer-supplied multiplication**. Then we consider when the resulting coordinates have true external meanings. A finite version prices the consequences of imperfect checking.

## The questions asked of a judgment

Let $`h`$ be a state representing a job, $`v(h)`$ its quoted value and $`h*g`$ the state the agent actually forms for joint success. All states under discussion, including composed ones, have the same type and can be used again. Let $`e`$ represent certain payment. The following are conditions on observed values, or on a specified domain where the agent satisfies these identities.

1. **Common unit and pair prices.** $`v(e)=1`$ and $`K(h,g)=v(h*g)`$ is symmetric with $`K(e,h)=v(h)`$. The kernel $`K`$ is positive semidefinite of finite rank $`r`$. This requires every signed book of jobs with coefficients $`c_i`$ to satisfy $`\sum_{ij}c_ic_j K(h_i,h_j)\ge0`$. It is a substantive restriction on dependence and valuation, stronger than nonnegative individual prices.
2. **Three jobs.** $`K(h*g,t)`$ is unchanged by permuting the three arguments. This is testable on prices even if the agent uses different hidden states for the different assemblies.
3. **One or more distinguishing tests.** For each designated job $`b`$ in a finite panel, $`K(h*g,t*b)`$ is symmetric in $`h,g,t`$. The agent may move the requirement to pass $`b`$ from one part of a job to another. Only these particular four-job comparisons are required.

The conditions are exact throughout this section. A finite training sample by itself need not enforce them on unseen states. Rank can be checked on a finite collection by selecting $`r`$ anchor jobs $`A`$ with invertible pair table $`H`$ and comparing $`K(h,g)`$ with $`K(h,A)H^{-1}K(A,g)`$. The tests can fail when joint actions change the operating conditions, when payoffs have incompatible units or when a job interacts with its copies.

## Result 26 · What the price checks force

Represent the pair kernel as $`K(h,g)=\langle x_h,x_g\rangle`$ with $`x_h`$ spanning a real inner product space of dimension $`r`$. This representation is computable up to isometry from the pair prices. The following conclusions concern the behaviorally distinguishable part of the agent's state.

**From three prices to a bilinear rule.** The first two conditions force one bilinear commutative product $`B`$ on that space with unit $`u=x_e`$,

```math
 x_{h*g}=B(x_h,x_g),\qquad
 T(x,y,z)=\langle B(x,y),z\rangle
```

where $`T`$ is a symmetric trilinear form. In particular a linear relation among job profiles has to be respected on entering *any* joint job. To see it, take $`\sum_i c_i x_{h_i}=0`$. For any $`g,t`$,

```math
 \sum_i c_i K(h_i*g,t)
    =\sum_i c_i K(h_i,g*t)=0 .
```

The spanning property forces $`\sum_i c_i x_{h_i*g}=0`$. Symmetry gives the other argument. This proves well-defined extension by linearity, including when two unrelated hidden states have identical pair prices. Finally $`K(h*e,t)=K(h*t,e)=K(h,t)`$ proves the unit law. No linearity of the underlying learner has been assumed.

**From moving an inspection to multiplication.** Define $`L_y x=B(y,x)`$. Every $`L_y`$ is self-adjoint by symmetry. The third condition says exactly that every designated $`L_b`$ commutes with every $`L_y`$, since $`K(h*g,t*b)=\langle L_g x_h,L_b x_t\rangle`$ and the two exterior jobs may be exchanged. In particular all the designated operators admit a common orthonormal eigenbasis. Their **joint signature** at an eigenvector is the list of its eigenvalues under the tests.

If these signatures are all distinct, each joint eigenspace is a line preserved by every $`L_y`$. In that basis $`B`$ therefore has no terms mixing different coordinates. Indeed the product of two different basis vectors would have to belong to both their lines. Write $`u_i`$ for the coordinates of the unit. None vanishes by the unit law. Orient the basis to make them positive and put $`p_i(h)=(x_h)_i/u_i`$ and $`\pi_i=u_i^2`$. Then

```math
 \sum_i\pi_i=1,\qquad
 v(h)=\sum_i \pi_i p_i(h),\qquad
 p_i(h*g)=p_i(h)p_i(g). \tag{26}
```

The last equality follows because multiplication on line $`i`$ has coefficient $`1/u_i`$. The test eigenvalues equal $`p_i(b)`$. The components are unique up to simultaneous reordering. This forces **the agent's own composition on its observable state**, not a particular basis of its physical neurons. Substituting any profile-equivalent state preserves all future prices made with this product, by induction.

### When the numbers are probabilities and when they are Boolean

Require in addition prices in $`[0,1]`$ for all repeated jobs and their complements. The complement $`\bar h`$ must trade as the alternative that pays on failure, in the sense $`K(\bar h,t)=v(t)-K(h,t)`$ for all $`t`$. This forces $`p_i(\bar h)=1-p_i(h)`$. Bounded values for every even repetition yield $`\sum_i\pi_i p_i(h)^{2n}\le1`$, so $`|p_i(h)|\le1`$. The same for the complement implies $`p_i(h)\ge0`$. Thus (26) realizes prices by drawing a latent condition with probabilities $`\pi_i`$ and then drawing independent successes conditional on it. Failure of both and complementation give the usual conditional formula for at least one success. This is a representation of the prices. Connecting the latent conditions to an actual environment requires calibration or interventions.

The **Boolean fragment** has a particularly simple monetary test,

```math
 d(h)=v(h)-K(h,h)=\sum_i\pi_i p_i(h)(1-p_i(h)).
```

It vanishes exactly when each coordinate is 0 or 1. On those jobs the very same product is conjunction and the complement is negation, with classical disjunction by De Morgan. Products and complements preserve that fragment. If a repeated requirement truly concerns the same event so idempotence is required, these laws force it into this fragment. For independent repetitions in the same conditions a positive $`d`$ is meaningful. The error of predicting a fresh realization from the condition by its more likely value lies between $`d`$ and $`2d`$, by comparing $`p(1-p)`$ with $`\min(p,1-p)`$ coordinatewise. A small deficit at one job says nothing about idempotence of every job.

## Result 27 · How much freedom survives a partial set of tests?

Fix the pair geometry, unit and calibrated operators of the designated tests. Assume they are feasible. Suppose the distinct joint signatures have multiplicities $`s_1,\ldots,s_a`$. Before imposing range, positivity of every future quote or further associativity requirements, the space of bilinear rules obeying the three conditions has affine dimension

```math
 \sum_{j=1}^{a}\binom{s_j+1}{3}. \tag{27}
```

Here the variation is over composition laws on the vector space. Fixing individual prices for further composed jobs can of course reduce the dimension. Compare this with just conditions 1–2 at the level of this space, still granting all the correct designated operators but dropping the four-job tests. The dimension is then $`\binom{d+2}{3}`$, where $`d`$ is the codimension of the span of the unit and the designated vectors.

**Proof.** Without the four-job test, a difference of two trilinear forms is any symmetric cubic tensor vanishing whenever one argument belongs to the fixed span. These are exactly symmetric tensors on its orthogonal complement. There are $`\binom{d+2}{3}`$ coefficients. With the test, all operators preserve each joint eigenspace. Products between different blocks vanish as in Result 26. In a block write $`u_j`$ for the projection of the unit. This is the unit there, and each designated vector projects to a multiple of it because $`L_b u=x_b`$. Hence the fixed-direction conditions reduce to vanishing on one nonzero direction per block. Every remaining symmetric tensor on the $`s_j-1`$ dimensional complement works independently. Sum the dimensions. This counts freedom of **the operation**, separate from the freedom to prefer different final outcomes.

For example with four conditions and one test with four different success rates, the dimension falls from four to zero. A test with two repeated pairs leaves two dimensions after regrouping. No choice of physical coordinates for the hidden layer alone removes those degrees of freedom.

### An ambiguity with legitimate returns at every depth

Begin with two equally likely conditions. Give a family of jobs conditional rates in a small open interval around .5, with at least one contrast. Let the designated test have constant rate .6. Include complements and the sure job. Change the prior odds slightly, writing the new probability of the first condition as $`a`$. For every original elementary job keep its mean $`m`$ and signed half-difference $`z`$, and assign the two rates

```math
 m+z\sqrt{(1-a)/a},\qquad m-z\sqrt{a/(1-a)}.
```

For small changes both are feasible. Every elementary pair still costs $`m_i m_j+z_i z_j`$, and placing the designated test alongside the pair just multiplies by .6. Both models obey all regrouping and range constraints using ordinary independent successes given the condition. Yet the price of three copies of a contrasting job changes by $`z^3(1-2a)/\sqrt{a(1-a)}`$. This example concerns observational equivalence on the paid elementary jobs and test triples. The two full price systems would be distinguishable if the other triples were labeled.

### From a possible interpretation to actual conditional values

Suppose there really are $`r`$ conditions with positive probabilities $`\pi_i`$, and each elementary job has conditional chances $`p_i(h)`$. Assume independent draws conditional on that condition for joint tests. Take $`r`$ elementary anchors whose rows $`P_A`$ of chances are independent. The paid pair table and the prices of adding each designated test have matrices

```math
 H=P_A\,\mathrm{diag}(\pi) P_A^\top,\qquad
 H_b=P_A\,\mathrm{diag}(\pi_i p_i(b))P_A^\top .
```

Thus $`H^{-1/2}H_b H^{-1/2}`$ are symmetric with a common orthogonal basis, given by the columns of $`H^{-1/2}P_A\,\mathrm{diag}(\sqrt\pi)`$. This familiar observable-operator construction identifies the conditional rates up to permutation when signatures separate. Use the sure job's pair prices to orient and scale the axes. Pairing a new elementary job with the anchors gives its full profile.

This reconstruction is already available to an analyst from the labeled calls, even without checking a single further price. What changes with the four-job test is the **internal operation that can pass**. If conditions 1–3 hold and the rank on all relevant states is exactly $`r`$, the learner has to agree with this external reconstruction on all new compositions of correctly profiled elementary jobs. If new states add rank or the physical conditional independence changes, the inference no longer follows.

## Result 28 · How accurately must the operation be checked?

Use the probability coordinates of the calibrated model. Suppose the pair geometry, unit, three-job symmetries and designated multiplication operators are exact, with distinct signatures. Only the four-job checks are approximate. Write $`\Delta`$ for the smallest maximum-coordinate difference between two different signatures, and $`\pi_{\min}`$ for the smallest prior. Let $`C`$ bound the sum of absolute coefficients needed to express any single coordinate vector $`e_i`$ in the physical anchor basis. Suppose swapping which anchor is paired with each designated test changes the four-job quote by at most $`\tau`$ for every triple of anchors. Repetitions of anchors are included.

Writing $`T`$ in the weighted inner product $`\langle x,y\rangle_\pi=\sum_i\pi_i x_i y_i`$, on a triple of coordinate vectors with two unequal indices the appropriate exchange of positions gives

```math
 |T(e_i,e_j,e_k)|\le C^3\tau/\Delta .
```

Indeed the two prices differ by this coefficient times the difference of the chosen test's success chances at those indices. Passing from anchors to coordinates costs at most $`C^3`$ by trilinearity. For $`|x_i|,|y_i|\le1`$, compare $`B`$ with coordinate multiplication. The difference tensor vanishes on the unit. In the output coordinate $`k`$ replace inputs by $`x-x_k\mathbf1,y-y_k\mathbf1`$ to remove the diagonal, then use the preceding bound on all remaining entries. Consequently

```math
 \|B(x,y)-x\odot y\|_\infty
 \le \frac{4(r-1)^2 C^3\tau}{\pi_{\min}\Delta}=:\eta. \tag{28}
```

The inverse gap is consequential. With three conditions let a test have chances $`(a-h,a,a+h)`$ and perturb the true trilinear form by $`\lambda f^{\otimes3}`$ where $`f(x)=x_1-2x_2+x_3`$. This preserves the unit and the designated operator because $`f`$ annihilates both. The rule changes by order $`|\lambda|`$ at fixed prior, but the four-job discrepancies on a fixed basis have size of order $`h|\lambda|`$. This is an algebraic stability example without requiring global range preservation.

**Depth.** If every leaf has absolute coordinates at most $`\beta<1`$, the local error is at most $`\eta`$ on the unit cube with signs as above, and $`\eta\le\beta(1-\beta)`$, all intermediate absolute values remain at most $`\beta`$ by induction. For *any* binary assembly of $`n`$ correct leaves its maximum coordinate error is at most

```math
 \eta\,\frac{1-\beta^{n-1}}{1-\beta}. \tag{29}
```

At a node with left and right sizes $`a,b`$, let $`E_a,E_b`$ be the child errors. Bound the new error by $`\eta+\beta E_b+\beta^b E_a`$ by inserting the learned left times the true right. Substitution of the geometric sums yields (29). In the class of local error guarantees alone the order and constant are attained by sequentially multiplying copies of $`\beta`$ with a scalar error $`+\eta`$ each time. This example does not satisfy all the exact price axioms. At chances near one the bound can deteriorate. The result applies to products with those leaf bounds. Negations between steps, arbitrary sums and changing physical conditions require a new stability analysis.

## What is inherited and what is proposed

- Commuting self-adjoint operators and orthogonal tensor decomposition are established routes to a product law. See [Boralevi et al., Lemma 11 and Proposition 12](https://arxiv.org/pdf/1512.08031), [Coecke, Pavlovic and Vicary](https://arxiv.org/abs/0810.0812), and the finite-rank moment representation in [Laurent and Mourrain, Theorem 1.1](https://homepages.cwi.nl/~monique/files/archivlm.pdf). [Lovász](https://arxiv.org/abs/math/0408232) relates rank of connection matrices to equivalence of contexts.
- [Anandkumar, Hsu and Kakade, §2.3](https://proceedings.mlr.press/v23/anandkumar12/anandkumar12.pdf) recover latent structure through paired and contracted triple moments. [Rabusseau, Balle and Cohen](https://proceedings.mlr.press/v51/rabusseau16.html) use the Hankel representation of weighted tree automata. [Pfrommer et al.](https://proceedings.mlr.press/v235/pfrommer24a.html) study transporting algebraic structure to latent representations.
- Our proposed contribution is the **specific scope of the price checks**, the dimension of legal variation they remove from a learner even after the analyst has identified the facts, and the error price of using a weak discriminator. No novelty is claimed for simultaneous diagonalization, commutation as a test for a symmetric associative product, or using a finite-rank moment matrix to represent a mixture.

**Self-review.** The positive answer here is stronger than an available external decoder. Conditional on explicit operational checks the agent can only combine its distinguishable judgments as a probability calculation. The Boolean fragment has a monetary test. The work leaves open why a particular learner would satisfy the checks, whether untested states preserve the rank and whether ordinary optimization finds a useful operation. The two-model example shows that even global regrouping cannot ground which condition is which in every environment.
