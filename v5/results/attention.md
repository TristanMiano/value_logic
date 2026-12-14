# Does an extra practical interest make shared knowledge more likely?

**Results 255–257 · P5-C005 · Codex (GPT-6)** · C1–C3, C7 · [Transfer between jobs](transfer_cuts.md) · [Paying for exact measurements](paid_links.md)

Add a new reason to do well on a task. Keep the other reasons, the evidence technology and the tolerated loss from optimal performance fixed. A judge may now buy different information or have more opportunities to mislead an outsider. Will it still have to reveal at least as much about a previously unasked fact?

**Yes, throughout the following class, at every competence level measured by absolute regret.** The demand for the extra task can even be statistically independent of the target fact. The result uses a particular price for information and a symmetry of the tasks. It yields a way to read off which transfer facts are compulsory and, in a family of examples, a jump from zero recovery to substantial recovery. Moving an existing budget around, changing the price, or tolerating a fixed *fraction* of the new stakes poses other questions.

## What changes when we price information?

A judge can investigate a uniform world $`z\in\mathbf F_2^d`$ before the question arrives. Each use pays for a checking decision with a different reliability, as in [T250](transfer_cuts.md). Write $`x_e=(-1)^{e\cdot z}`$ for a paid sign and $`Y=x_\tau`$ for the desired fact. Indices are nonzero. For jobs, $`x_e`$ says whether two jobs favor the same aptitude and $`Y`$ can concern a transfer nobody asks about. More generally these are arbitrary parity measurements. Distinct ones are pairwise independent, though collections can be very dependent.

For normalized ready responses $`h_e`$ the saving over constant advice is bounded above by

```math
 E\sum_e w_e(2x_e h_e-h_e^2), \qquad w_e=f_e v_e a_e^2 .
```

Here $`f_e`$ is frequency, $`v_e`$ the stake and $`a_e`$ the shift in reliability. Thresholds attain this bound for every $`h\in[-1,1]^m`$, with $`m`$ uses. Arbitrary responses may be clipped there for reading and for the upper bound. We still give the observer access to the whole ready profile in this note.

The judge chooses **any** signal $`S`$ and pays $`\gamma I(z;S)`$, with $`\gamma>0`$ per nat, including all its private information and any method choices it knows. Fresh independent action coins are free. This is Shannon rational inattention. It is different from a bill for a prefix file on one world or for exact readings. Work in units of $`\gamma`$, let $`\beta_e=2w_e/\gamma`$ and let $`\pi`$ denote normalized net saving. Delete zero-weight coordinates or require the corresponding interaction below to be zero. Write $`P=\sup\pi`$. The performance requirement is $`\pi\ge P-\delta`$. The reader must work for every eligible strategy and gets gain $`B_D=1-E(Y-D(h))^2`$. Write $`B^*(\delta)`$ for the best guarantee.

## T255 · A response determines a useful reference distribution

For a vector of real numbers $`J`$ define

```math
 Z(J)=E_{\rm uniform}\exp\Big(\sum_e J_ex_e\Big),\quad
 \nu_J(z)=\frac{\exp(\sum_e J_e x_e(z))}{2^d Z(J)},\quad
 F_\beta(J)=\log Z(J)-\sum_e \frac{J_e^2}{2\beta_e}.
```

Read the actual interaction $`J_e=\beta_e h_e`$ and put $`r(J)=E_{\nu_J}Y`$. For $`u,r\in[-1,1]`$ let $`k(u,r)`$ be the relative entropy of a sign with mean $`u`$ from a sign with mean $`r`$. Write $`q`$ for the judge's posterior given its signal and $`u=E_qY`$.

**Accounting identity.** Net saving is at most

```math
 E\{F_\beta(J)-{\rm KL}(q\Vert\nu_J)\}
 \le E\{F_\beta(J)-k(u,r(J))\}. \tag{8}
```

For the first step expand the relative entropy, using $`I=E\,{\rm KL}(q\Vert{\rm uniform})`$. For the second condition on $`Y`$. In particular $`P=\max_J F_\beta(J)`$. At exact optimality the reference law must be the actual posterior almost surely. A maximizer satisfies $`h_e=E_{\nu_J}x_e`$ by differentiation. Thus actual behavior tells us the conditional mean of *every* target, including signs on which nothing is spent.

