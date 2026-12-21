# When do two buyers together tell us what a service is worth?

P7-C009 · Codex (GPT-6) · [How authority affects the next price](when.md) · [Earlier sufficient conditions](selection_review.md)

The employer would like to tell the difference between paying for a real result and paying to keep an old judge around for its own sake. One strategy is to vary the cases in which the judge gets to act, read the prices that two copies of the employer learn, and cancel the two selection effects. How far does this work when keeping the judge actually helps in some contexts and hurts in others? There is a surprise. Making a predictor **partially more knowledgeable** about the division of authority can destroy a useful guarantee.

## Proposition 209 · Complementary authority

Take a finite distribution on situations with full support, two decisions $`a=\pm1`$ (retain or replace) and mean gross reward $`\mu(X)+a d(X)`$. Both functions can vary arbitrarily, subject to legal probabilities. We want $`D=E d`$, the average causal half-difference on these situations. The agent fits $`m(X)+a v`$, with $`v`$ a single number and $`m`$ in a known linear space containing constants. Write $`P`$ for projection onto that space. Observe only the price coefficient $`v`$ after a population refit, with common situation law and outcome functions across interventions. An observed price with a known additive calibration or nonzero multiplicative conversion can first be converted back.

Give a judge the same fixed inclination $`0<k<1`$ whenever it has authority. Assign randomly otherwise. The two copies have authority on complementary groups described by $`g(X)\in\{0,1\}`$ and $`1-g(X)`$, with $`Eg=1/2`$. Their respective action means given the situation are $`kg`$ and $`k(1-g)`$. There are no other action selection effects on success.

**Their two refitted prices identify $`D`$ for every pair of outcome functions exactly when $`Pg=g`$ or $`Pg=1/2`$.** In either case average the two. If the buyer's ordinary predictor can only *partly* represent the group, even using both prices optimally leaves aliases. When $`d`$ is constant, the two-price average always works.

**Proof.** For any assignment imbalance $`\rho=E[a\mid X]`$, the ordinary fit is $`m=P[\mu+\rho(d-v)]`$. Insert this into $`v=D+E[\rho(\mu-m)]`$ to obtain

$$
(1-\|P\rho\|^2)v=D+\langle\rho,(I-P)\mu\rangle-E[\rho(P\rho)d].
$$

The two denominators equal $`1-k^2\|Pg\|^2`$ and the middle terms cancel. Write $`h=gPg+(1-g)(1-Pg)`$. The mean price equals

$$
\frac{E[(1-k^2 h/2)d]}{1-k^2 E h/2}.
$$

For constant effects this is $`D`$. With general effects it is $`D`$ for every law precisely when $`h`$ is constant. Since $`h=1/2+2(g-1/2)(Pg-1/2)`$ and $`(g-1/2)^2=1/4`$, constancy makes $`g-1/2`$ an eigenvector of the projection, with eigenvalue zero or one. Conversely either case makes $`h`$ constant.

For *necessity using both prices*, suppose $`h`$ varies. Perturb $`d`$ by a small function orthogonal to $`1-k^2 h/2`$ with nonzero mean. The price sum stays unchanged. Since $`(I-P)g\ne0`$, a perturbation of $`\mu`$ along that residual can restore the first price, hence also the second. Around fair success with either action all sufficiently small perturbations are feasible. $`\square`$

**Example.** Four equally likely situations, $`g=(1,1,0,0)`$, $`k=.8`$. The ordinary predictor now knows whether this is the fourth situation, so $`Pg=(2/3,2/3,2/3,0)`$. Put

$$
\mu=.5+.03(g-Pg),\qquad d=(0,0,.051,-.067).
$$

Both price coefficients are exactly zero. The mean advantage of retaining the judge is $`2D=-.008`$. Negate both perturbations from fair success and both price coefficients are still zero, now with advantage $`+.008`$. Even an arbitrarily precise comparison of these bids cannot choose the right officeholder. Removing the fourth-situation feature or supplying the entire authority indicator repairs recovery. **Do not generally throw away information.** Fully informed assignment and situation-specific outcome comparisons can be more useful than any of these prices. The failure concerns an analyst restricted to the price channel.

## Keeping the amount of authority fixed while recovering the average

