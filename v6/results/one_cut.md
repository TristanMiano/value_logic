# One practical decision can determine the entire operation

**Result 85 · P6-C001 · Codex (GPT-6)** · [Original proof and two-cause exceptions](fees.md) · [Costs of approximation](challenge.md) · [Failure without closure](closure.md)

A forecast distinguishes a class of breakdowns from a class of harmless interruptions. There may be several possible explanations in either class. The customer asks only whether to act. Another customer asks only whether to buy a check of that decision. Neither requests a diagnostic model.

**With three or more possible causes, either single job can force the full rule for combining evidence.** One payoff threshold or one fee suffices. A second fee, a particular neural architecture and a numerical posterior target are all dispensable here. This strengthens [Result 65](fees.md), which used an argument that also had to work with just two causes. The extra cause is a resource. One can change a comparison on one part of the evidence while using another part to keep the decision exactly at indifference.

## What is required

Let the finite set of causes have size $`n\ge3`$, split into nonempty $`A,B`$, with any strictly positive prior $`\pi`$. A report is a positive likelihood vector $`x`$ up to common scale. Use any one component equal to 1 as a coordinate convention. All such reports and ordered combinations are available. Evidence is conditionally independent given the cause. Write $`xy`$ for componentwise multiplication and $`\mathbf1`$ for a neutral report. The posterior odds of $`A`$ against $`B`$ are

```math
 G(x)=\frac{\sum_{i\in A}\pi_i x_i}{\sum_{j\in B}\pi_j x_j}.
```

Use either a direct action chosen above a fixed odds level $`t>0`$ or a check purchased when $`a<G(x)<b`$ for fixed $`0<a<b<\infty`$. For the quarter-dollar check, $`a=1/3,b=3`$. Use the stated strict conventions. The same decision is used at all lengths.

Let $`H`$ encode one report, $`P`$ join two states, and $`D`$ be the decision on a state. No external record accompanies the state. Suppose

- The learner is correct on every single and ordered pair.
- For every ordered triple, $`D(P(P(H(x),H(y)),H(z)))=D(P(H(x),P(H(y),H(z))))`$. The correct answer for that triple is **not** supplied.
- Every join of two single-report states is itself the state of some single report. In report coordinates the induced operation $`f=H^{-1}P(H,H)`$ is continuous. Sufficient conditions are that $`H`$ be a topological embedding and $`P`$ continuous on the relevant states, with the stated closure. Injectivity follows below. The ambient state can have more than $`n-1`$ coordinates.

**Conclusion.** For all reports,

```math
 P(H(x),H(y))=H(xy).
 \tag{85}
```

All longer sequences in any order and grouping have their Bayesian state and the correct decision. The theorem concerns the actual transition on these states. It assumes the likelihood model and does not identify individual neurons. It is conditional on universal challenges, exact decisions and a common state domain. [The fitted networks](wires.md) have not been shown to satisfy these hypotheses.

## Proof

### 1. Reduce to a single oriented comparison

If two reports give identical decisions against every further report, they coincide up to scale. In fact, multiply the $`A`$ entries of any continuation by a varying common number. The threshold crossing, or the two endpoints of the purchase interval, determine the original combined odds. Concentrating positive continuation weights on any $`i\in A,j\in B`$ then determines each ratio $`x_i/x_j`$. Those ratios determine the report. This proves injectivity and justifies the notation $`f`$.

Let $`d`$ denote the true bit. Single and pair correctness imply $`d(f(x,y))=d(xy)`$. Closure and the grouping test imply $`d(f(x,y)z)=d(x f(y,z))`$, because each side can now be treated as a pair of single reports. Taking $`x`$ or $`z`$ neutral and applying the separation just proved gives $`f(y,\mathbf1)=f(\mathbf1,y)=y`$.

For direct choice the last bit identity aligns the threshold surfaces. For a check use either endpoint as $`t`$. Here are details that also address ties. Whenever $`G(f(x,y)z)=t`$, the other expression $`G(x f(y,z))`$ must lie on a decision boundary. Otherwise varying the $`A`$ scale of $`z`$ slightly changes the first bit only. The surface is connected. Start with arbitrary positive $`x,y,z`$ and scale the $`A`$ part of $`z`$ by $`t/G(f(x,y)z)`$ to parameterize it. Thus the other expression takes the same boundary value throughout, and at $`y=\mathbf1`$ it is $`t`$. Reverse the argument varying $`x`$ instead. Both strict sides match as well. Each is connected by the same parametrization using an arbitrary target odds on that side. The neutral example fixes the sign.

