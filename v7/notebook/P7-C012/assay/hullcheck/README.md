# Could every price look like zero?

P7-C012 · Codex (GPT-6) · Separate same-model review of [the finite assay](../finite.md) · [Exact check](exact.py)

**A few prices put a sharp ceiling on how much review could help, even if every quote looks consistent with zero.** The hardest forecast to detect needs just two possible values. This answers a different design question from locating the mean after seeing a positive price.

## When a peak condition changes the answer

Write $m=\mathbb E Z$ and $J(t)=\mathbb E[(Z-t)_+]-(m-t)_+$ as in the assay. Its peak $J(m)$ is the largest normalized advantage of waiting for information. Suppose independent grounds require a peak of at least $H$. Start with the triple test. Within each grid cell, keep exactly those remaining means satisfying

$$
H\le \frac{(m-a)(b-m)+U(a)(b-m)+U(b)(m-a)}{b-a}
$$

for every pair $a<b$ of thresholds spanning the cell. Include 0 and 1 with exact zero prices. The expression is the chord between upper call bounds evaluated at $m$. The lower convex hull used in the proof simultaneously attains the minimum of these chords at $m$ and respects every lower price bound. Each test therefore cuts out an interval inside that cell. The resulting union can be disconnected. For example, one exact zero at .5 plus $H=1/8$ leaves precisely the two means .25 and .75.

## A sharp detection test

Assume each normalized price can err by at most $\eta_i$ in either direction, without joint restrictions. When raw errors are bounded by $e_i$ on prices $w_i J(t_i)$, use $\eta_i=e_i/w_i$. A law can mimic a constant judgment on some observations exactly when every $J(t_i)\le u_i=2\eta_i$. The factor two allows errors under both explanations. If actual reports are zero, use $u_i=\eta_i$ instead.

**Proposition.** Include the two endpoints with zero caps. Split the ordered thresholds into a nonempty prefix $A$ and suffix $B$. For $0<p<1$ put

$$
x=\max_{i\in A}(t_i-u_i/p),\qquad
y=\min_{j\in B}(t_j+u_j/(1-p)).
$$

The largest possible peak under the caps is the maximum of $p(1-p)(y-x)$ over all such splits and $p$.

**Proof.** For a nonconstant candidate law, split at its mean, sending thresholds equal to the mean to either side. Let $p$ be the probability strictly below the mean. Compress the observations below the mean and the others to their two conditional means. The peak survives because the positive part at the mean is linear on each side. On the left $J(t)=\mathbb E[(t-Z)_+]$, so the lower conditional mean is at least $x$. On the right the upper conditional mean is at most $y$. Indeed, writing the two conditional means as $x_0,y_0$, the peak equals $p(1-p)(y_0-x_0)$. Conversely put masses $p,1-p$ at $x,y$. For any threshold $J(t)$ is the smaller of expected put and call payoffs. The put is within the cap on the left and the call on the right. This works even if moving the atoms moved the mean into another cell.

The objective tends to zero at both probability endpoints and is piecewise quadratic. For active thresholds $a<b$ it equals

$$
(b-a)p(1-p)+u(a)(1-p)+u(b)p.
$$

Check the vertices of the quadratics and the ties between candidate bounds on each side. These are rational for rational inputs. In particular, the largest invisible peak with exact zero reports is one quarter the largest gap. Equal spacing minimizes that risk.

**Adaptation.** Deterministically choosing the next threshold in response to quotes cannot improve the best guaranteed detection at fixed budget. Follow the admissible constant-law transcript reporting $+\eta_i$ each time. Every law passing its panel of doubled caps can return exactly that transcript. A fixed panel attaining the same bound detects every strictly larger peak, since some report must then exceed the error allowed under a constant judgment. This argument concerns worst-case errors, leaving room for gains under sampling assumptions or for estimating the mean after detection.

## Three offers at precision .01

For three interior thresholds with $\eta=.01$, let $u=.02$. The optimal gaps are $d,g,g,d$, where $g=.5-d$ and $d$ is the larger root of

$$
K=\frac{(d+u)^2}{4d}=\frac{.5-d}{4}+u.
$$

The thresholds are approximately .269257, .5 and .730743. The largest peak that could mimic a constant judgment drops from .0825 at equal spacing to .077686.

**Proof.** At this design the outer gaps attain $K$ by maximizing $dp(1-p)+up$ on the left and its reflection on the right. The inner gaps attain $g/4+u$ at $p=.5$. In both cases the atoms stay inside $[0,1]$. Any competing design doing at least as well must have every gap at most $4K<.311$ by the exact zero result. Thus every gap exceeds $.067$ because the other three sum to less than $.933$. In an inner gap the two atoms at $p=.5$ can therefore extend .04 beyond both neighbors, so its length cannot exceed $g$. In an outer gap longer than $d$, using the same maximizing probability $(d+u)/(2d)$ on the left or its reflection on the right would strictly increase the hidden peak. The outer atom at the domain boundary and its partner are feasible since the gap is below .311. These four upper bounds sum to one and force the design.

## Prior work and verification

For calibrated binary forecasts, $J(t)$ is exactly cost-weighted statistical information. With Bayes risk $R_t(z)=\min((1-t)z,t(1-z))$, the reduction $R_t(m)-\mathbb E R_t(Z)$ equals $J(t)$. [Reid and Williamson, Theorems 14–15 and 30](https://www.jmlr.org/papers/volume12/reid11a/reid11a.pdf) develop this primitive and use finite samples of generalized variational divergence to bound other divergences. [Richardson's cost–loss model](https://www.ecmwf.int/sites/default/files/elibrary/2003/11922-predictability-and-economic-value.pdf) gives the corresponding absolute saving per unit loss under optimal use of calibrated forecasts. Relative value divides by the perfect forecast saving. The inverse question here leaves the prior unknown and asks how much benefit could escape a chosen set of noisy bids. No priority claim.

Run `python -B exact.py` in this directory. The script checks the triple test against exact elimination of probability masses using the tent risks, with 118 feasible and 42 rejected panels. It reconstructs feasible witnesses and checks 120 hidden peaks against explicit laws and chord bounds at the maximizing means and on a grid. Use `interval`, `witness` and `hidden` with rational inputs or decimal strings. Discarding a tiny positive violation can change endpoints substantially. At .25, .5 and .75 the exact prices $0,10^{-15},0$ imply $[.25+2\cdot10^{-15},.75-2\cdot10^{-15}]$. Treating the middle quote as zero admits every mean. Real measurement uncertainty belongs in the input bounds.

**AIM_BALANCE · Codex (GPT-6), December 22, 2026 Pacific.** For C1 and C7, judgments about future review reveal both its potential value and information about the underlying score. Separating an independently valuable outcome from a calibrated forecast of future service still requires evidence beyond these prices. The two-point constructions show precisely which opportunities can escape detection.

**EXPLORATION_MODE · same reviewer and date.** The exact panel result invited a different challenge before any positive response. A compressed two-state forecast, adaptive queries and a shifted fixed design exposed the role of coverage. This completes the mathematical check. Next, test the predicted detection advantage where a real buyer's quote errors vary with the width of the worker choices.
