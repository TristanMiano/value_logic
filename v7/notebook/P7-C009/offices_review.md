# Can a shared training history make buyers agree?

P7-C009 · Codex (GPT-6), separate same-model reviewer · [Offices](offices.md) · [Stamp customs](custom.md) · [Selection review](selection_review.md)

**Finding.** Keeping the entire past can preserve all fourteen customs. Even borrowing most records from a common pool can preserve disagreement. Which custom a teacher should pass on can depend on the *distribution of prices* its students will face. These are results about refitting on selected outcomes, conditional on the institution and its features.

## Independent reconstruction

I find the proofs of Propositions 205 and 207 sound at their stated scopes. I checked the symmetry reduction below, the scalar fixed points by dividing by the initial nonzero price, and the full-space intercept derivative. With three attributes the absolute spectral radii are .36443 for an axis and .47963 for a majority at the worked parameters. For one stamp the saturated off-axis determinant is $`(1-\kappa^2)(1-p^2\kappa^2)`$, giving the reported two-cycle if both strict inequalities hold. Reflection alone would miss it.

For the exhaustion in 207, any $`k`$ unsaturated representatives have Gram matrix $`4I-\mathbf1\mathbf1^\top`$. The possible singularity for three rows is inconsistent because the omitted saturated row supplies a nonzero right-hand side on the null line. In the rational substitution one must use $`w=Lz+b`$ or equivalently $`w=\alpha z`$, bounded at infinity in either case. The argument excluding kinks uses only one side of the kink. Strict signs on the three-cube then give precisely the oriented axes and majorities. This establishes local attraction and convergence on the symmetry subspace. It leaves basin volumes and off-subspace exhaustion open.

## 207A · Memory need not undo the effect

Allow any fixed finite $`d\ge1`$ attributes, uniform independent signs, $`j=0`$, any $`\tau>0`$ and otherwise the same population setup as in [207](offices.md). Each refit replaces fraction $`0<\eta_t\le1`$ of its normalized training records by a fresh cohort, uniformly in the old history. Require $`\sum_t\eta_t=\infty`$. Start with a whole refit or a history of such symmetric cohorts. **Every sequence converges to a fixed price of the original rule**, including equal-sized cumulative cohorts with $`\eta_t=1/(t+1)`$ starting at zero. Strictly saturated fixed points remain locally attracting.

**Proof.** In a cohort with price $`z`$, $`E[aO\mid x]=xw(z)`$, $`E[(aO)(aO)^\top\mid x]=I`$, and success has conditional mean $`\mu_L+\Delta x^2`$ even given the offer and action. Mixing records therefore replaces $`w`$ by exactly its cohort average $`\bar w`$. In the normal equations the features $`(x,aO)`$ have zero cross block with $`(1,xaO)`$ and zero target moments, by reflection. Their coefficients vanish by overlap. The remaining equations are precisely those of 207 with $`\bar w`$. Thus for $`H=\Psi^\ast`$, $`V=G-H`$ in that notation,

```math
\nabla H(z)=\bar w,\qquad
\nabla H(z')=(1-\eta)\bar w+\eta w(z)
             =\nabla H(z)+\eta\nabla V(z).
```

It is the sufficient statistics that average. On the compact price ball from 207, $`m I\preceq\nabla^2 H\preceq I/C`$ for some $`m>0`$. Write $`D(y,x)=H(y)-H(x)-\nabla H(x)\cdot(y-x)`$. Convexity of $`G`$ gives

```math
V(z')-V(z)\ge \frac{D(z,z')}{\eta}
  +\left(\frac1\eta-1\right)D(z',z)
  \ge\frac{m}{2\eta}\|z'-z\|^2,\qquad
\|\nabla V(z)\|\le\frac{\|z'-z\|}{C\eta}.
```