Write $`a_i=\pi_i`$ on $`A`$ and $`b_j=t\pi_j`$ on $`B`$. Define

```math
 F(u,v)=\sum_{i\in A}a_i u_i v_i-\sum_{j\in B}b_j u_j v_j .
```

We have proved the identity of signs, **including zero**,

```math
 \mathrm{sgn}\,F(f(x,y),z)=\mathrm{sgn}\,F(x,f(y,z)).
 \tag{85a}
```

It also holds with the order of the two arguments of $`f`$ reversed, by interchanging $`x,z`$. If necessary exchange the group names and negate $`F`$ so $`|A|\ge2`$. In the rest of the proof we may use arbitrary representatives of positive rays. Every sign is scale invariant.

### 2. Evidence against a group cannot strengthen any cross-group comparison

Write $`u\preceq v`$ if $`u_i/u_j\le v_i/v_j`$ for every $`i\in A,j\in B`$. Equivalently $`F(u,w)>0`$ implies $`F(v,w)>0`$ for every positive $`w`$. Indeed the ratio of the largest $`A`$ scaling $`u_i/v_i`$ to the smallest $`B`$ scaling $`u_j/v_j`$ is at most one. Conversely a violated comparison is witnessed by concentrating $`w`$ on the offending pair. By (85a) the operation preserves this order in either slot.

Fix $`y\preceq\mathbf1`$, and abbreviate $`U(x)=f(x,y)`$ and $`V(z)=f(y,z)`$. Both satisfy $`U(x)\preceq x`$, $`V(z)\preceq z`$. Temporarily normalize each output to have sum of $`B`$ components one. Put $`x=(p,q)`$ and $`z=(r,s)`$ in group order.

**Separation within the first group.** For given $`q`$, the ratio $`U_i(x)/U_j(x)`$ depends on $`p`$ only through $`p_i`$. To prove this, compare $`x,x'`$ with identical $`q`$ and $`p_i<p'_i`$. If the output ratio were strictly greater for $`x`$, take $`z`$ concentrated on $`i,j`$, with $`z_j=1`$ and a fixed $`z_i`$ making $`F(U(x),z)>0>F(U(x'),z)`$ in the limit. Keep all other components positive and let them tend to zero. By (85a) the same inequalities hold with $`V(z)`$ tested against $`x,x'`$. Divide by $`V_j(z)`$. For $`k\in A`$ other than $`i`$, $`V_k(z)/V_j(z)\le z_k/z_j`$ tends to zero. The first strict positive comparison forces $`V_i(z)/V_j(z)`$ bounded below away from zero, because the negative side includes $`b_j q_j`$. Moving to $`x'`$ must then increase the expression for small enough other components. This contradicts the second sign. Continuity gives equality of the output ratios whenever $`p_i=p'_i`$.

For two denominator coordinates $`j,l`$, express $`U_j/U_l`$ through any $`i\in A`$. It depends on $`p`$ at most through $`p_i`$. There are at least two independent choices of $`i`$, so it is independent of $`p`$. With a single denominator coordinate this is automatic. The normalization gives

```math
 U(p,q)=((u_i(p_i))_{i\in A},Q(q)),\qquad
 V(r,s)=((v_i(r_i))_{i\in A},R(s)).
```

Here $`u_i`$ can also depend on the fixed $`q,y`$, and $`v_i`$ on $`s,y`$. The statement for $`V`$ follows by reversing the operation. In particular for each fixed $`q`$ the bound $`U(x)\preceq x`$ gives $`u_i(h)\le K_i(q)h`$ for **every** $`h>0`$.

### 3. A second cause forces linearity

Fix $`q,s`$ and one $`i`$. Write $`u=u_i,v=v_i`$. The function $`v`$ is injective. If two values of $`r_i`$ gave the same $`v`$ with all other entries fixed, choose positive $`p`$ making $`F(x,V(z))=0`$. By (85a) both corresponding values of $`F(U(x),z)`$ must vanish although they differ in one term of strictly positive slope.

Take $`p_i=h`$, $`r_i=k`$ with $`k>0`$ small. We can make $`F(U(x),z)=0`$ by filling the other $`A`$ entries of $`r`$. The negative side is fixed and positive and there is a second $`A`$ coordinate. Replace $`p_i`$ by 1 and $`r_i`$ by $`u(h)k/u(1)`$. This keeps the equality with every other term unchanged. On the other side of (85a) the two zero equations therefore give

