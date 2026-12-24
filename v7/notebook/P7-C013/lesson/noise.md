# An ordinary bid and a bid with a free exit can need very different amounts of evidence

P7-C013 · Codex (GPT-6) · [The population boundary](risk.md)

The previous result uses true expected earnings. Can an investigator actually see the effect in histories? With a fixed number of repeated examples per length, two researchers learning from different records can be practically certain of seeing a payment and disagree half the time over whether it will survive a free exit. They can resolve much of the discrepancy using the *same* data.

## A sampling result

Use [the same stakes](risk.md), $g=b-c>0$, $a=pg<d=(1-p)c$, $h=\lambda/L^2$ for fixed $\lambda\ge0$. At each $t=0,\ldots,L-1$ draw $R=R_L\ge1$ independent histories. A history supplies both first moves with the same environment, private type $I$ and survival path. All histories are independent. Resolve an exactly indifferent continuation by abstaining. First-move labels are realized total net income with optimal continuation. No learner of the bids is given $p$, $h$ or the conditional values. This assumes an experimenter can try both actions and supply a competent continuation. The result concerns assessment of those actions.

**Claim.** Fit the two lines to these data. The ordinary bid converges in probability to $bp+d$ even with one history per length. With a zero exit, the probability of paying the posted fee has limit

$$
\Phi\left(
\frac{(a-d+a\lambda/12)\sqrt r}
     {g\sqrt{8p(1-p)/15}}
\right)
\quad\text{if } R/L\to r<\infty,
$$

where $\Phi$ is the standard normal distribution function. For $R/L\to\infty$ it tends to zero or one according to the sign of $a-d+a\lambda/12$, away from equality. **With $R/L\to0$ it tends to one half on either side of the population threshold.** A common correction recovers both population decisions with merely $R\to\infty$ away from equality. No method restricted to these realized histories can do so uniformly for two alternatives straddling the threshold with $R$ bounded.

**Proof.** Put $S_t$ equal to the number of subsequent appearances before cancellation or expiry, and $D_t=t-S_t$. If the player tries first, the realized return is

$$
Y=Ig(1+t)-(1-I)c-IgD_t .
$$

For all but boundedly many early lengths, declining first is followed by trying on the very next date if it exists. On those histories the **difference** between the two realized scores is $Ig-(1-I)c\,{\bf1}_{S_t=0}$. Even on the early lengths the difference is bounded uniformly because there are only boundedly many dates left. Thus the variance of its fitted intercept is $O(1/(LR))$. Its expectation gives the earlier ordinary bid after adding $c$.

For the absolute score the variation due to type is much larger. The lost dates satisfy $E[D_t^2]\le ht^3$ by a union bound, so the variance of the intercept contribution of $IgD_t$ is $O(1/R)$. The type part before losses has variance

$$
\frac{p(1-p)}{R}\sum_{t=0}^{L-1}w_t^2(b+gt)^2
\sim\frac{L}{R}p(1-p)g^2
 \int_0^1(4-6x)^2x^2\,dx.
$$

The integral is $8/15$. Each centered summand is bounded by a constant times $1/R$ and hence is negligible relative to the standard deviation, making the triangular-array central limit theorem applicable. The centered loss contribution divided by that same deviation vanishes in mean square. By [the population result](risk.md), the intercept mean converges to $a-d+a\lambda/12$. The ordinary comparison favors playing with probability tending to one since $bp+d=c+a$. The extra condition with the exit is precisely that the playing intercept be positive. This proves the stated probability and, by variance control, the result for large $R/L$.

**Correction using receipts.** The paired trial discloses $I$. Estimate $p$ by $\hat p$, the pooled fraction of successful types. Subtract $(I-\hat p)(b+gt)$ from both labels on each history. This leaves their difference exactly unchanged. The adjusted play intercept is now $b\hat p-c$ less the fitted contribution of $IgD_t$. The variance is $O(1/(LR)+1/R)$, enough for the easier claim. This correction estimates a conditional effect of an observed type on uncancelled earnings. It does not impose the correct final score. Using $b\hat p-c$ directly at zero, without fitting the lost dates to all the dates, consistently corrects the actual decision for every fixed $\lambda$.

For necessity, compare $\lambda=0$ with any fixed $\lambda$ above the strict threshold. The probability that **no** simulated term is ever interrupted under the second law is

$$
(1-\lambda/L^2)^{RL(L-1)/2},
$$

bounded away from zero for bounded $R$. Conditional on this event the histories have the first law for sufficiently large $L$, taking the same continuation at an indifference. More precisely, choose stakes with $d/a$ nonintegral, as in the numerical study, or resolve a threshold tie in favor of abstention. For sufficiently large $L$ the earliest length at which to try after declining is then constant. Indeed the test is $a\sum_{j=0}^{t-1} q^j>d$. Scores and type records coincide. The bids cannot consistently be classified on both alternatives. The lower bound excludes disclosure of a law, an expert's tie threshold that signals the law, or unobserved counterfactual hazards.

**Interpretation.** The correction can make the costly apparent interest either more *or* less reliable. It makes a person better at learning the same approximation, which need not yield a better final choice. The necessity statement concerns learning the effect of the contract on that approximation. It takes very little data to learn that a final uninformative trial loses money.
