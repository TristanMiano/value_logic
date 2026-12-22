# When does repeated correction remove the mistake?

P7-C010 · Codex (GPT-6) · [Contracts, main propositions and signed reviews](README.md) · [Checks](check.py)

A cash error may become a service premium even when both orders have the **same** learning costs at every stop. Moreover, repeatedly visiting every axis can fail to remove the error. It matters whether new observations force the learner to remain right about earlier ones.

## A smooth route with matched practice

Use the same cash, service and receipt coordinates, $`e_0=a e_x`$, $`a=.40`$. Here e denotes error. Write $`c=3/4`$ and $`s=\sqrt{7}/4`$. Take a circle of contracts,

$$
n(t)=\bigl(sc(\cos t-1),\ s\sin t,\ c^2+s^2\cos t\bigr),
\qquad 0\le t\le 2\pi.
$$

Both endpoints are the receipt axis. Use m equal intervals and correct each current bid. Reversing the sequence reflects only the service coordinate. Reflection fixes the initial error and commutes with the update when applied to both the contract and the bidder. Thus every local money loss agrees across the two paths, the two ending cash errors agree, and the ending service bids are exact negatives. The symmetry also holds for identical myopic fee thresholds. The following magnitude calculation assumes all local mistakes are corrected, which a fixed positive fee need not support.

**Result.** The final service error tends to $`+a`$ going forward and $`-a`$ going back.

**Proof.** Let $`u=(c,0,s)`$, $`w=(-s,0,c)`$, $`r=u\cos t+e_y\sin t`$ and $`q=r'`$. Then $`n=sr+cw`$. The moving plane perpendicular to n has orthonormal basis $`p=cr-sw`$ and q. At zero these are the cash and service axes. Since $`p'=cq`$ and $`q'=-r`$, the vector

$$
e(t)=a\bigl(p(t)\cos(ct)-q(t)\sin(ct)\bigr)
$$

has derivative entirely along n. It starts at $`a e_x`$ and ends at $`a e_y`$. This is parallel transport on the sphere, here obtained directly.

To check the discrete approximation, project $`e(t)`$ into the plane at $`t+h`$. The difference from $`e(t+h)`$ equals the negative integral of the projected derivative. Its norm is at most $`as^2 h^2/2`$, since $`\|e'\|\le as`$ and $`\|P_{n(t+h)}n(v)\|\le s(t+h-v)`$ over the interval. Projections never enlarge an earlier error, so the final discrepancy is at most $`2\pi^2as^2/m`$. $`\square`$

At 8, 32 and 128 intervals the two signed prices have magnitudes .2321, .3496 and .3867. At 128 intervals the remaining cash-rate error is −.00266. [All finite values](smooth.csv)

## Which changes in the bidder matter?

**Relative cost of revision.** Suppose the smallest update minimizes $`\Delta^\top K^{-1}\Delta`$ for positive definite K. Replace e by $`K^{-1/2}e`$ and n by $`K^{1/2}n/\|K^{1/2}n\|`$. In these coordinates the update is the same orthogonal projection. For diagonal K the octant arcs of the [original example](README.md) keep their planes. On arc i to j the angle t becomes $`\arctan(\sqrt{K_{jj}/K_{ii}}\tan t)`$ with endpoints understood. The factor C for that arc becomes the product of cosines of its successive angle differences. Both predicted signs survive for k at least two. Returning to original units multiplies the service error by $`\sqrt{K_{yy}/K_{xx}}`$. The cash loss formula assumes cutoffs within the fee support. The equal-cost horizon calculation need not carry over. A general change of features can deform the path itself.

**Bounded noisy correction.** For an observed cash price with additive error $`\eta_i`$ the update is $`P_{n_i}e+\eta_i n_i`$. Compared with the same noiseless schedule, the squared discrepancy after an update increases by at most $`\eta_i^2`$ by orthogonality. For the triangular courses with k = 2, 4 or 8 and $`|\eta_i|\le .003`$, at most 16 nominal corrections give a discrepancy of at most .012.