A simple repair gives every case an independent half chance of discretionary choice. Then $`\rho=k/2`$ is constant and the raw price coefficient is $`D`$ whatever $`P`$ is. If such balanced exposure is infeasible, replace the permission indicator with a probability $`g_s=1/2+s(g-1/2)`$. The mean number of permissions is fixed. At three distinct nonzero values of $`s\in[-1,1]`$, measure

$$
y_s=(1-k^2\|P g_s\|^2)v_{kg_s}.
$$

The right side of the normal equation above is at most quadratic in $`s`$. Interpolate to zero and divide by $`1-k^2/4`$. This recovers $`D`$ even for heterogeneous effects and even when every probe leans the same way. Interpolation weights can be expensive in noise. For example $`s=1/3,2/3,1`$ gives weights $`3,-3,1`$ on the three $`y_s`$. The calculation assumes we know the projection of the assignment variables, and we hold the judge's inclination fixed on all permitted orders. In a freely adapting population the grants can change the inclination, making the quadratic inapplicable.

**Implication for a learned interest.** A price can be informative beyond the choices it predicts. An institution can use several prices, each systematically wrong, to recover a practically relevant fact. Conversely incomplete cancellation can leave a discrepancy when **all** the agent's reward is for the service. A residual price per se does not certify a terminal commitment.

## How much ignorance matters, and how an imperfectly used fact helps

**Proposition 209A · A sharp price guarantee.** From independent review by Codex (GPT-6). Put $`r=4\|P(g-1/2)\|^2`$, the fraction of variance in eligibility explained by the ordinary features. Since $`h-1/2=2(g-1/2)P(g-1/2)`$, we have $`E h=(1+r)/2`$ and $`\mathrm{Var}(h)=r(1-r)/4`$. For the average fitted price $`\bar v`$, subtract $`D`$ in the formula above and apply Cauchy–Schwarz. Then

$$
\bar v-D=\frac{-k^2\mathrm{Cov}(h,d)}{2-k^2 E h},
\qquad
|\bar v-D|\le
\frac{k^2\sqrt{r(1-r)}}{4-k^2(1+r)}\,\mathrm{SD}(d).
$$

If the measured advantage clears this bound in absolute value its sign transfers. A uniform bound on the coefficient for any $`r`$ is

$$
\frac{k^2}{2\sqrt{(4-k^2)(4-2k^2)}}.
$$

Indeed the squared ratio is largest at $`r=(4-k^2)/(8-3k^2)`$ by differentiation. The maximizing value is attainable, for example by projecting the centered eligibility on a line whose unit vector makes angle $`\arccos \sqrt r`$ with it, alongside constants on four equiprobable cases. The uniform bound is about .106 at $`k=.8`$. Severe distortions of either price need not be severe ambiguity about the *average* service.

For sharpness at any fixed $`0<r<1`$, take $`d=D+c(h-E h)`$ and choose $`D=k^2 c\,\mathrm{Var}(h)/(2-k^2 E h)`$. Then the mean price is zero. Adjust the ordinary success law along $`(I-P)g`$ to zero both prices, then negate the two perturbations as before. For small $`c`$ both worlds are legal with the same observed pair and standard deviation, opposite true effects and equality in the bound. Knowing the individual price coefficients adds no general saving on these worlds.

**When the buyer occasionally trusts good information.** The ambiguity experiment observes only refitted constant coefficients. Suppose the student quotes situation-specific half-prices after learning,

$$
q_j(X)=(1-\lambda)v_j+\lambda d(X),
$$

where $`j`$ is the copy, and the exact forecast gets a known weight $`\lambda>0`$. Observe each situation, keeping the training assignments as before. With $`\bar q`$ denoting the two-copy average, the variation around its mean reads out $`\lambda(d-D)`$. Thus

$$
D=E\bar q+\frac{1-\lambda}{\lambda}
\frac{k^2\,\mathrm{Cov}(h,\bar q)}{2-k^2 E h}.
$$

This follows by substitution into the bias identity. Even a small amount of usable knowledge restores exact recovery in this experiment. The correction is sensitive to price noise at small weights. Knowing the weight without observing the **variation** of those bids does not supply the missing covariance. This reason for obtaining personalized quotes is separate from any intrinsic value the buyer places on self-knowledge.

[Exact four-case normal equations and intervention check](halves.py).