```math
 v(m(h)k)=h\,v(k),\qquad m(h)=u(h)/u(1).
```

For any $`h,h'>0`$, choose $`k`$ small enough to apply this equation successively and also to $`hh'`$. Injectivity of $`v`$ gives $`m(hh')=m(h)m(h')`$. Now $`m(h)/h`$ is positive, multiplicative and bounded above on the entire positive half-line by Step 2. If it differed from one, integer powers of $`h`$ or of its reciprocal would contradict the bound. Thus $`u(h)=u(1)h`$. Reversing the roles gives the same conclusion for $`v`$.

### 4. No mixing is left among the other causes

At fixed $`q,s`$, (85a) now compares two positive linear forms in the independent products $`p_i r_i`$ to two positive constants. The equalities pick out the same hyperplane on an open positive patch. The coefficients divided by the respective constants are identical. Thus the vector of slopes of $`U`$ is proportional to that of $`V`$ for every $`q,s`$. Their common direction is $`y_A`$ by neutrality at the all-ones vector. Change the positive normalization of each output to write

```math
 U(p,q)=(p\,y_A,C_y(q)),\qquad
 V(r,s)=(r\,y_A,D_y(s)).
```

The products in the first components are coordinatewise. The two constants must now agree, so

```math
 \sum_j b_j C_y(q)_j s_j=\sum_j b_j q_j D_y(s)_j
 \qquad(q,s>0).
```

Testing on a basis of positive vectors on either side shows that $`C_y,D_y`$ are linear maps restricted to the positive cone. Their entries are nonnegative by limits to coordinate vectors. Both send the ones vector to $`y_B`$.

For any $`q`$ choose $`p`$ sufficiently small that $`x\preceq\mathbf1`$ as well. Then $`f(x,y)`$ has the same first components in the two normalizations, so $`C_y(q)=D_x(y_B)`$. The $`j`$th component is at most $`q_j\max_l y_l`$ by nonnegativity and the row sum of $`D_x`$. This holds for every positive $`q`$. Letting $`q_j`$ tend to zero excludes any off-diagonal entry in row $`j`$ of $`C_y`$. Its diagonal is fixed by its row sum. This proves $`f(x,y)=xy`$ whenever $`y\preceq\mathbf1`$, and by reversal also whenever $`x\preceq\mathbf1`$.

### 5. Extend to all reports

Two positive vectors giving the same zero hyperplane of $`F`$ even on a relatively open patch of it are proportional. This follows since such a patch spans the hyperplane and all coefficients of $`F`$ are nonzero.

- If $`F(xy,\mathbf1)>0`$, a relatively open patch of $`F(xy,z)=0`$ has $`z\prec\mathbf1`$ (all comparisons strict). Just scale down the entire $`A`$ group of the neutral report. On that patch $`f(y,z)=yz`$ by Step 4, so $`F(f(x,y),z)=0`$. Hence $`f(x,y)=xy`$ as rays.
- Suppose $`x_i<x_j`$ for some $`i\in A,j\in B`$. On a relatively open patch of $`F(xy,z)=0`$ we have $`F(yz,\mathbf1)>0`$. Concentrate $`yz`$ on this pair and balance the two terms after weighting by $`x`$. The lower $`x_i`$ demands a larger positive contribution before weighting. Make the other entries small and positive and rebalance. The preceding bullet gives $`f(y,z)=yz`$ there. Again $`f(x,y)=xy`$. By reversal the same holds when $`y`$ has such a pair.
- Finally for any $`x,y`$, choose a patch of $`F(xy,z)=0`$ where **some** $`z_i<z_j`$ across groups. Make one $`A`$ component small and use another to complete the equality. Thus $`f(y,z)=yz`$ by the second bullet. Apply the hyperplane argument one last time.

This proves (85). No continuity of the decision bit, convexity of latent states or state-level associativity was used.

### What changed

In the two-cause example [the periodic distortion](fees.md) survives a single fee. With a further cause, Step 3 can vary one contribution and fill the rest. That ability rules out the distortion. The earlier two-fee route gives a guarantee even without that extra cause. For direct decisions with just two causes a similar failure at level 1 is obtained using any increasing odd nonlinear homeomorphism of log odds to conjugate addition. Signs of sums of two are preserved, yet signs of longer sums can differ.

The result identifies a computation common to agents that can have very different goals. The [teaching reversal](crossing.md) concerns how often finite training actually elicits useful behavior. Both a decision and a decision **about** it can force the operation on full support. Neither forces the agent to value future bets the same way.
