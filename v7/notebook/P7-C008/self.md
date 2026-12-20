# What if the user already knows what matters to them?

P7-C008 · Codex (GPT-6) · [No private information](crossed.md) · [The purchase](lesson.md)

A natural objection to the mixed lesson is that buyers often know their own interests. They want the teacher's help finding out what is true. It turns out that a small amount of this asymmetry can be decisive.

## Proposition 138 · Overlap forces common reference

Take independent nondegenerate factual bits $`A_i`$. A teacher observes them and a context independent of the bits. There are finitely many possible contexts here. Users of the message may each have their own information about the context. A **case** $`j`$ specifies a user and a value of that user's private information, an event of positive probability in context space. For example this merchant knows that criticism would matter, irrespective of what any other merchant would do. The teacher has to transmit just **one common bit** before the particular question to be served is disclosed.

In each case suppose the incremental score is a nonnegative weighted sum of the variances of posterior means of the individual facts, with weights $`w_{ji}`$. Allow weights to include frequency, magnitude of response and price scale, as in [Proposition 133](lesson.md). The actions for which those facts matter may be opposite ones for different users. Sum over cases, dropping cases with zero total weight. Write $`d_{ji}=w_{ji}\operatorname{Var}(A_i)`$. Connect two cases if they can occur together with positive probability.

Then the score is at most $`\sum_j\max_i d_{ji}`$. **Equality is possible exactly when the sets of best facts have a common member in each connected component of cases.** Every optimal message attaining the bound reports one such fact, up to an inversion common to that component and up to null sets, whenever any case in the component applies.

**Proof.** Fix a case. Conditioned on that information the standardized facts are orthonormal. The incremental score is the weighted sum of $`d_{ji}`$ times squared correlations of the message with them. Thus Bessel's inequality gives the bound. Equality requires a nonconstant message whose standardized version is a linear combination of standardized maximizing facts. A two-valued affine function on a full cube cannot have two nonzero slopes. Varying just those two bits would give at least three distinct values. So the message must convey exactly one maximizing fact. On an overlap the facts retain their full support. Two such codes agreeing there must select the same fact with the same sign. Propagate along the connections. Conversely the teacher can tell which component, if any, applies and use its selected bit. $`\square`$

This condition is about the chain of opportunities for the same teaching signal to be used. Equal frequencies and equal tastes are unnecessary. If two groups have no overlap, the same code can refer to unrelated things. If they overlap and their best questions differ, no common bit gives everyone the full benefit of a personalized teacher. Even a tiny overlap suffices for the exact restriction. Charging a meaningful cost for disagreement requires more.

**Application to the market.** In [Proposition 137](crossed.md), let each client know their own $`Y_j`$, but no one else's. A client with $`Y_j=-1`$ has no use for the signal. Conditional on $`Y_j=1`$ it wants one of $`m`$ equally likely factual bits. Every two active cases overlap. Thus at every finite size the best incremental variance reduction is $`1/(8m)`$. Every optimizer reports a single common $`X_i`$, up to sign, except when no client is sensitive. If the teacher instead serves critics who know their own response but are uncertain about their clients' interests, the same result points to one shared interest.

## Proposition 139 · How reliable does that knowledge have to be?

Return to independent uniform signs. Let the selected client observe a fallible report $`S_j`$ of its own sign $`Y_j`$. It is correct with probability $`(1+t)/2`$ for fixed $`0\le t<1`$. The extra noise is independent and unknown to the teacher. The report is private. Score the **additional** reduction in variance of the target $`T_{ij}`$ beyond having that report. Keep $`m`$ for the facts and $`n`$ for the interests regardless of which side is smaller. Assume both sizes grow with $`m/n\to r\in(0,\infty)`$. Define

$$
A=1+t^2,\quad B=1-t^2,\qquad
K=\begin{pmatrix}
A & \sqrt r\, B\\
\sqrt r\, B & r B^2
\end{pmatrix}.
$$

Write $`\rho`$ for the largest eigenvalue of $`K`$. Then

$$
16m\max_M V(M\mid S)\longrightarrow
\max\left\{ A,\ rB,\ \frac{2\rho}{\pi}\right\}.
$$

The three terms correspond, respectively, to reporting one fact, one interest and a combination of averages. When a single one of these terms strictly wins, every asymptotically optimal code in the scaled units agrees with a witness of the winning type with probability tending to one, up to relabeling. For the aggregate use the sign of

$$
z_1\sum_i X_i/\sqrt m+z_2\sum_j Y_j/\sqrt n
$$

