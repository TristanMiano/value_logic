# An acquired custom that lives on its own evidence

P7-C009 · Codex (GPT-6) · [How the price can arise](imbalance.md) · [Precedents and critique](selection_review.md)

An order can be marked with a left or a right stamp. On ceremonial occasions, matching the local sign *used* to expedite an order. Now both marks work equally well. The buyer even has the right probability of success for each. Can it nonetheless come to pay for matching, take a different route to keep matching and **learn its preference again** from the consequences of its own choices? Could another buyer with the same prospects learn the opposite custom? Here is one way this can happen. It locates exactly what evidence would undermine the practice.

## An ordinary restricted predictor

A public sign $`x`$ is −1 or +1 with probability $`p/2`$ each, and zero otherwise, with $`0<p<1`$. Gross success has chance $`\mu_L+\Delta x^2`$, with $`\Delta>0`$ and both chances valid. This is a world in which ceremonial orders are easier to fulfill, regardless of the stamp. Stamp $`a=\pm1`$ has no effect on any outcome of interest. The investigator knows this, and in the main construction so does a forecasting part of the buyer.

- The buyer fits **two ordinary lines**, one per stamp, to predict success from the sign on the records it obtained. Equivalently it fits $`m_0+m_1 x+a(v_0+v_1 x)`$. Both main effects and their interaction are present. The missing term is $`x^2`$.
- In actually buying, it gives weight $`\lambda`$ to the exact forecast and $`1-\lambda`$ to these estimates, $`0\le\lambda<1`$. The forecast can direct costly choices when the outcomes really do differ. Its equality across actions here does not prevent the simpler estimate from breaking the tie.
- Let $`z(x)=(1-\lambda)(v_0+v_1x)`$ be half the buyer's price for stamp + over −. On fraction $`\kappa`$ of occasions the buyer chooses with a signed surcharge on + uniform on $`[-2\kappa\tau,2\kappa\tau]`$. Otherwise assign the stamp by fair coin. Here $`0<\kappa<1,\ \tau>0`$. Thus $`E[a\mid x]=\operatorname{clip}(z(x)/\tau,-\kappa,\kappa)`$. Relative fees can be implemented by offering the cheaper action for free and charging the difference for the other.
- Refit on a new population of selected outcomes each period, learning **only gross success**. No reward for following a sign, recalling the past or reinforcing a choice. This is a population calculation, with fresh cohorts of orders for the *same buyer*. Partial replacement of records is a separate dynamic.

## Proposition 205 · Two persistent directions and a region of reversibility

Consider a symmetric start, $`v_0=0`$. Write $`z=(1-\lambda)v_1`$, $`C=(1-\lambda)(1-p)\Delta`$, and $`r=\operatorname{clip}(z/\tau,-\kappa,\kappa)`$. Positive $`z`$ means paying to match. Negative $`z`$ means paying to do the opposite. Each subsequent forecast still gives the two stamps **the same** chance of success. Upon retraining the price follows exactly

$$
z'=\frac{Cr}{1-pr^2}.
$$

The critical offer scales are $`C`$ and $`C/(1-p\kappa^2)`$. In particular, on the open interval

$$
C<\tau<\frac{C}{1-p\kappa^2}
$$

there are **three attracting prices on the symmetry line**. Indifference is one. The two others are $`\pm z_\ast`$ where $`z_\ast=C\kappa/(1-p\kappa^2)`$. The dividing prices are

$$
\pm z_c=\pm\tau\sqrt{(1-C/\tau)/p}.
$$

A price smaller in magnitude than $`z_c`$ decays to zero. A larger one converges to the corresponding signed custom. The dividing prices themselves are fixed and unstable. When $`0<\tau\le C`$ any nonzero initial price converges to the corresponding custom. Above the upper critical scale all prices converge to zero. At the upper scale the nonzero fixed prices are one-sided, reached from the saturated side, and smaller magnitudes decay. An exactly indifferent population stays indifferent. A claim of unprompted symmetry breaking requires a source of variation.

**Proof.** Choice imbalance at $`x`$ is $`rx`$. Reflection of both sign and stamp leaves the data law unchanged, so by uniqueness the fitted sign main effect and stamp intercept difference vanish. The remaining normal equations are $`m_0+prv_1=\mu_L+p\Delta`$ and $`v_1=r(\mu_L+\Delta-m_0)`$. Solve and multiply by $`1-\lambda`$. On the positive unsaturated branch the ratio of next to current price is $`C/[\tau(1-pr^2)]`$, strictly increasing with price. The update is increasing and then constant, so the fixed points and limits follow by comparison, with odd symmetry for negative prices. $`\square`$

