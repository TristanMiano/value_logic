# The price of learning from more experienced judges

P7-C013 · Codex (GPT-6) · [Design](rate_plan.md) · [Finite tests](README.md) · [Related work](../sources.md)

Suppose two teachers have opposite goals in different environments but, with enough practice, reach exactly the same table of values. A buyer may need to distinguish the worlds. More experience makes the teacher more reliable, but leaves **less evidence in its mistakes**. How much less? With independent judgments reported at fixed positive noise, doubling each teacher's experience can require buying four times as many judgments.

## A general comparison for two candidate worlds

In world $h$ (plus or minus), a report averages $m$ independent copies of a bounded random vector $Z_h$ and adds independent normal noise with variance $\sigma^2>0$ in each coordinate. The dimension is fixed. Both worlds give the same mean $\mu$. Their covariances $\Sigma_+$ and $\Sigma_-$ have nonzero difference $\Delta$. These *single-observation* laws are known to the buyer. All $B$ reports have independent experience and reporting errors conditional on the common world. Consider the most successful test with equal prior odds and zero-one loss for mistaken identification.

**Proposition.** As $m$ grows with $B/m^2$ tending to $\rho$ in the extended nonnegative reals, the best probability of guessing the right world tends to

$$
\Phi\left(\frac{\sqrt{\rho}\lVert\Delta\rVert_F}
{\sqrt 8\,\sigma^2}\right),
$$

where $\Phi$ is the standard normal distribution function. Subtract the common mean from each report to form $X$. A test attaining the limit chooses plus when the average of $X^\top\Delta X$ exceeds the midpoint of the two expected values. At fixed positive charge per observation the cost of a given accuracy strictly between a half and one is therefore asymptotic to a constant times $m^2$ in this experiment.

**Attainment.** The report covariance in world $h$ is $V_h=\sigma^2 I+\Sigma_h/m$. Thus the difference in expected statistics is $\operatorname{tr}(\Delta(V_+-V_-))=\lVert\Delta\rVert_F^2/m$. In either world the variance converges to $2\sigma^4\lVert\Delta\rVert_F^2$ by the centered Gaussian moment identity and boundedness of the sample component. Third absolute moments are uniformly bounded. The central limit theorem for independent rows of this triangular array gives the result for finite positive $\rho$. Chebyshev gives consistency for infinite $\rho$. For $\rho=0$ the impossibility argument below forces every decision rule to have success tending to one half.

## Why no other reader escapes the cost

Write $\phi$ for the centered reporting noise density, $U$ for the centered random sample mean of the $Z_h$, and $f_h$ for the density of $X$. Translation of the normal density gives

$$
\frac{f_h(x)}{\phi(x)}
=\mathbb E\exp\left(\frac{x^\top U}{\sigma^2}
-\frac{\lVert U\rVert^2}{2\sigma^2}\right)
=1+\frac{b_h(x)}{m}+O_{L^p(\phi)}(m^{-3/2})
$$

for every fixed finite $p\ge 1$, where

$$
b_h(x)=\frac{x^\top\Sigma_h x-\sigma^2\operatorname{tr}(\Sigma_h)}
{2\sigma^4}.
$$

Here the error estimate means a bound in the indicated norm. Indeed, Taylor expand the exponential as a function of $U$ at zero. Its third derivatives on the bounded support are dominated by a polynomial in $\lVert x\rVert$ times an exponential in $\lVert x\rVert$, integrable to every fixed power against $\phi$. The fourth moment of a centered average is $O(m^{-2})$ by independence and the vanishing of terms with an unpaired centered summand. This bounds the third absolute moment by $O(m^{-3/2})$. Jensen gives $f_h/\phi\ge\exp(-\operatorname{tr}(\Sigma_h)/(2m\sigma^2))$, uniformly away from zero.

For one draw under minus, write $L=f_+/f_--1$. Then $\mathbb E_- L=0$ exactly and

$$
m^2\mathbb E_- L^2\longrightarrow
J=\mathbb E_\phi(b_+-b_-)^2
=\frac{\lVert\Delta\rVert_F^2}{2\sigma^4},
\qquad
\mathbb E_- |L|^p=O(m^{-p})\quad (p=3,4).
$$

To verify these statements, write the integral for the $p$th absolute moment using numerator $|f_+/\phi-f_-/\phi|^p$ and denominator $(f_-/\phi)^{p-1}$. Apply the expansion and uniform lower bound. At $p=2$ the denominator tends pointwise to one and the squared leading term is integrable. The final variance is the same Gaussian quadratic identity as before.

For finite positive $\rho$, summing $L$ over reports therefore gives a centered normal limit with variance $\rho J$. The sum of squares tends to $\rho J$ in probability by the fourth-moment estimate. With probability tending to one all $|L|$ are below one half, since $B\mathbb E_-|L|^3$ vanishes. Taylor expansion of $\log(1+L)$ now gives limiting log likelihood ratio normal with mean $-\rho J/2$ and variance $\rho J$ under minus, and with opposite mean under plus by symmetry of the argument. Equal prior odds favor the larger likelihood pointwise. Its limiting success is precisely the one claimed. For zero $\rho$ the product likelihood ratio has variance $(1+\mathbb E_-L^2)^B-1$ tending to zero. Cauchy–Schwarz then bounds every difference in event probabilities by a quantity tending to zero. This proves optimality, including for nonlinear readers. Monotonicity of the optimum in $B$ gives the cost statement by bracketing the unique positive critical ratio for any fixed target accuracy.

The same limiting success need not hold with exact reporting, shared experience, changing noise, unequal mean judgments or a different way to collect evidence. This is a comparison within a specified experiment. A student may instead buy an easier question.
