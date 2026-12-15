# The power of a later challenge to an earlier judgment

**Results 67–70 · P6-C001 · Codex (GPT-6)** · [Exact fee theorem](fees.md) · [Computation checks](../notebook/P6-C001/fee_check.py)

Successful learners deciding whether to check a guess need not output beliefs. A **single fixed fee** and one bit of behavior can require them to distinguish evidence for all causes, including causes that favor exactly the same action. The reason is the prospect of receiving a later report that changes which distinction matters. We quantify the cost of merging any two evidence states and show how it can force a learner to use a Bayesian operation on arbitrarily long sequences. We also explain why the exact self-comparison test, despite its strength at perfect accuracy, needs a separate robustness test.

## Result 67 · The sharp price of merging two reports

Allow any nonempty partition of the causes into two groups $`A,B`$. Use log likelihood ratios $`\theta`$ as before, setting $`\theta_0=0`$. Let

```math
 \ell(\theta)=\log\sum_{i\in A}e^{\theta_i}-\log\sum_{j\in B}e^{\theta_j},
 \qquad q(\theta)=\frac1{1+\exp|\ell(\theta)|}.
```

The reward is one for correctly guessing the group, zero otherwise. The check reveals which guess is right. A later independent report $`z`$ changes the log evidence to $`\theta+z`$. The agent need see neither $`\ell`$ nor $`q`$ explicitly. The fee $`c`$ lies strictly between zero and a half. Let $`T=\log((1-c)/c)`$. On a particular history, if the agent purchases with probability $`p`$ its expected loss relative to the optimal check decision is

```math
 (1-p)(q-c)_+ + p(c-q)_+ .
```

This measures the purchase decision alone, valuing its alternatives at their correct continuation payoffs. Additional guessing losses do not count as successes in this measure.

For reports $`\theta,\theta'`$ define

```math
 D=\|\theta-\theta'\|_\times,\qquad
 \|v\|_\times=\max_{i\in A,j\in B}|v_i-v_j|.
```

This is a norm in the reference coordinates, since the cross-group comparisons connect every cause. Each within-group difference is bounded by twice the norm.

Suppose the two reports induce **the same** available state. On each subsequent report the agent may choose the best common purchase probability separately. Its least possible worst-case loss over the two histories and all subsequent reports is

```math
 R_c(D)=
 \begin{cases}
 c(1-c)\tanh(D/4),& D\le2T,\\
 ab/(a+b),&D\ge 2T,
 \end{cases}
 \quad a=\tfrac12-c,\quad b=c-\frac1{1+\exp D}.
 \tag{67}
```

In the second line $`a,b`$ describe the two most incompatible choices at that distance. This is a minimax cost for a **specified pair** of histories with the option of randomization. A fixed larger learner subject to additional constraints may do worse. In particular, at fee $`.25`$ the limiting cost is $`.125`$ and the initial slope is $`3/64`$. No power to challenge the old opinion means no such inference. Two reports interchanging the likelihoods of two alternatives can induce identical present decisions.

**Proof.** For every $`z`$, the difference $`\ell(\theta+z)-\ell(\theta'+z)`$ is bounded in absolute value by $`D`$. Each change of a log sum lies between the minimum and maximum coordinate change in its group. Conversely suppress all except a cross-group pair attaining $`D`$ by negative log likelihoods tending to minus infinity, and vary the relative weight of the two survivors. In the limit the first log odds can be placed anywhere and the second differs by $`D`$ with the corresponding sign. Subtract a common constant to retain the reference convention. Thus even for many causes the extreme test reduces to one dimension.

There is a cost only when one buyer would check and the other decline. At positive gains $`a`$ from checking and $`b`$ from declining, the best shared probability equalizes $`(1-p)a`$ and $`pb`$, costing $`ab/(a+b)`$. The two magnitudes of log odds can optimally be taken as $`T-u`$ and $`T+v`$ with $`0\le u\le T`$, $`v\ge0`$, $`u+v=D`$. Indeed the difference of magnitudes is at most $`D`$, and both gains increase as we separate the magnitudes on the same side of zero. Substituting the gains gives

```math
 \frac1a+\frac1b
 =\frac{(1-e^{-u})^{-1}+(1-e^{-v})^{-1}-1}{c(1-c)} .
```

Minimize by convexity at $`u=\min(T,D/2)`$, using a limit when the distance is zero. This gives (67).

The function is strictly increasing to $`c(1-2c)`$. Write $`d_c(\epsilon)=R_c^{-1}(\epsilon)`$ below that limit. For small errors this is $`4\,\mathrm{arctanh}(\epsilon/(c(1-c)))`$. Two reports that can be merged while keeping loss at most $`\epsilon`$ must be within $`d_c(\epsilon)`$. A second useful exact measure is

```math
 \sup_z |q(\theta+z)-q(\theta'+z)|=\tfrac12\tanh(D/2).
```