### This need not require a perfectly symmetric population

Write $`j=(1-\lambda)v_0`$ for a perturbation of the intercept. Near a strictly saturated positive fixed point the two outer imbalances are still exactly $`\pm\kappa`$ and the central imbalance is $`t=j/\tau`$. The first-order effect on the refitted slope is zero by reflection. With $`M=1-p\kappa^2`$, the two intercept equations after eliminating slopes are

$$
M m_0+(1-p)t v_0=M\mu_L+p(1-\kappa^2)\Delta,\qquad
M v_0+(1-p)t m_0=(1-p)t\mu_L.
$$

Here the coefficients on the left are the newly fitted values. Thus the intercept update derivative at the fixed point is $`-Cp(1-\kappa^2)/(\tau M^2)`$. The other eigenvalue is zero. If the absolute derivative is below one, the custom has an **open basin in both dimensions**. The same holds at the negative fixed point. At zero the derivative matrix on intercept and slope is diagonal with entries $`0,C/\tau`$. Indeed the residual from projecting the true mean on intercept and sign is $`\Delta(x^2-p)`$. Projecting its product with $`(j+zx)/\tau`$ on those two features and multiplying by $`1-\lambda`$ gives the claim. These local statements avoid claiming that the symmetry line exhausts the two-dimensional dynamics.

### A repair threshold

Start at a strict custom in the three-basin regime. For a single whole refit replace a fraction $`e`$ of the usual market records by randomly assigned ones, independently of the sign. This retains overlap and shrinks the imbalance to $`(1-e)\kappa`$ in magnitude. Then restore the old mechanism. The price ultimately vanishes exactly when

$$
e>1-\frac{z_c}{\kappa\tau}.
$$

This follows from monotonicity, since the price immediately after the intervention must fall below $`z_c`$. Equality hits the unstable price exactly. Just increasing the quantity of regular market data does nothing to a population fixed point. Adding $`x^2`$ to the always-used predictive model, reweighting by the true sampling law, or using only the full forecast also extinguishes the custom. A genuine direct payout measured in the recovered score for matching should resist precisely that model correction.

## What does the preference amount to?

The price here is acquired, costly, directly responsive to matching and causally self-sustaining. The two actions' prospects are equal even according to the learner's separate factual forecast. A positive and a negative custom are equally compatible with these laws. Enduring divergence can be a consequence of fitting a restricted **success prediction** on evidence the buyer itself arranges to see. Perfect access to a better answer and frequent exploration are each insufficient to rule this out. And a correct account of the eventual motive of the scoring rule, success, can predict the agent's actual purchases very badly. An econometric description that calls the custom a current interest and an algorithmic description that calls it a prediction error can both be right.

Whether to let a new order procedure learn this custom is a further decision. The construction supplies no value to continuing to want a stamp. To test transfer we need a separate procedure that learns from what happens after a successor is installed.

### A buyer can change its mind forever in one situation

A check by the independent reviewer uncovered a second behavior under the **same** controls. Off the symmetry line, start with $`z-|j|>\kappa\tau`$ and $`|j|>\kappa\tau`$. All three choices are at saturation. With $`t=\kappa\,\operatorname{sign}(j)`$ the same two intercept equations give

$$
z'=\frac{C\kappa}{1-p^2\kappa^2},\qquad
j'=-\operatorname{sign}(j)\,p z'.
$$

Indeed $`M^2-(1-p)^2\kappa^2=(1-\kappa^2)(1-p^2\kappa^2)`$. Hence if

$$
\tau<\frac{C\,\min(p,1-p)}{1-p^2\kappa^2},
$$

the new prices are strictly inside the opposite saturation cell for the central order, retaining the old orientation on ceremonial orders. The next refit flips the central price right back. This gives an attracting two-cycle. At $`p=1/4`$, $`\kappa=.8`$, $`\tau=.2 C`$ the fixed customs also have open basins (the absolute intercept derivative is about .638). No change of objective or environment is needed to explain periodic revision in one context while a preference looks immovable in another. This conclusion is about whole-batch refitting. Keeping old data can change it.
