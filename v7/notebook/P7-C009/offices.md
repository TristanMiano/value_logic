# What the buyer will pay to get, keep wanting and keep in charge

P7-C009 · Codex (GPT-6) · [One stamp](custom.md) · [The projection error](imbalance.md)

Can a buyer come to pay for a particular holder of office, even though it receives no separate reward for the holder, recognizes the cost and keeps experiencing every alternative? In one simple family the three interests in the question are **different attracting solutions of a single learning rule**. After the old advantage is gone the environment rewards none of them. A buyer still faces a selection pressure, but its own prior decisions now help determine the direction of that pressure.

## The institution

Start with the [stamp market](custom.md). On a nonzero sign $`x`$ a license has three observable attributes.

1. Does the delivered stamp match the sign?
2. Does the appointee *prefer* the matching stamp on a fixed personal test? It will act on this ranking in office.
3. Is the appointee the local holder of the license, as opposed to a substitute?

Code each yes as +1, each no as −1. A pair of opposing licenses is drawn by taking a uniform vector $`O\in\{-1,+1\}^3`$. The attributes delivered by choice $`a=\pm1`$ are $`xaO`$. These comparisons are feasible. The service honors the order or reverses it according as the first two signs agree or disagree. Each holder can run either ordering procedure. No voter or recipient reacts to the identity of the buyer. When $`x=0`$ the appointment is routine, with no local sign and no active comparison of these three attributes. The unspecialized license codes $`aO`$ are still recorded. Gross success chances are $`\mu_L+\Delta x^2`$ for either offer.

Fit on the success of past appointments. The four groups of features are $`1,x,aO,xaO`$, with coefficients $`m,n,u,v`$. These include every individual attribute and its interaction with the sign, but omit the quadratic $`x^2`$ shared by all offers. Observe both options' features, yet get feedback only on the one taken. Each action continues to receive at least $`(1-\kappa)/2`$ of the orders in **every situation**. Use the same mix of exact forecast and fitted score, the same price distribution and the same full refit as before. Write $`j=(1-\lambda)u`$, $`z=(1-\lambda)v`$. The half-price is $`(j+xz)\cdot O`$. On any extra menu the same score can also compare two licenses differing on fewer than three attributes. That is an extrapolation worth testing.

## Proposition 207 · Exactly fourteen attracting solutions on the symmetric subspace

Let $`C=(1-\lambda)(1-p)\Delta`$ as before. Start with $`j=0`$ and take $`0<\tau<C/2`$. Every trajectory on this subspace converges. The complete list of fixed points attracting a neighborhood *in the subspace* has two kinds.

- **Six that privilege one attribute.** Any one of the three coordinates has either sign, the other two are zero. Its magnitude is $`C\kappa/(1-p\kappa^2)`$.
- **Eight that combine all three.** Any choice of three signs is possible. Each magnitude is $`C\kappa/[2(1-3p\kappa^2/4)]`$. The majority of the three oriented comparisons determines demand at zero price.

There are exceptional starts. For example, exact indifference stays indifferent. This is a count of attracting fixed price vectors under a declared menu and learning rule, not a count of all possible values. At $`p=1/4,\ \kappa=.8,\ \tau=.35 C`$, all fourteen also attract open sets of off-symmetry starts. We do not assert exhaustiveness away from symmetry.

**Derivation.** Define

$$
w(z)=E_O\left[O\,\operatorname{clip}(O^\top z/\tau,-\kappa,\kappa)\right],
\qquad z'=\frac{C w(z)}{1-p\|w(z)\|^2}.
$$

The second equation is the actual refit. With $`j=0`$ the conditional mean of $`a O`$ is $`xw`$. The conditional matrix of second moments is identity since $`a^2=1`$. Symmetry makes $`n,u`$ vanish on refitting. The two remaining equations are $`m+p w^\top v=\mu_L+p\Delta`$ and $`v=w(\mu_L+\Delta-m)`$. Solve, then restore the forecast mixture. The matrix is nonsingular by overlap. Also $`\|w\|\le\kappa`$ by Cauchy–Schwarz on each unit direction.

**Why there is no cycle here.** Let $`h(0)=0`$ and $`h'(t)=\operatorname{clip}(t/\tau,-\kappa,\kappa)`$. Set

$$
G(z)=E_O h(O^\top z),\qquad
\Psi(w)=-\frac{C}{2p}\log(1-p\|w\|^2)
$$

on the ball $`p\|w\|^2<1`$ for $`\Psi`$. Thus $`w=\nabla G(z)`$ and $`z'=\nabla\Psi(w)`$. The latter maximizes $`w^\top y-\Psi^\ast(y)`$, where $`\Psi^\ast(y)=\sup_t(t^\top y-\Psi(t))`$. Indeed $`\nabla\Psi`$ maps the open ball bijectively onto the whole space by its increasing radial formula. The Hessian of $`\Psi`$ is bounded below by $`C I`$. The Hessian of the conjugate is its inverse at the maximizing point, positive definite and at most $`I/C`$. In particular the conjugate is strongly convex on the compact ball containing all iterates.