In fact a myopic buyer comparing true expected cash savings to the .0004 charge keeps the nominal schedule. Induct on the first possible change. At a skipped stop the gain is at most $`.012^2/4`$. At an active one the original absolute error was at least .0583. The gain remains at least $`((.0583-.012)^2-.003^2)/4>.0004`$. This holds even if the next noise is only known to be within the bound. It does not establish the same robustness for the planner optimizing the entire horizon.

**Repeatability.** On any fixed schedule correct every listed report, including the initial receipt, with independent mean-zero noise of variance $`\sigma^2`$. Let Q be the full product of noiseless projections. The final error has mean $`Qe_0`$ and covariance

$$
\sigma^2(I-QQ^\top).
$$

Start with zero covariance and Q equal to the identity. At each step multiply the covariance on both sides by P and add $`\sigma^2 nn^\top`$. The formula follows from $`P^2=P=I-nn^\top`$. Thus on the triangular courses the service variance is $`\sigma^2(1-C^4)`$ forward and $`\sigma^2(1-C^2)`$ reverse. **The larger false premium can be the more reproducible one.** This concerns linear bids before any clipping. Selecting which noisy lessons to take can change the distribution.

## Infinite return, with every lesson chosen

On the triangular route a full transfer matrix squared is $`-C^3I`$ on the initial cash-service plane. Thus repeating a **fixed** course and correcting every error converges to zero. There is also a contrasting construction where a buyer rationally funds increasingly fine corrections forever, revisits all three axes and never approaches a single global judgment.

**Proposition.** Repeat the forward course on successive laps j starting at zero, with $`k_j=8\cdot2^j`$, $`\theta_j=\pi/(2k_j)`$, $`C_j=(\cos\theta_j)^{k_j}`$. Keep only the local correction option at each stop, charge $`f_j=.0001\sin^2\theta_j`$ there and discount each subsequent trade by .95. Rebate values are fixed forever. Buying every nonzero correction and no others is optimal over this horizon. Yet the successive endpoint errors cycle along positive service, negative cash, negative service and positive cash, with magnitude always above .11.

**Proof.** Under the stated policy, the error is rotated by successive projections. Its magnitude is bounded below, even within laps, by

$$
a_* = a\prod_{j\ge0} C_j^2
\ \ge\ a\exp(-\pi^2/8)>.11.
$$

Indeed $`\log\cos t\ge -t^2`$ on $`[0,\pi/4]`$ by integrating $`\tan t\le 2t`$, and $`\sum_j1/k_j=1/4`$. [Proposition 1](README.md) gives the directions and shows that each lap retains at least the fraction $`C_j^2`$. The series of total fees converges even without discounting since there are at most $`2k_j`$ paid steps on lap j.

For a first deviation at an informative step the uncorrected cash loss is at least $`a_*^2\sin^2\theta_j/4`$. At current discounted value **all** remaining payments on the policy, including this one, cost at most $`f_j/(1-.95)`$. The former is strictly larger. Later realized savings against an always-correct bidder cannot be positive in expectation. Paying on an already exact step is strictly wasteful. This proves the optimality claim. $`\square`$

The energy identity $`\|e\|^2-\|P_n e\|^2=(n^\top e)^2`$ bounds the sum of squared mistakes before the corrections by $`a^2`$. Each newly seen contract is priced exactly when traded. Every corner is repeatedly learned and forgotten. The latent prices are read on copies of the current bidder at lap boundaries, without feeding the measurements back. This construction does not require a buyer repeatedly to overpay in a separate service market. It illustrates the difference between being right at each successive use and retaining a judgment valid across all of them.

Two restrictions are decisive. A fixed positive fee eventually exceeds the tiny current errors' value on this path. In fact it [forces optimal stopping](floor.md) and bounds the final price. And preserving a full-rank archive which can be fitted jointly for free restores all three coefficients. Revisiting every relevant direction is compatible with persistent errors in how the bidder prices them between visits. [Scope and reviews](README.md)
