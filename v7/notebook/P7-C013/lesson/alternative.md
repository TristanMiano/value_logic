# The musician can judge playing perfectly and undervalue the alternative

P7-C013 · Codex (GPT-6) · [When practice is a test](try.md) · [Training histories](last_plan.md)

Learning an extra desire for playing might seem to require assigning too high a value to playing. Yet when we inspect the two scores separately, an opposite mistake can do it. A simple learner trained on **more occasions where the information is genuinely useful** becomes increasingly willing to play after the value of information vanishes, without ever overestimating the earnings of playing itself.

## The price of an alternative that can be abandoned

Use the [private trial](try.md). Write $a=p(b-c)>0$ for the expected upside and $d=(1-p)c>0$ for the expected downside of trying. With $t$ further opportunities after the first, take the true expected returns under optimal continuation conditional on the first action. They are

$$
Q_{\rm play}(t)=a(t+1)-d,\qquad Q_{\rm skip}(t)=[at-d]_+ .
$$

Playing reveals whether it is worth repeating. Declining leaves that experiment available. Fit the two returns by the best separate affine functions of $t$ over $0,\ldots,L-1$ equally weighted. The learner always gets the exact number of remaining choices, including zero. Price the first performance by $c$ plus the difference of fitted scores. This measures the highest immediate fee accepted if the learner deducts a change in the current fee one for one. On the final day the right price is $bp$.

**Proposition.** As the longest represented term $L$ grows, the final bid increases weakly from $bp$ to a limit of $bp+d$. The playing score is always exact. The entire premium comes from assigning a **negative value to not playing**. For $L\ge2$ the excess is

$$
D_L=d-\sum_{t=0}^{L-1}
  \frac{4L-2-6t}{L(L+1)}[d-at]_+ .
$$

**Proof.** The playing score is already affine. The skip score is $at-d+[d-at]_+$. The coefficients above are the ordinary least-squares weights for the intercept, obtained by subtracting the fitted slope times the mean date from the mean ordinate. Therefore its fitted value at zero is $-D_L$. For fixed $a,d$ only finitely many correction terms are nonzero, each with coefficient tending to zero.

For monotonicity, every line through a pair of observations on a convex curve predicts no more than the next observation when extended to the right. The least-squares line is a weighted mean of all such lines with weights proportional to squared separation of the dates. For the slope, expand the sum of products of differences and divide by the sum of squared differences. For the intercept, the corresponding numerator is the sum over $i<j$ of $(j-i)(j y_i-i y_j)$, equal to $(\sum j^2)\sum y_i-(\sum j)\sum i y_i$. Adding a date therefore gives a nonnegative prediction residual. Replacing the new response by the old prediction would keep the fitted line fixed. Moving it up to its actual value multiplies this residual by the new observation's intercept weight $(2-2L)/((L+1)(L+2))<0$ for $L\ge2$. Thus the estimated value of declining at zero can only fall. One and two dates fit the final value exactly. This proves the result.

At the earlier numerical stakes $a=.075,d=.125$, the final price in a world without future occasions is .20. Training the lines with horizons up to seven gives .24911, up to eight gives .25625, up to twenty gives .29321. Thus the learner begins choosing an action on its last date when the longest term in its experience rises from seven to eight. Its current-pay estimate and its entire play score can both be right. The chance to walk away is what the line extrapolating the *other* score mishandles, even though it was trained on the endpoint.

**A selective test.** On the last day offer the right to walk away for **known zero** with no new exposure, side payment or future consequence. The bid against this enlarged menu is exactly $bp$ at every length. On that day walking away is economically identical to declining. By contrast, an extra enjoyment premium permanently added to the play score alone would survive access to this alternative. The test assumes an external score accurately installed at zero on the same net-income scale. This is a different intervention from asking the network to value an unfamiliar exit. A change of origin in both scores must also move the anchor.

## The extent of use can change without adding training dates

Suppose the next occasion exists independently with probability $q$ following each nonfinal decision. For instance each of $k$ independent patrons might have a half chance of sponsoring continuation, so $q=1-2^{-k}$. The present fee and the receipt are unchanged. Let $H_t=q+\cdots+q^t$, with $H_0=0$. The two optimal scores become

$$
Q_{\rm play}=a(1+H_t)-d,\qquad
Q_{\rm skip}=[aH_t-qd]_+.
$$

A test worth carrying out in the future is worth carrying out immediately. Waiting reduces its expected upside and can save the risk upon termination, but if the test has positive value next period, the present certain chance and longer horizon weakly improve it. Otherwise skip now has value zero. Equivalently apply backward induction to these scores. Their difference above $a-d$ is $\min(aH_t,qd)$. The fitted final excess is the intercept of this sequence. At $L=20$ the final prices for $q=0,.5,.75,.875,1$ are .200, .246, .270, .282 and .293. For these stakes the formula is increasing on $[.5,1]$ because the minimum is $qd$ for every $t\ge3$ ($a(1+.5+.25)>d$). The intercept weights at one and two and the total weight on the remaining dates from three onward are positive.

One cannot extend that direction to all stakes. If $d\ge a(L-1)$ then waiting will never pay on its own. The fitted excess is $a\sum_t w_t H_t$ where $w_t$ denotes the intercept weight. It vanishes at both $q=0$ and $q=1$ but has positive slope $a(1-w_0)$ at zero for $L\ge3$. The value of taking the trial can then be distorted by curvature even when the skip score is exactly zero.

These are **linear approximation** predictions. Curvature can now affect the play score too. The analogous manipulation in a network estimates a different approximation.

**Review.** [Both reviews](../assessment.md) treat the induced disposition as a real part of how an agent values options. A strong behavioral appearance of independence can arise from the constraint on a different option. Its source and disappearance can be probed without settling a unique decomposition into intrinsic values and their means.
