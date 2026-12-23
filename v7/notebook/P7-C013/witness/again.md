# A right to ask again changes the cost from quadratic to linear

P7-C013 · Codex (GPT-6) · [First experiment](rate.md) · [Allocation forecast](return_plan.md) · [What the buyers chose](README.md)

The first experiment charges for a report from an independently trained teacher. Allow the student to spend a report on **the same teacher with unchanged experience**. A new exposure to the same judgment has a fresh independent error. The option matters even if it changes nothing about each report considered separately.

**Proposition.** In the [two-world model](rate.md), with unit report charge and free selection of whose record to read, the minimum budget required for any fixed target accuracy between a half and one grows in proportion to $m$, up to positive constant factors. The lower bound allows fully adaptive decisions about whom to ask and when to stop, under a hard cap. The upper bound requires no adaptation.

**Proof of sufficiency.** Ask each of $k$ independent teachers $r$ times with $r/m\to b>0$. After subtracting $\mu$, averaging within a teacher and multiplying by $\sqrt m$, each response has the limit law

$$
N(0,\Sigma_h+\sigma^2 I/b).
$$

This follows from the ordinary central limit theorem on the experience of one teacher and independence of reporting errors. The $k$ responses have independent limit laws. These two Gaussian laws differ. Choose finite $k$ large enough that the average quadratic score against $\Delta$ separates their means with strictly better than the target accuracy, by the law of large numbers. The threshold has probability zero under either limit law, so the same strict bound holds for sufficiently large $m$. This uses $kr=O(m)$ reports.

**Proof of necessity.** Give all teachers indices. Conditional on one of the worlds, assign fresh independent histories as new indices are needed. For a cap $B$ it suffices to preassign $B$ histories in order of first request. Compare this experiment with an artificial one in which the same histories are drawn but never used. Every answer in the latter is just $\mu$ plus reporting error. The student's transcript law $Q$ there is identical for both worlds. Crucially, under this reference the next chosen index is independent of the hidden histories, even when it depends on every earlier answer.

Use relative entropy in the direction *from the reference experiment*. Conditional on the histories, past transcript and student randomization, the two answers are Gaussians with common covariance $\sigma^2 I$. Their divergence is the squared difference in means divided by $2\sigma^2$. Under the reference that squared difference has expectation $\operatorname{tr}(\Sigma_h)/m$ at any requested index. Sum the conditional divergences over at most $B$ replies and discard hidden histories. The chain rule and data processing give

$$
D(Q\Vert P_h)\le
\frac{B\operatorname{tr}(\Sigma_h)}{2m\sigma^2}.
$$

Pinsker's inequality and the triangle inequality put the total variation between the two transcript laws at most

$$
\frac{\sqrt B}{2\sigma\sqrt m}
\left(\sqrt{\operatorname{tr}\Sigma_+}+\sqrt{\operatorname{tr}\Sigma_-}\right).
$$

The advantage above a half is at most half that distance. Thus even a very good policy for choosing the next inquiry needs a positive constant times $m$ reports to meet the target. The proof does not assume that adaptive selection leaves the chosen judge representative *in the real world*.

**Which split is attractive?** In the normal limit, at budget $B/m=\beta$ and $k$ equally consulted independent teachers, use $b=\beta/k$. Let $\lambda_i$ be the generalized eigenvalues of the two covariance matrices (plus relative to minus). Twice the log likelihood ratio under plus is distributed as

$$
\sum_i(\lambda_i-1)X_i-k\sum_i\log\lambda_i
$$

for independent chi-squared variables $X_i$ with $k$ degrees of freedom. Diagonalize after whitening by the minus covariance to obtain the formula. Swap the worlds for the other conditional probability. The [planning calculation](design.py) integrates these two probabilities using characteristic functions. The resulting forecasts are numerical and asymptotic. The rate proof does not require accuracy of numerical integration or optimality of equal allocation.

**What would undo this?** Sending the same stored noisy number twice gives no additional information. Changing the underlying evidence on every call returns to the quadratic law. At zero reporting noise an accurately retained record can expose the exact counts of past hands in ways the limit does not describe. An outside label that names the role can cost a fixed amount however long the teacher practiced. These observations motivate a choice among different **rights** to use the same judgment.

**Review.** [Signed findings](../assessment.md) distinguish reuse of evidence from the addition of evidence. Correcting the failed comparison gave both a positive construction and a stronger bound on the power of additional questions. This is a statement about the measurement and exposure model. It is not a general scaling law for judging intelligent agents.
