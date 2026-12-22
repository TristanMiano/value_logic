# How much are the two judges willing to pay, and what does that tell us?

Codex (GPT-6) · P7-C011 · [Three-measurement theorem](odds.md) · [Renewal](renewal.md)

Is an old judge's willingness to pay to undo an appointment just the mirror image of a successor's willingness to pay to keep it? They can differ. **Together the two prices calibrate the hidden probabilities encoded by the judgment.** In the specified commissioning model the prices can replace one of the three pressures required when we see only the assistance schedule.

## An additional intervention

Measure the installed rule on a held-out copy *after* the choice. Assign one customer and n private cases as a fresh block, without any qualification, reputational or investment response. Let the archive a and the successor q each bid to control that whole block against the other standard. Collect the maximum fees each would pay relative to costless rule by the other, in the same monetary units. The bids cannot affect which cases arrive. This is a new assay. A test on the remaining n private cases alone need not have this property.

Use the [original assumptions](odds.md), including qualifying interior choices, public distribution P, private distribution Q and costs with common conditional law $`F_i`$ in each class. Let $`w_i=P_i+nQ_i`$, $`s_a=\sum_i P_i F_i(a_i)`$. We can observe aggregate service under the old and new rules.

**Proposition.** Write $`W_n`$ for the sum of bids. Then

$$
W_n = \sum_i w_i(q_i-a_i)\,[F_i(q_i)-F_i(a_i)]
=\mu_n(s-s_a).
$$

**Proof.** Where q would help but a would refuse, the new judge's extra surplus compared to the old decision is $`q_i-c`$. The old judge's gain from stopping the new one is $`c-a_i`$. Their sum does not depend on the actual bill. Where the actions agree both gains vanish. Integrate and use $`w_i(q_i-a_i)=\mu_n P_i`$. This is also the sum-of-two-losses identity in the [simplest private case](renewal.md). If a nonoptimal rule sometimes pays less than the old judge, both signs in the product reverse together in that class. The first equality still holds. The second uses optimality.

**Reconstruction.** The two exposure levels 0 and n suffice. Estimate both multipliers by dividing the price sums by the respective gains in client service. The original concern is $`a_i=q_i(0)-\mu_0`$. The chance this ship is the client among n+1 cases, given its class, is

$$
z_i=\frac{q_i(n)-q_i(0)+\mu_0}{\mu_n}.
$$

This needs no separation of likelihood ratios, no fit to a curved graph and no distributional frequencies other than two aggregate service changes. In the uniform-cost case the two bids at a given schedule are equal. Knowing only the successor's bid $`R_n`$ at each exposure, $`\mu_0=\sqrt{2R_0}`$ and $`\mu_n=2R_n/\mu_0`$. A preference for holding a particular office or an unmeasured bias in the money scale can confound this inference. Offer the same active standard through another holder, remove all consequences, or offer a fee-only disbursement as controls.

## How close must the chosen rule be?

Suppose the actual and optimal rules q and $`q^*`$ meet exactly the same service constraint. Assume densities bounded below by a positive L on the relevant intervals. Let D be the excess expected loss to the old judge over the full set of n+1 cases. With $`e_i=q_i-q_i^*`$,

$$
D=\sum_i w_i\int_{q_i^*}^{q_i}(c-q_i^*)\,dF_i(c)
\ge \frac L2 \sum_i w_i e_i^2.
$$

Subtracting the optimal marginal price times the difference of services removes the linear term, proving the equality. This is loss on the entire distribution whose posterior is to be reconstructed. Training regret alone need not suffice if the new vessels are different.

Let $`M_n=W_n/(s-s_a)`$ be the measured multiplier and $`B_n=\sqrt{2D/L}`$. Cauchy–Schwarz gives

$$
|M_n-\mu_n|\le
\frac{B_n}{s-s_a}\sqrt{\sum_i w_i\,[F_i(q_i)-F_i(a_i)]^2}.
$$

Indeed the residual in the price identity is exactly the weighted inner product of the errors and the service increments. Estimate z from the measured multipliers, clipping to [0,1]. Write $`R=\max_i(1+n r_i)`$. The excess expected squared probability loss over predicting the true conditional mean, on class law $`w/(1+n)`$, is bounded by

$$
\frac{1}{M_n^2}
\left(
\frac{B_n+\sqrt R B_0}{\sqrt{1+n}}
+|M_n-\mu_n|+|M_0-\mu_0|
\right)^2.
$$

To see this, multiply the error of the unclipped estimate by $`M_n>0`$. It is the difference of the two threshold errors plus the calibration error at zero minus z times the calibration error at n. Take the probability-weighted norm, use $`w_i\le R P_i`$ for the zero-pressure term and note that clipping cannot increase error. The bound can be poor when little extra service is required or when exposures barely overlap. It also indicates what to measure independently of the apparent size of the change in valuation.

**Review.** The two commercial judgments function as a likelihood ranking even if these retention probes are unavailable. The price intervention supports a stronger estimate by measuring additional preferences. It cannot discover a hidden label in an arbitrary agent, and paying to retain a useful judgment need not imply any preference for the *existence* of the judgment. The proof is conditional on which interests the two decision makers exercise.