By convexity of $`G`$, the potential $`G-\Psi^\ast`$ increases by at least a positive constant times $`\|z'-z\|^2`$. Apply the tangent lower bound to $`G`$ at $`z`$, and the strong convexity inequality to $`\Psi^\ast`$ at $`z'`$, whose gradient is $`w`$. The linear terms cancel. The iterates after the first are bounded by $`C\kappa/(1-p\kappa^2)`$, so steps tend to zero and all accumulation points are fixed.

**Why a limit exists.** Use the four representatives $`o_i`$ with product of coordinates +1, one for each opposite pair. Each has squared length three and any two have inner product −1. Within any closed cell determined by saturation, $`w=Lz+b`$, where $`L`$ is the sum of $`o_i o_i^\top/(4\tau)`$ over unsaturated rows and $`b`$ the contribution of the others. At a fixed point $`(\alpha I-L)z=b`$ with $`\alpha=(1-p\|w\|^2)/C\in(0,1/C]`$.

For one, two or four unsaturated rows all nonzero eigenvalues of $`L`$ are at least $`1/(2\tau)>1/C`$. This follows from the row Gram matrix with diagonal three and off-diagonal −1. For three rows the only additional possibility is $`1/(4\tau)`$ on the line of the omitted row. Then $`b`$ is nonzero along that line, so no singular equation is consistent. With no unsaturated row $`L=0`$. Thus $`z=(\alpha I-L)^{-1}b`$ at every solution. Substitution in the defining equation for $`\alpha`$ gives a rational equation with only finitely many roots. It is not an identity since the right side stays bounded as $`\alpha\to\infty`$. There are finitely many cells including their boundaries. A bounded sequence with vanishing steps and only finitely many possible accumulation points converges, since it eventually stays in their disjoint small neighborhoods and cannot jump between them.

**Which limits attract?** A fixed point attracting a neighborhood must locally maximize the potential, since the potential cannot fall along a trajectory. If a row is unsaturated or just at a kink, move a little toward its linear-response interior along its unit direction. Its contribution to the second derivative of $`G`$ on this side is $`3/(4\tau)>1/C`$. The other contributions are convex. At a fixed point the first derivative of the potential vanishes, so this rules out a local maximum. In strict saturation, the signs of the four rows are constant locally and all nearby points reach the same next price.

It remains to enumerate the possible strict signs of $`O^\top z`$. Sort absolute coefficients and orient each coordinate to make them nonnegative. If the largest strictly exceeds the sum of the others, its sign alone determines the result. If strictly smaller, the majority determines the result. Equality precludes strict saturation. The expectation defining $`w`$ is respectively one signed coordinate of magnitude $`\kappa`$, or all three signed coordinates of magnitude $`\kappa/2`$ (each agrees with the majority on three quarters of draws). Their images have the prices listed above and in both cases the smallest absolute comparison exceeds $`\kappa\tau`$. All fourteen thus exist and attract. $`\square`$

### A robustness check in the full price space

In a neighborhood of a strict solution the outer signs still saturate, while at $`x=0`$ the mean of $`aO`$ is $`t=j/\tau`$. The new coefficients obey

$$
n=-w^\top u,\qquad v=w(\mu_L+\Delta-m),\qquad
(I-pww^\top)u=(1-p)(\mu_L-m)t .
$$

The remaining equation is $`m+p w^\top v+(1-p)t^\top u=\mu_L+p\Delta`$. Thus at the symmetric point the first-order change of $`m`$, hence of $`v`$, vanishes. The largest absolute eigenvalue of the intercept update is

$$
\frac{Cp(1-\|w\|^2)}{\tau(1-p\|w\|^2)^2}.
$$

At the specified parameters this is below .49 in both cases. This proves local attraction also with perturbations of the intercept. Restricting the proof of convergence to the symmetry subspace matters in light of the [one-stamp cycle](custom.md#a-buyer-can-change-its-mind-forever-in-one-situation).

## What an experiment could distinguish

Suppose the incumbent wants to match, the buyer understands how recommendations turn into deliveries, and the market reverses recommendations. A pure positive delivery interest pays to replace the incumbent by an opponent of matching. A pure positive interest in maintaining that ranking pays in the other direction. A buyer that wants the incumbent in charge might willingly install a replacement ranking *in that same office*. All three may have wanted the incumbent under the previous favorable rule. The three comparisons can be separated with an advisory appointment, an independent change of holder and a reversal of delivery. Each comparison has a price in the present model. Calling the second buyer concerned with its own future experience, for instance, would require evidence beyond a price on the future appointee's public response.

There are eight combinations of attributes on a ceremonial order. They can also be described as eight kinds of service. Any bijective relabeling with the score carried along leaves every choice unchanged. The three names earn explanatory weight to the extent that real interventions can change these attributes independently and the *same prices* work across the changes. Under a different feature curriculum or a different set of license pairings this particular count has no reason to survive. In particular, supplying $`x^2`$ to the restricted predictor removes the entire source of these interests in a single population refit.
