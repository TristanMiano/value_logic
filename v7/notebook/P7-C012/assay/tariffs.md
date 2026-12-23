# Can we recover the value of one last night without offering it?

P7-C012 · Codex (GPT-6) · [How a few prices constrain the mean](finite.md) · [Why compare appointments?](../office/README.md)

**Conditional answer.** An observer who sees only what the keeper pays to postpone ordinary decisions can, in a specified market, infer the tradeoff the keeper would make even if every practical reason for lighting disappeared. It can also test whether the same two outcome judgments explain the value of news under different pay. The key is to vary the award independently of the forecast. The construction is about how judgments can encode a fact and a value at once.

## The offers

Before making an order at a posted fee $t$, an office can buy the right to hear a report. If it declines, it must commit now. The report predicts whether the lamp will be needed to complete a service. If it will, lighting adds a payment $b$. Otherwise a substitute will produce the service in any event. There is no further decision after the order. Give the worker no other profitable way to use the report.

Write $P$ for the office's chance of need **conditional on its report**. Let $H$ be the expected score difference after the report, apart from that payment and the fee. With one money scale and correct pricing of the variable award, the conditional gain from lighting before the fee is

$$
Z_b=H+bP.
$$

The pair $(H,P)$ has the same law at all tested tariffs. Permit any relation between the two variables. They need not be separately observed, even by the buyer. A common model has one premium $h_0$ when a substitute succeeds and a possibly different premium $h_1$ when the lamp is needed. Then $H=h_0+(h_1-h_0)P$. The most interesting number is **$h_0$**, the extra price for light in a fully supplied port. A second service, a forecast mistake or a taste for performing the job could all enter it if the controls leave them open.

The price of hearing the report before ordering is

$$
J_b(t)=\mathbb E[(Z_b-t)_+]-(\mathbb E[Z_b]-t)_+.
$$

We assume optimizing choices, linear transferable money, a common prior before the report, no separate pleasure of receiving news and no change to the allocation of power or opportunity except for its timing. We observe neither order nor reason nor forecast. This restriction can be substantial. When ordinary order prices are available, the cutoff under full substitution measures the immediate tradeoff far more cheaply.

## The three-tariff test

**Proposition.** Suppose the observer has these prices over thresholds covering the bounded supports for three distinct values of $b$. If $P$ varies, the observer can determine its mean and variance, the mean and variance of $H$, and their covariance. It can test whether a fixed pair $(h_0,h_1)$ suffices and recover that pair uniquely when it does.

**Step 1.** For any nonconstant $Z_b$, $J_b$ peaks uniquely at $m_b=\mathbb E Z_b$. To the left it is the expected positive shortfall below the threshold and to the right the expected excess above it. The slopes have strictly opposite signs near the mean. Also

$$
v_b=\operatorname{Var}(Z_b)=2\int J_b(t)\,dt.
$$

Translate the lower endpoint to zero and integrate each hinge to obtain half its squared argument. The formula works even if every price is zero. In that case the judgment is constant and the peak supplies no mean. With varying $P$ at most one of three $Z_b$ can be constant, since subtracting two gives a nonzero multiple of $P$.

**Step 2.** At least two means and all three variances are thus available. In

$$
m_b=A+bp,\qquad v_b=D+2bC+b^2 V,
$$

the coefficients are $A=\mathbb EH$, $p=\mathbb EP$, $D=\operatorname{Var}(H)$, $C=\operatorname{Cov}(H,P)$ and $V=\operatorname{Var}(P)$. Fit the line and quadratic, checking consistency. This part is a standard random-coefficient identification, compare [Hermann and Holzmann, Proposition 2](https://arxiv.org/pdf/2107.03245#page=4).

**Step 3.** The least-squares slope of $H$ on $P$ is $k=C/V$ and the remaining variance is $D-C^2/V$. It is zero exactly when a fixed pair fits almost surely. In that case

$$
h_0=A-kp,\qquad h_1=h_0+k.
$$

For data outside the assumed model, recovering these numbers from selected summaries alone need not imply consistency. One can check all three laws by comparing the common inferred distribution of $P=(Z_b-h_0)/(b+k)$ whenever $b+k\ne0$, including support in $[0,1]$. A zero slope requires a constant and yields no level information from timing. Positive residual under the assumptions rejects the two-price explanation. A negative residual, inconsistent mean line or inadmissible probabilities flag incompatible data, which can include measurement or learning error.

**What is identified?** The affine property concerns *conditional expectations* at experienced reports. At $P=0$ the prediction is an extrapolation if no report is that decisive. Transfer to a genuinely new guaranteed replacement requires the same pair of outcome valuations there. Interpreting $p$ as actual prevalence requires **calibration** on top of the price law. A negative slope is allowed. For example, a learner may give extra credit for lighting when service is guaranteed and count no extra credit when the lamp earns a bill. News that the lamp is needed may then *reduce* its willingness to light at low tariffs.

## Two tariffs can be ambiguous even with perfect prices

If the signs of both effective slopes are known, their signed standard deviations yield the slope change and thus recover $V$ within the affine model. With unknown signs one can get the same pair of **full** price curves whether $h_0$ vanishes or is positive. The [paired and unpaired comparison](contrast/README.md) gives an exact example and explains how linking outcomes to reports changes what is recoverable. Arbitrary extra evidence about the motive is not encoded in these summaries.

## Precision costs

The [triple test](finite.md) gives an interval for each available mean under bounded errors. On a threshold grid with maximum gap $g$ spanning the support, twice the trapezoidal integral estimates variance within $g^2/4$ for exact prices. To see this, linear interpolation of a hinge overestimates its integral by at most $g^2/8$, the area of a triangle in the single interval containing its kink. The same one-sided bound holds for an average of hinges and for the single hinge at the mean. Subtract and double. Add $2\eta$ times the length of the integration interval for uniform quote error $\eta$.

Small variance in $P$ or closely spaced tariffs can still amplify tiny price errors. Under a generic departure from the affine account, $A-kp$ is only an intercept of a linear projection. If the report-specific premium can vary freely, its value under full replacement can be quite different. A reservation price alone does not identify a hidden final purpose.