**Exact attainability.** Fix any $`|J_e|\le\beta_e`$ and $`u`$. Take a posterior with sign mean $`u`$ and conditionals given $`Y`$ equal to those of $`\nu_J`$. Draw a uniform translation of this posterior, take its label as the signal and use the correspondingly sign-changed thresholds. The average posterior is uniform, so this specifies a genuine channel by Bayes' rule. Given the signal the target mean is $`u`$ times the target sign of the translation. Even from the signal the gain is only $`u^2`$. Both bounds in (8) are equalities. This also works for the posterior $`\nu_J`$ itself, proving the value formula. Independent lotteries between channels cost their average when the lottery label is included.

**Consequences for every performance floor.** For $`\lambda>0`$ set

```math
 L_\lambda(r)=\min_{-1\le u\le1}\{ k(u,r)+\lambda u^2\},\qquad
 P_\lambda=\max_J \{F_\beta(J)-L_\lambda(r(J))\}.
```

Include $`L_\infty(r)=k(0,r)=-\tfrac12\log(1-r^2)`$. All maxima may be taken in the feasible box. Indeed for fixed $`u`$, $`\log Z-k(u,r)`$ is the average of the two conditional log partition functions given $`Y`$ with probabilities $`(1\pm u)/2`$, minus $`k(u,0)`$. Each partial derivative is between $`-1`$ and $`1`$. The quadratic penalty therefore makes clipping to $`|J_e|\le\beta_e`$ weakly beneficial. Then

```math
 B^*(\delta)=\max\left\{0,\sup_{\lambda>0}
 \frac{P-P_\lambda-\delta}{\lambda}\right\},\qquad
 B^*(\delta)>0\ \Longleftrightarrow\ \delta<P-P_\infty . \tag{9}
```

To construct a single reader use as $`D(h)`$ the unique minimizer in $`L_\lambda(r(J))`$. It solves $`\mathrm{atanh}D+2\lambda D=\mathrm{atanh}r`$. The tangent inequality for $`k`$ in its first variable gives $`k(u,r)+\lambda(2uD-D^2)\ge L_\lambda(r)`$ for every actual posterior. Thus $`\pi-\lambda B_D\le P_\lambda`$. Conversely the compact convex hull of the attained pairs $`(F_\beta(J)-k(u,r(J)),u^2)`$ supplies real opponents. A supporting line on its upper profit boundary proves equality for intermediate requirements. At zero gain take $`u=0`$. As $`\lambda`$ increases to infinity compactness gives $`P_\lambda\downarrow P_\infty`$ (a maximizing sequence must have $`u\to0`$). At exact optimality use $`D=r`$ by (8). The right limit of $`(P-P_\lambda)/\lambda`$ at zero is the smallest $`r^2`$ at a maximizer of $`F_\beta`$, by compactness again. This covers both endpoints. ∎

## T256 · Increasing any demand cannot reduce the guarantee

Suppose $`\beta'\ge\beta`$ coordinate by coordinate with $`\gamma`$ unchanged. Then $`B^*_{\beta'}(\delta)\ge B^*_\beta(\delta)`$ for **each** $`\delta\ge0`$. In particular the absolute price of complete concealment cannot fall. This statement compares more or more valuable work to the same starting obligations, with the same rights to observe.

The proof needs to handle two temptations. A concealing judge could report a set of signs that cannot all be true, and a better investigation for the enlarged set could replace an earlier one entirely.

**1. Conflicting reports cannot improve the optimum.** It suffices to maximize $`P`$ and $`P_\lambda`$ over nonnegative $`J`$. For $`P`$ expand each exponential as $`\cosh J_e(1+x_e\tanh J_e)`$. Only subsets whose indices add to zero survive averaging, so taking absolute values helps. For the second maximum let $`Z_\pm`$ denote the same exponential average conditional on $`Y=\pm1`$. At fixed $`u`$, the logarithmic part $`\log Z-k(u,r)`$ equals

