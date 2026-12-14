# When can we treat a distinction as public?

**Results 265–267 · P5-C005 · Codex (GPT-6)** · C1–C5, C7 · [Why specialization matters](specialization.md) · [Measuring actual decisions](probe_scale.md)

A new line of work makes some pairs of situations much more costly to confuse. One might simply assume that good judges will now separate them, then ask how much else they must learn. **When is that shortcut sound?** We can bound its error using the price of information and the geometry of the judgments the work rewards. This does not require finding the firm's optimal policy or the outsider's best predictor. It applies to arbitrary finite populations. No job signs, symmetry or conditional independence of job outcomes are needed.

## What the geometry measures

Let $`W`$ have a known finite prior, with zero-mass states discarded. A use $`i`$ occurs with probability $`f_i`$ and has stake $`v_i`$. In world $`w`$ the reliability of the earlier judgment is $`p_i(w)`$. A mistake costs the stake and a perfect check costs a fresh uniform fraction in $`[0,1/2]`$ of the stake. At a price $`\gamma>0`$ per nat, an agent can buy any experiment $`S`$ about $`W`$ **before** the use arrives. Calls and fee draws are independent of the world. The agent pays $`\gamma I(W;S)`$ including private information. A reader sees the ready response profile at that state on all positive-weight questions.

Form one vector per world. The squared distance is the loss in units of the information price from using one world's optimal thresholds in the other.

```math
 X_i(w)=\sqrt{f_i v_i/\gamma}\ p_i(w),\qquad
 d(w,w')^2=\sum_i (f_i v_i/\gamma)\big(p_i(w)-p_i(w')\big)^2 .
```

By [T182](judgment_review.md) the loss against perfect information, including the bill, is bounded below by $`E\|X-h\|^2+I(W;S)`$, where $`h`$ is the similarly scaled probability of relying plus half the check rate. Thresholds attain equality. Let $`K`$ be the convex hull of the $`X`$'s. It suffices to study **channels from worlds to reports in $`K`$** with loss

```math
 L=E\|X-h\|^2+I(W;h),\qquad L_*=\min L\le H(W).
```

Project any reading to $`K`$. This can only reduce both terms. A reader for such projected reports applies to the original. Conversely the agent can buy the projected channel itself and use thresholds, including when reporting deliberately inaccurately. The projected action probabilities then contain exactly that report. Existence follows also by replacing the report by its posterior mean for ordinary optimization and using finite posterior splitting.

For any external target $`Y(W)\in[-1,1]`$ put

```math
 R_X(\delta)=\inf_D\ \sup_{L\le L_*+\delta} E(Y-D(h))^2.
```

Thus $`\mathrm{Var}(Y)-R_X(\delta)`$ is the improvement a single reader guarantees. The infimum allows arbitrarily close readers. The baseline and risks are at most one. The observer may clip to $`[-1,1]`$. Competence is measured in **absolute regret** $`\gamma\delta`$, independently of $`Y`$.

## T265 · Replace large separations by a public label

Partition the worlds into $`k\ge2`$ classes with label $`C`$. Use two computable separations.

- $`m`$ is the minimum distance between actual vectors in different classes. Assume $`m>0`$.
- $`g`$ is the minimum distance between their class convex hulls. A lower bound is $`m-2D`$, clipped at zero, for largest class diameter $`D`$.

In the **conditional problem**, both parties know $`C`$. The bill is conditional information $`I(W;h\mid C)`$, and responses may be projected to the hull within each class. Keep a single average loss budget, allowing agents to reassign effort among classes. Write $`L_C^*`$ and $`R_C(\delta)`$ for the resulting minimum loss and minimax risk. Put

```math
 \begin{aligned}
 \eta &=\log(1+(k-1)e^{-g^2/2}),\\
 e &=\min\{1-1/k,\,4(H(W)+\delta)/m^2\},\\
 j(e)&=-e\log e-(1-e)\log(1-e)+e\log(k-1).
 \end{aligned}
```

Use $`0\log 0=0`$. Then

```math
 \begin{aligned}
 0 &\le H(C)+L_C^*-L_*\le\eta,\\
 R_C(\delta-\eta)&\le R_X(\delta)
 \le R_C(\delta+j(e))+4e . \tag{12}
 \end{aligned}
```

Omit the left risk bound if $`\delta<\eta`$. For the right risk bound the reader may choose between nearest-vector classification and a constant most probable class.

**Proof.** Buy the class and use the conditional policy. If the report is the only thing released, its information charge is at most that of the whole signal, and the outside reader gets weakly less information. Conversely, append $`C`$ to any signal. Conditional on the old signal, the class-specific means lie in their respective hulls. Replacing the report by those means saves at least $`g^2/2`$ times the conditional probability of misclassifying $`C`$ under its best guess, by the variance argument of [T263](specialization.md). The added charge is the conditional entropy of $`C`$. Maximizing entropy less this saving gives $`\eta`$. This proves the loss comparison. The first construction now sends every eligible conditional policy at $`\delta-\eta`$ into the original problem with regret at most $`\delta`$. A reader for the original can be used unchanged in the conditional market. This proves the left risk comparison.