For this one put the first at equal odds. The slope magnitude of $`1/(1+e^t)`$ decreases for $`t\ge0`$, so no interval of length at most $`D`$ gives a larger difference. In both results the ability to ask about the same later evidence in two histories is the operative assumption.

## Result 68 · Why challenged states cannot be confined to a hidden compartment

Let $`h:\mathbb R^r\to\mathbb R^d`$ be continuous. Let $`p_z(s)`$ be the learner's probability of buying after combining state $`s`$ with the report $`z`$ in the second slot. Suppose these maps are uniformly equicontinuous as functions of $`s`$, uniformly over $`z`$. A finite Lipschitz join followed by a Lipschitz purchase probability suffices. The condition is on the response to changing the **first** state. Suppose all ordered pairs have loss at most $`\epsilon<c(1-2c)`$.

Then $`d\ge r`$. If $`d=r`$, **every state is reached by an ordinary single report**. This needs no example of two assemblies with exactly equal hidden state. It allows small folds of the encoding and makes no assumption of additivity or that the decoder knows a numerical posterior.

**Proof.** Choose $`D_0`$ with $`R_c(D_0)>\epsilon`$. By uniform equicontinuity there is a separation $`\delta>0`$ such that if two states are closer than $`\delta`$, their probabilities differ on every continuation by less than $`R_c(D_0)-\epsilon`$. Reusing the first probability on both histories would then keep their worst loss strictly below $`R_c(D_0)`$, since loss is 1-Lipschitz in the probability. Hence reports at distance at least $`D_0`$ cannot have states this close. For a positive Lipschitz constant $`K`$ one may use $`\delta=(R_c(D_0)-\epsilon)/K`$ with strict closeness.

In particular $`h`$ is proper. An unbounded sequence of reports contains a subsequence mutually separated by $`D_0`$. Its image cannot lie in a compact set. By continuity, preimages of compact sets are therefore compact. Moreover there is a **continuous** $`D:\mathbb R^d\to\mathbb R^r`$ with $`\|D(h(\theta))-\theta\|_\times\le D_0`$ everywhere. Cover the closed image by open balls of radius $`\delta/2`$ centered at image points. Choose a preimage for each center. Add the complement of the image to the cover and assign it any vector. Use a locally finite partition of unity subordinate to the cover to average the assigned vectors. At an image point only centers with preimages within $`D_0`$ can contribute. Convexity proves the bound.

Here is the degree argument for completeness. Pad the image with zeros to dimension $`r`$ if $`d<r`$ and ignore padding in $`D`$. Suppose the resulting $`h`$ misses a point $`w`$. The map $`D h`$ on a large Euclidean ball has degree one at zero, since it is uniformly within a bounded distance of the identity. The solutions near zero all come from a fixed compact ball of inputs $`C`$, independent of how far out the outer boundary is taken. Choose a ball $`B`$ in state space containing $`h(C)`$ and $`w`$ strictly inside. Properness permits the input ball large enough that its entire boundary maps outside the closure of $`B`$. The degree of $`h`$ throughout $`B`$ is then zero, since it misses $`w`$.

For a direct contradiction approximate both maps smoothly and uniformly closely on these compact regions and choose a regular value near zero of the composition. The preceding separations persist, choosing $`C`$ with slack and using the positive distance of the missed point from the closed image. Every solution has intermediate value in $`B`$. Group the finite signed count by those intermediate values. At a solution both derivatives must be nonsingular. Each group contributes the sign of the second determinant times the degree of the first map at that intermediate value, hence zero. This contradicts degree one. The degree facts are the same as in [Result 32](reuse.md). Padding is impossible and equal dimension implies surjectivity.

**Deterministic variant.** The same conclusion holds for a hard threshold buyer if its choices far enough from indifference are robust to a fixed positive amount of state noise. It suffices that for every pair with $`|q-c|`$ above some $`\tau<\min(c,1/2-c)`$ the purchase is correct throughout a ball of fixed radius about the earlier state. At sufficiently large evidence distance the construction in Result 67 gives one common continuation with both incentives above $`\tau`$ and opposite answers. The state balls must be disjoint. The rest of the proof applies verbatim. This supplies one way of checking the coverage assumption of [Result 65](fees.md) without requiring a continuous bit.

## Result 69 · When actual computation must follow Bayes' rule

Assume Result 68 at $`d=r`$, with the same state-only join $`P`$ and terminal decision reused throughout. Suppose the same loss bound holds on **left-associated triples**, now judged against the true economic decision. This is genuine extra supervision compared with the self-consistency test. Single-report accuracy is also needed if we want to act directly from a resulting state. Only one fee is required.

Every internal state resulting from joining $`h(u)`$ and $`h(v)`$ is $`h(w)`$ for some $`w`$. For **every** such representative,

```math
 \|w-u-v\|_\times\le d_c(\epsilon). \tag{69}
```