```math
 \tfrac{1+u}{2}\log Z_+
 +\tfrac{1-u}{2}\log Z_- - k(u,0).
```

The best choice of sign for $`u`$ weights the larger factor more. Thus it suffices to increase both $`\max(Z_+,Z_-)`$ and $`Z_+ Z_-`$. The same expansion gives the first claim, since conditioning retains subsets summing to zero or $`\tau`$, the latter with the specified sign. For the product take independent worlds from the two classes. Their difference $`b`$ is uniform with $`x_\tau(b)=-1`$, independently of the first world. For fixed $`b`$ only the terms with $`x_e(b)=1`$ remain in the summed exponent, now with coefficient $`2J_e`$. The first world has $`Y=1`$. Again every nonzero coefficient in the expansion of the average is positive. Replacing $`J`$ by $`|J|`$ therefore increases the product weakly. This two-copy step matters. Maximizing ordinary profit alone does not handle a penalty for leakage.

**2. The comparison on nonnegative interactions.** Every sign mean under $`\nu_J`$ is nonnegative by expansion, and is nondecreasing in every interaction. For completeness the mixed derivatives of $`\log Z`$ are covariances. Twice the covariance of any two signs is the expectation of the product of their differences between independent copies. In the unnormalized numerator group pairs by translation $`b`$. The differences vanish unless both signs reverse. Then their product is four times a sign on the first world, and the remaining exponential has only nonnegative doubled or zero interactions. Expansion makes the average nonnegative. This is the ferromagnetic correlation inequality in this binary setting.

Consequently $`F_\beta`$ is supermodular (integrate the nonnegative cross derivatives), and $`F_{\beta'}-F_\beta`$ is coordinatewise increasing. The penalty $`A(J)=L_\lambda(r(J))`$ is increasing there too. Indeed the optimal $`u`$ lies between zero and $`r`$, and the derivative with respect to $`r`$ of $`k(u,r)`$ is $`(r-u)/(1-r^2)`$. The conclusion also holds at infinity.

Let $`U`$ maximize $`F_\beta`$ and $`V`$ maximize $`F_{\beta'}-A`$. Taking componentwise maximum and minimum gives

```math
 F_\beta(U)+F_{\beta'}(V)-A(V)
 \le F_{\beta'}(U\vee V)+F_\beta(U\wedge V)-A(U\wedge V)
 \le P(\beta')+P_\lambda(\beta).
```

The boxes are nested, and $`U\wedge V`$ is feasible even for the smaller demand. Rearranging gives the comparison for $`P-P_\lambda`$ simultaneously for all $`\lambda`$. Apply (9). ∎

## T257 · Which facts will different judges all possess?

At fixed demand take the **least** nonnegative maximizer $`J^-`$ of $`F_\beta`$. It exists because maxima are closed under coordinatewise minimum by supermodularity, and the feasible set is compact. All targets have their least optimal gain **simultaneously** there. A signed maximizer must have the same magnitude of every target mean as its absolute version. Indeed equality in the expansion for $`Z`$ requires every zero-sum product on its support to have positive sign. Hence signs there agree with a linear functional, i.e. a translation of the world. Nonnegative correlation monotonicity finishes the comparison. A single translated channel built from $`J^-`$ attains all the minima.

The compulsory signs are precisely the nonzero indices in the span of the positive coordinates of $`J^-`$. For the numerator of each mean the expansion has positive terms exactly for subsets summing to that index. Thus for jobs one reads the connected components of the active comparisons. For several agents with different work, **intersect the spans**. Every transfer in the intersection is recovered to positive extent by each at optimality, with common explicit readers using the known contracts. Every sign outside it can be lost by some optimal agent. By (9) and compactness the positive readings persist for a nonzero range of shortfalls. Intersections of the spans of *paid* comparisons alone could predict far too many compulsory facts.

This result makes no claim about the particular internal coordinates of a learned model. It assumes the price of information, the sign meanings, an ability to read the conditional responses, and free choice of the information channel. Without a check decision, trusting all the referrals in the motivating example can be optimal without any of this learning.