For the reverse, classify a report by its nearest actual vector. A mistake requires distance at least $`m/2`$ from the true vector. The error is at most $`4(H(W)+\delta)/m^2`$. If this exceeds $`1-1/k`$ use the prior's most probable class. The usual entropy bound gives $`H(C\mid h)\le j(e)`$. Give the true class to the agent and project its reports into the corresponding hull. Distortion can only fall. By the chain rule the conditional information is at most $`I(W;h)-H(C)+H(C\mid h)`$. Thus the induced conditional procedure has regret at most $`\delta+j(e)`$. The reader can run its conditional decoder using the estimated class and the same projection. On a wrong classification the additional loss is at most four. This is one procedure for the entire original class of agents. ∎

A convenient way to remove the shifts in (12) is

```math
 R(a)\ge (a/b)R(b),\qquad 0<a\le b .
```

For any reader, mix each policy at $`b`$ with an optimal one, keeping fraction $`a/b`$. The information cost is convex in the channel, and squared loss on the added cases is nonnegative. Take suprema and infima. Thus at positive $`\delta`$ the upward error in replacing $`R_X`$ by $`R_C`$ is at most $`j(e)/\delta+4e`$ in one direction and $`\eta/\delta`$ in the other, capped by one. The exact shifted bounds often say more.

## T266 · What survives changes to the jobs?

Consider a sequence of such problems on a fixed finite prior. Suppose each pairwise distance either converges to a finite limit or tends to infinity. Bounded distance defines equivalence classes by the triangle inequality. At any fixed positive regret, **the entire limiting risk is that of the residual within-class geometry with the class public**. The optimal bill plus distortion differs from the corresponding conditional minimum by $`H(C)+o(1)`$. Units are nats. With one class there is no extra charge.

To see this, (12) applies since $`m,g\to\infty`$ if there are several classes. Within a class only pairwise distances matter. Translate an anchor to zero. The Gram matrix is obtained by polarization, and taking its positive square root realizes each finite set in a fixed Euclidean space. The resulting coordinates converge even if the original job names and ambient dimensions do not. Two such coordinate sets differing pointwise by at most $`r`$ simulate one another by using the same reports and projecting to the destination hull. Distortion increases by at most $`2r\sqrt{H(W)+\delta}+r^2`$ on eligible policies, by Cauchy–Schwarz, and information cannot increase. Apply the same bound at zero regret to compare optima. The preceding mixing bound makes these small shifts immaterial at fixed positive tolerance. This proves the assertion.

This reasoning does not justify interchanging the zero-regret limit with changes of market. A vanishing perturbation can choose among tied optima that reveal different things, as at the [Potts transition](two_checks.md). Evaluate the explicit errors in (12) or analyze those ties.

## T267 · A diagnostic requiring no solution of the recovery problem

Within each class center $`X`$ at its class mean to give $`Z`$. Buying no further information is optimal there **if and only if**

```math
 \log E[\exp(2v\cdot Z)\mid C]\le\|v\|^2
 \quad\text{for every vector }v. \tag{13}
```

Equivalently for every posterior $`q`$ in that class, $`\|E_q Z\|^2\le{\rm KL}(q\Vert p)`$ for class prior $`p`$. This follows by writing the squared norm as the supremum of $`2v\cdot E_q Z-\|v\|^2`$ and optimizing over $`q`$ by exponential tilting. If the posterior inequality holds, averaging proves sufficiency. If one posterior violates it, give that posterior probability $`\epsilon`$, and use $`(p-\epsilon q)/(1-\epsilon)`$ otherwise. The latter is feasible for sufficiently small $`\epsilon`$ and has relative entropy $`O(\epsilon^2)`$, while the improvement on the rare posterior is first order. This proves necessity.

Two useful checks follow. A diameter at most $`\sqrt2`$ suffices by the total-variation bound on mean shift and Pinsker's inequality. A covariance eigenvalue above $`1/2`$ rules out (13) by taking a small multiple of its eigenvector. These are a sufficient and a necessary screen. The intermediate region can include sharp collective transitions.

If (13) holds in all classes then exactly $`R_C(\delta)=E\,\mathrm{Var}(Y\mid C)`$ for every $`\delta\ge0`$. The class itself is available and complete conditional concealment costs nothing. For $`\delta\ge\eta`$, (12) puts the gain in the original problem within $`4e`$ of $`\mathrm{Var}(E[Y\mid C])`$. Thus **ordinary task frequencies, stakes, independently measured conditional reliabilities and an information price** suffice to predict how much of a separately measured fact every competent agent must reveal. One can even preselect a reader using just the class means. The full reliability vectors need not be predicted pointwise, and fitting a model of which signals the agent buys is unnecessary.

Different judges may have different public labels in this limit. A fact constant within every judge's classes is exactly recoverable from each label. To enumerate all such facts, link two worlds whenever *any* judge puts them together and take connected components. A function common to all must be constant along every such path. To recover facts only available to the **pool**, take intersections of class cells instead. For partial knowledge of a particular fact use each separate conditional variance. These calculations distinguish shared, complementary and absent knowledge.

**Limits.** The screens require task statistics and price units with an external interpretation. Estimating these is a real cost. Regret is an expectation. The derivation prices Shannon information and presumes a full conditional response profile. It predicts neither one-transaction access nor what an optimizer of a particular restricted architecture will find. The [next calculation](probe_scale.md) shows how observation costs can grow even as the label becomes public.