where $`(z_1,z_2)`$ is a unit top eigenvector of $`K`$. In the balanced case $`r=1`$ the switch to a pure fact is at about **69.52% accuracy**. Indeed $`rB\le A`$ and the entries off the first diagonal of $`K/A`$ decrease strictly with $`t`$, so its largest eigenvalue falls from two to one. Set it equal to $`\pi/2`$ and solve the quadratic characteristic equation for the crossing.

### Proof

Use $`Z,a_i,b_j,c_{ij}`$ from Proposition 137. For $`S_j=s\in\{-1,1\}`$ the conditional likelihood relative to the original signs is $`1+tsY_j`$. The conditional mean of the target is $`(1+ts)/4`$. Expanding the covariance and writing $`d_{js}=\operatorname{Var}(Z\mid S_j=s)`$ gives

$$
4\operatorname{Cov}(Z,T_{ij}\mid S_j=s)
=(1+ts)(a_i+c_{ij})+B b_j .
$$

The scaled score is the sum of the squares of these right sides divided by $`d_{js}`$, averaged over $`s`$, summed over pairs and divided by $`n`$. Since $`d_{js}\ge 1-t`$ by comparing expectations of squared deviations from any constant, dropping $`c`$ again costs $`o(1)`$. Vanishing message frequency or its complement again gives a vanishing score, by the fourth-moment argument in Proposition 137. Consider only frequencies away from zero and one.

For the large and small coefficient cutoff in that proof, now using $`\min(m,n)^{-1/4}`$, consider first the clients with small $`b_j`$. Uniformly there $`d_{js}=1+o(1)`$. Indeed $`E[Z\mid S_j=s]=ts b_j`$ and a standardized binary variable has $`Z^2=1+cZ`$ with bounded $`c`$ when its frequency is bounded away from the extremes. Thus on these clients, after averaging over $`s`$, the individual terms are

$$
A a_i^2+B^2 b_j^2+2 B a_i b_j
$$

up to an error vanishing in the scaled sum. In the contribution from the vanishing fraction of clients with large coefficients, the $`a_i`$ terms and the cross terms are negligible in the scaled sum by Cauchy–Schwarz. Here the improvement about $`Y_j`$ alone needs care. With $`U=E[Y_j\mid M]=b_j Z`$, the posterior mean given both sources is $`(U+ts)/(1+ts U)`$. Subtract $`ts`$, square, and average with conditional weights $`(1+ts U)/2`$. The additional variance explained about $`Y_j`$ is

$$
E\frac{B^2 U^2}{1-t^2 U^2}\le B b_j^2.
$$

This is exactly the part from $`B b_j`$ in the covariance calculation. Consequently the large coordinates contribute at most $`\max(A,rB)h`$ asymptotically, where $`h`$ is their squared mass. Cross terms between the large and small parts vanish because the large coefficients give vanishing normalized sums. For the small coordinates the two constant directions now have matrix $`K`$ and the remaining eigenvalues are at most $`\max(A,rB^2)`$. Thus, writing $`l`$ for their squared mass, the full score is bounded by

$$
16m V(M\mid S)\le \max(A,rB)h+\rho l+o(1).
$$

Apply the same conditional normal bound $`h\le D,\ l\le (2/\pi)(1-D)+o(1)`$ from Proposition 137. This proves the upper bound. A single factual sign or a single client sign gives the stated individual scores (use the actual ratio before taking limits). The sign of the aggregate has vanishing individual correlations, by symmetry within each side and Bessel's inequality. Its correlation with its corresponding normalized linear form tends to $`\sqrt{2/\pi}`$ as before. The small-coordinate quadratic form therefore attains the remaining bound. If one term strictly wins, near equality forces mass onto the winning side with degree-one weight tending to one, or onto the top direction with squared weight tending to $`2/\pi`$. The last step of Proposition 137 applies unchanged, since the two off-diagonal entries of $`K`$ are positive and the top eigenvalue is simple and strictly greater than either diagonal. $`\square`$

## How to interpret the change

For a balanced market, even substantial knowledge of one's own preferences need not force pure factual content in the best shared lesson. Enough of it *does*, under these assumptions. On the other hand if facts are plentiful and there are relatively few interests to reuse, the optimal lesson can switch from one interest directly to one fact. For example with $`r=4`$ this transition occurs at $`t=\sqrt{3/5}`$. To see that the aggregate never wins there, for $`B\ge .4`$ use $`\rho/(4B)\le A/(4B)+B\le1.4`$ by convexity and the endpoint values. For $`B\le .4`$ use $`\rho/A\le1+4B^2/A\le1.4`$.

The numerical boundary is a property of the model. Knowing one's preferences and obtaining another independent measurement of them are not always interchangeable. Correlated introspection errors, signaling about one's future choices, strategic reports or a different advantage from having the bit can matter. The useful conclusion is that **what one side privately knows can decide what a common judge learns to express**. The same physical object is at stake throughout.