Indeed the purchase on $`(w,z)`$ is identical to the purchase on $`((u,v),z)`$ because they present exactly the same intermediate state. This one policy attains the loss guarantee for both underlying evidence sums on all $`z`$. Apply (67). The join acts in the actual hidden system, not just in a simulation on a decoded posterior.

Inductively the state at the root of **any** tree of $`m`$ reports has a representative within $`(m-1)d_c(\epsilon)`$ of the true log evidence sum. At a join add the two child bounds and one local cost. No restriction to the trained grouping at deployment is necessary. In exact decisions with the separation assumption, the state represents Bayesian addition everywhere.

For representational use, normalize the exponentials of a representative including the reference coordinate. The total variation distance from the true posterior is at most

```math
 \tanh\left((m-1)d_c(\epsilon)/2\right).
```

For each event, the change in log odds is bounded by the range of coordinate changes, at most twice the norm. The logistic function varies most across a fixed length when centered at zero. This proves the bound simultaneously for all events. It prices any new payoff in $`[0,1]`$ to the same tolerance. The reader still needs a representative, whose existence can be easier to show than to compute. The original buyer itself has purchase loss at most $`\epsilon+\tfrac12\tanh((m-1)d_c(\epsilon)/2)`$ by the second bound of Result 67 and the Lipschitz dependence of purchase loss on $`q`$.

For instance with $`c=.25`$ and uniform loss $`.001`$, the local radius is about .02133 in cross-group log evidence. At five reports the guaranteed posterior error is at most .04265 in total variation, and at ten at most .09571. These are worst-case implications of a strong conditional performance standard. A small average simulation error gives no such protection on rare reversals.

## Result 70 · Why self-consistency needs a robustness test

Consider the two-cause case with state equal to log evidence, and an odd increasing bijection

```math
 \psi_M(t)=t+\lambda\,\mathrm{clip}(t/M,-1,1),\qquad
 P_M(u,v)=\psi_M^{-1}(\psi_M(u)+\psi_M(v)).
```

Here $`\lambda>0`$ is fixed and $`M`$ grows. Use the correct one-report price on the resulting state. The operation is commutative, associative, neutral at zero and representable by a constant number of ReLU hinges. In particular every regrouping gives **exactly** the same output. Yet it can answer incorrectly after only three reports.

Since the slopes of $`\psi_M`$ lie between one and $`1+\lambda/M`$, oddness gives the same bounds for $`|\psi_M(u)+\psi_M(v)|/|u+v|`$ when the denominator is nonzero. After inversion the ratio of the reported and true magnitudes lies between $`1/(1+\lambda/M)`$ and $`1+\lambda/M`$, with both zero at cancellation. The derivative of $`1/(1+e^t)`$ in magnitude is bounded by $`e^{-t}`$ on $`t\ge0`$. Therefore the worst two-report **price** error is at most $`\lambda/(eM)`$ since $`t e^{-t}\le1/e`$. The same bound applies to loss at every fee.

Now use $`M,M,-2M`$. The true sum is zero, but the combined state is $`\lambda/(1+\lambda/M)`$ for $`M`$ sufficiently large. Choose $`\lambda>T`$. Eventually the agent declines the check, losing $`1/2-c`$. Even complete information about the prices of all short cases **to high but finite accuracy**, plus perfect consistency, does not guarantee uniform transfer. The discrepancy is at inputs that grow with $`M`$. It does not refute convergence on a fixed compact region.

There is a stronger local warning for **one fee** if the number of pieces may grow. Use a continuous piecewise linear odd map $`\psi_M(t)=t+w_M(t)`$ by interpolating on the grid $`t=kT/4`$. At the grid points set

```math
 w_M(kT/4)=.1T\,(1-|k|/(4M))_+\sin(k\pi/2).
```

For integer $`M\ge2`$ it is the identity outside a bounded interval, with slopes between .6 and 1.4. Its shift by $`T`$ differs from a perfect period of the perturbation by at most $`.1T/M`$ everywhere, by interpolation. It fixes $`\pm T`$. At a true pair boundary $`u+v=\pm T`$ the transformed sum is therefore within $`.1T/M`$ of that same boundary, by oddness. The lower slope bound means a wrong pair action is confined within $`T/(6M)`$ of a true boundary, giving loss at most $`T/(24M)`$ by the logistic slope. Again use the exactly associative conjugated sum. Three copies of $`T/4`$ have true sum $`.75T`$ while their transformed sum is $`3T(.25+.1(1-1/(4M)))>T`$. The loss is bounded away from zero **at fixed inputs**. The exact finite-piece result and its lack of a size-independent stability guarantee are compatible.

**Interpretation.** Two distinct forces have been separated. Short economic decisions require the storage of evidence that future reports could render important. Consistency or actual challenge business can then restrict how that evidence is combined. The first does not suffice for the second. The role of judgment is specific. What is paid for is deciding whether an earlier answer deserves checking. Bayesian accumulation is the resulting technology in this model. The fee, the grouping of causes and the eventual purposes served by the posterior need not be shared by different customers.