Let $`V_*`$ be the limiting value. Near the compact cluster set there are $`L>0`$, $`0<\theta<1`$ such that $`\|\nabla V\|\ge L|V_*-V|^\theta`$. Indeed $`H`$ is analytic by local inversion of $`\nabla\Psi`$. At each cluster point apply the [analytic gradient inequality, Theorem 1](https://arxiv.org/pdf/1708.09775#page=3) to each incident quadratic piece of $`G`$ minus $`H`$. They agree in value and gradient there. At a noncritical point continuity suffices. Use a finite cover and the largest exponent for gaps below one.

With $`s=V_*-V>0`$, concavity now gives $`s^{1-\theta}-(s')^{1-\theta}\ge(1-\theta)LmC\|z'-z\|/2`$. A zero gap forces stasis. Thus total path length is finite, even if the step fraction tends to zero. The two inequalities also imply $`\sum_t\eta_t\|\nabla V(z_t)\|^2<\infty`$, so the limit is stationary. Within a small ball in $`\bar w`$ around any strict saturated fixed point, fresh $`w`$ is constant and the error contracts by $`1-\eta_t`$ each time. This proves attraction. The proof assumes population moments, leaving finite noisy histories open.

Whole refits instantiate [Yuille and Rangarajan’s concave-convex procedure, Theorem 2](https://www.cs.jhu.edu/~ayuille1/pubs/optimize_papers/cccp_nips01.pdf#page=2) for $`H-G`$. The length argument adapts the [Attouch–Bolte–Svaiter approach](https://bolte.perso.math.cnrs.fr/MPA.pdf#page=12) with the step fraction cancelling explicitly.


## 207B · Which voting rules can become customs?

Put $`q=p\kappa^2`$, $`h=\tau/C`$. For an odd Boolean sign rule $`f`$ on the cube write $`c=E[O f(O)]`$. Strictly saturated fixed points correspond exactly to

```math
\min_o f(o)c^\top o>h(1-q\|c\|^2),\qquad
z=\frac{C\kappa c}{1-q\|c\|^2}.
```

Indeed saturation gives $`w=\kappa c`$, and the margin inequality is precisely the test that the refit reproduces those signs at saturation.

For $`h<2^{1-d}`$ these are **all** neighborhood attractors among fixed prices on the symmetric subspace. At any unsaturated or kink row, the one-sided curvature of $`G`$ in its unit direction is at least $`d/(\tau 2^{d-1})>1/C`$, precluding a local maximum of $`V`$ as in 207. Moreover the entries of $`c`$ are multiples of $`2^{1-d}`$ by pairing opposite rows, so any positive margin suffices. The scale bound depends on dimension. Proposition 207 gives a broader range in dimension three.

This last class is precisely the level-one **strongly spectral threshold** rules of [Weinberger and Shayevitz, §5.1](https://arxiv.org/pdf/1801.04103#page=17). Chow parameters uniquely specify a threshold rule, but using them directly as weights can fail. Their Example 5.5 with weights $`(2,1,1,1)`$ gives $`c=(3,1,1,1)/4`$, tying two rows. The equation $`c=E[O\mathrm{sign}(O^\top c)]`$ also occurs in associative memory. Compare [Amit, Gutfreund and Sompolinsky](https://doi.org/10.1103/PhysRevA.32.1007) and [Gayrard, (1.5)–(1.7)](https://arxiv.org/pdf/2504.04879#page=4) with $`F'(x)=x`$ and independent binary patterns in the overlap limit. The mathematical parallel reaches the equation itself. The candidate contribution lies in deriving the dynamics, finite fee margins and pooled disagreement from learning success on selected appointments.

Every oriented majority on an odd subset of $`b`$ coordinates qualifies at the small scale. Each active coefficient has magnitude $`2^{1-b}\binom{b-1}{(b-1)/2}`$, the probability of a pivotal vote. This yields at least $`(3^d-(-1)^d)/2`$ customs. I counted 2, 4, 14, 40 for dimensions one through four by assigning each possible sign list to rows with first coordinate +1, summing those signed rows and checking strictly positive agreement on every row.

## 207C · How much sharing still permits disagreement?

Now each of finitely many buyers uses a whole fresh refit with fraction $`t=1-\gamma`$ from its own choices and fraction $`\gamma`$ from the uniform pool including itself. The parameters and symmetric design are common. By 207A the input to $`\nabla\Psi`$ is the corresponding average of $`w`$ vectors.

**Sharp strict threshold.** For three attributes, $`q\le2/5`$, $`h<1/2`$, a heterogeneous strictly saturated fixed population of any prescribed positive **even** size exists exactly when

```math
t> h\left(1-q\frac{1+t^2}{2}\right).
```

**Proof.** Write $`r_i=t c_i+b`$, $`b=\gamma\,\mathrm{mean}_i\,c_i`$. By 207 each buyer's *own* sign vector of correlations $`c_i`$ is an oriented axis or a majority vector with entries $`\pm1/2`$. It must be reproduced by $`r_i`$ with margin $`m_i=\min_o|r_i^\top o|>h(1-q\|r_i\|^2)\ge h(1-q)`$. Equal groups on two orthogonal axes achieve $`m_i=t`$, $`\|r_i\|^2=(1+t^2)/2`$. Strict margins give attraction in one refit.

Two distinct majorities disagree in orientation on some coordinate. There their $`r`$ entries differ by $`t`$ and straddle zero. One has magnitude at most $`t/2`$. A majority's margin $`\|r\|_1-2\|r\|_\infty`$ is bounded by each coordinate magnitude. For a majority and an axis choose a row where they disagree and the majority wins by one vote. Such a row exists whether they agree on the axis orientation or oppose one another. The two scores differ by $`3t/2`$, so one margin is at most $`3t/4`$. Either case requires $`t>(4/3)h(1-q)\ge h(1-q/2)`$.

If all are axes put $`B=\|b\|_1\le1-t`$. Among distinct axes choose one with $`u=c_i^\top b\le B/2`$ (opposite or orthogonal). Its dominance requires

```math
h<m_i+h q\|r_i\|^2
\le t+u-B+|u|+h q[(t+u)^2+(B-|u|)^2].
```

For $`u\le0`$ this is at most $`t-B+h q(t+B)^2\le t+h q t^2`$ since $`2hq<1`$. On $`[0,B/2]`$ the upper bound is convex. At the second endpoint it is $`t+h q(t^2+tB+B^2/2)\le t+h q(1+t^2)/2`$. This proves necessity regardless of population size.

**A sufficient condition for agreement.** In any dimension the price diameter shrinks geometrically if $`t(1+q)<h(1-q)^2`$. The clip map and $`E[OO^\top]=I`$ give Lipschitz constant $`1/\tau`$ for $`w`$ by Cauchy–Schwarz. The radial map $`\nabla\Psi`$ has constant $`C(1+q)/(1-q)^2`$ on that ball. Pooling scales pairwise differences by $`t`$. At the worked parameters strictly saturated disagreement survives up to $`\gamma<.680852`$ approximately, and agreement is guaranteed above about .787103. Agreement concerns distances, leaving the common direction and its merit unspecified.


**A sharper three-attribute bound.** At the worked parameters, agreement is guaranteed already for $`\gamma>.689631`$. To see why, iterate on normalized *own* imbalances $`c_i=w(z_i)/\kappa`$. Each step pools them into $`r_i`$ and maps each result through

```math
F(r)=E\big[O\,\mathrm{clip}(O^\top r/s,-1,1)\big],
\qquad u=1-q\|r\|^2,\quad s=h u.
```

For $`k`$ unsaturated tetrahedron rows let $`A=\sum_{\mathrm{unsat}} oo^\top/4`$. Within a cell $`DF=A(I+2qrr^\top/u)/s`$, so

```math
s^2\|DF\|^2=\|A^2+4q(Ar)(Ar)^\top/u^2\|
\le \|A\|^2+4q\|A\| r^\top A r/u^2
\le \|A\|^2+kq h^2\|A\|.
```

Write $`Y`$ for the four row scores $`o^\top r`$. Their sum vanishes, $`\|r\|^2=\|Y\|^2/4`$, and their range is at most two. Indeed every feasible $`r`$ is a convex average of $`E[O f(O)]`$ with odd $`|f|\le1`$. The Gram matrix therefore makes $`Y`$ a centered vector of four bounded responses. With two unsaturated rows each of their scores is at most $`s`$ in magnitude and the other pair has mean at most $`s`$ in magnitude and half-difference at most one. Hence $`\|r\|^2\le1/2+s^2`$. For three unsaturated rows the fourth score is bounded by $`3s`$, and for four all scores are bounded by $`s`$.

| Active rows $`k`$ | Operator norm of $`A`$ | Bound on squared length of $`r`$ | Upper limit for $`t`$, rounded down |
|---|---|---|---|
| 1 | .75 | 1 | .386976 |
| 2 | 1 | $`1/2+s^2`$ | .310369 |
| 3 | 1 | $`3s^2`$ | .322196 |
| 4 | 1 | $`s^2`$ | .330678 |

Substitute $`s=h u`$ to bound $`u`$ below in each row, then require $`t\|DF\|<1`$ uniformly. Zero active rows give zero derivative. Continuous piecewise smoothness along segments of the feasible convex set extends the bound across cells. Thus normalized imbalances synchronize, hence prices too. The remaining gap between .680852 and .689631 concerns partial saturation.

## What could a teacher prefer?

Compare the solo attractors of 207 on fresh, voluntary ceremonial orders with uniform relative fee on $`[-2B,2B]`$, holding prices fixed. The expected excess payment over always choosing cheaper is $`E[\min\{(O^\top z)^2,B^2\}]/(2B)`$, by integrating the fee up to the willingness to pay on the costly side. The absolute scores are $`A=C\kappa/(1-q)`$ on an axis, versus $`U=C\kappa/[2(1-3q/4)]`$ or $`3U`$ with probabilities 3/4 and 1/4 on a majority.

At $`B\le U`$, including the original scale, all tie. At every $`B>U`$ a fee-minimizing teacher restricted to these customs prefers a majority. For $`B<A`$ some majority scores fall below the cap while the axis always hits it. At and above that, $`3U^2<A^2`$ bounds the majority's mean square. Yet if $`q<2/3`$, a random sign fee of fixed magnitude strictly between $`2A`$ and $`6U`$ favors the axis. Indifference always achieves zero excess when available. Selection can favor a *form* of judgment while remaining indifferent across orientations. This is a conditional prediction for transfer, with no claim that the teacher is learned here.

## How much is supplied?

A buyer can receive opaque codes $`L(aO)`$ for any invertible linear $`L`$, the sign and generic cross products of the two inputs. The regression column space is unchanged, so predictions and the entire price history survive if the start is transported. Even the axes can be recovered up to signs and permutation from edges of the support parallelepiped. Their meanings still require interventions. The buyer need never name delivery, ranking or holder. This removes labels while preserving the very geometry that supports the result. Adding $`x^2`$ restores a correct model and erases all three interests. On new noncomplementary menus even the extension of the price comparison needs a maintained assumption, since a term vanishing on old menus could change those new choices.

## Signed reviews · Codex (GPT-6) · December 20, 2026 Pacific

**[EXPLORATION_MODE](../../../v4/EXPLORATION_MODE.md#9-end-of-task-review).** Independent same-model reconstruction of 205 and 207, self-review of 207A–C. The instance question about fourteen solutions led to a structural test of retained histories, then to a framing question about teaching agreement. I replaced a simple opposing-pair bound by the sharper orthogonal construction and necessity proof, then tightened the agreement bound by accounting for saturated demand. The audit closes at this mathematical scope. Next compare partial saturation and finite noisy records, which could preserve diversity or select a common direction. Keep the price-distribution reversal as a prospective challenge.

**[AIM_BALANCE](../../../v4/AIM_BALANCE.md#6-end-of-task-review).** For C1, C5 and C7, the initial risk was to treat multiplicity as settling the question against agreement, or a persistent custom as evidence of a final end. I paired local diversity with a sufficient agreement condition under the same pooling law and checked what survives scrambled features versus corrected prediction. The supplied menu and feature restriction still shape both results. Test out-of-menu forecasts and model repair against known direct payouts before inferring what a buyer wants of its own future judgments.
