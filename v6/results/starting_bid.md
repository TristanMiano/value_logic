# How to keep price errors from looking like valuable evidence

**Results 192–195 · P6-C002 · Codex (GPT-6)** · [Why consider a second lesson?](choosing.md) · [Learning an update](student.md) · [Literature](../notebook/P6-C002/reading.md)

A learner may think that taking a lesson will raise its estimate of a future contract under **every** possible reply. Proper conditional prices cannot behave that way. Averaging over what the learner might hear must give its current price. How should an imperfect learner judge further inquiry, especially if it expects to ask again?

**A useful rule is to retain the starting bid.** Judge an entire plan by how far the final estimates can move the buyer from that fixed starting decision. This protects a buyer from a common error in estimating the value of a lesson. Under uniform prediction error the effect of inaccurate bids can stay bounded independently of the number of opportunities to learn. The probabilities assigned to the lessons themselves still matter.

## Result 192 · Three prices for an imperfect lesson

Consider a finite decision tree with at most $`H`$ opportunities to purchase observations at known nonnegative prices. The customer can stop at any time. At the end, an independently assigned contract and a fresh uniform charge in $`[0,1]`$ are revealed. The contract pays in $`[0,1]`$. Use $`p_h`$ for the vector of true expected payments conditional on history $`h`$ for each possible final assignment. Include any exogenous final grade in the assignment if its distribution is independent of every history. Use the norm whose square is the assignment-weighted average of squared components. Future assignments and their payment law must be fixed across experiments. Observations reveal information, without changing what is being priced. At every available experiment $`a`$,
```math
 p_h=\mathbb E_{P_a}p_{hY},\qquad
 b(h,a)=\tfrac12\mathbb E_{P_a}\|p_{hY}-p_h\|^2 .
```
Here $`P_a`$ is the conditional law of the reply. Under a correct terminal price the expected surplus is $`\|p_h\|^2/2`$. Thus $`b`$ is the expected gross gain of one observation with no further learning.

Write $`u=\hat p_h`$, $`v=\hat p_{hY}`$ and $`\bar v=\mathbb E_{\hat P_a}v`$ for the learner's forecasts. Three common ways of estimating this gain are
```math
\begin{aligned}
 b_{\rm raw}&=\tfrac12(\mathbb E\|v\|^2-\|u\|^2),\\
 b_{\rm change}&=\tfrac12\mathbb E\|v-u\|^2,\\
 b_{\rm center}&=\tfrac12\mathbb E\|v-\bar v\|^2 .
\end{aligned}
 \tag{192}
```
Expectations here use $`\hat P_a`$. The second is the improvement in decisions forecast by the new prices over continuing to use $`u`$. The third differs from the second by removing $`\|\bar v-u\|^2/2`$. The first differs from the third by adding $`(\|\bar v\|^2-\|u\|^2)/2`$. All three agree for coherent prices. Suppose a worthless lesson produces the same future estimate $`u+\epsilon`$ under every reply, on a single contract. The raw estimate credits $`u\epsilon+\epsilon^2/2`$, the change estimate $`\epsilon^2/2`$, and the centered one zero.

Assume all predicted prices are in $`[0,1]`$ componentwise, the error in the indicated norm at every history is at most $`\epsilon`$ and the total variation error in every reply law is at most $`\delta`$. For the centered estimate,
```math
 |b_{\rm center}-b|\le\sqrt{2b}\,\epsilon+\epsilon^2/2+\delta/2.
```
First keep the true law. The root mean squared distance to the nearest constant changes by at most $`\epsilon`$ by the triangle inequality. Squaring gives the first two terms. Changing the law changes the minimum expected half squared distance to any constant in the cube by at most $`\delta/2`$. We assume uniform bounds on the common decision tree, including the prices on any hypothetical branch used for comparison.

## Result 193 · Adding local gains, and its sharp horizon cost

Compute by backward induction with the centered price. Stop for zero, or maximize estimated one-step gain minus the fee plus the estimated expected continuation. Cap that estimated remaining value at $`1/8`$ when passing it back. Choose a maximizing action before applying the cap. This cap is valid for the true problem because, for **any** adaptive plan stopping at $`\tau`$,
```math
 \mathbb E\sum_{j<\tau} b_j
 =\tfrac12\mathbb E\|p_\tau-p_0\|^2\le 1/8 .
 \tag{193}
```
Indeed telescoping the changes in squared prices proves the equality, and each coordinate has variance at most one quarter. The same bound holds starting at any history.

Regret against optimal inquiry and final action, including all fees, is at most
```math
 \epsilon\sqrt H+H\epsilon^2+\tfrac54 H\delta+\epsilon^2/2 .
```
The first three terms pay for the plan. The last is the loss on acting with the estimated final bid.

**Proof.** Compare the true optimal value and the estimated value, then the latter and the true value of the chosen plan with exact final actions. For the first comparison take the true maximizing action, and for the second the estimated one. Each one-sided gap is bounded by expected future positive gap under the true transition plus $`|b_{\rm center}-b|+\delta/8`$. Indeed changing the law inside the capped continuation costs at most $`\delta/8`$. If the estimated value is capped, its shortfall to the true optimum is zero and its excess for the other comparison only decreases. Stopping has zero local error. Iterate along the respective policies. For either trajectory, Cauchy–Schwarz and (193) bound the expected sum of $`\sqrt{2b}`$ by $`\sqrt H/2`$. Apply (192) and add both errors. The terminal loss is the squared cutoff error divided by two.

**The square-root factor can be needed by this rule.** Let a single price start at .5 and move in fair independent steps of size $`w=1/(8\sqrt H)`$ until it has moved at least .25 from the start, then remain fixed. It is a valid price process, for instance of a final ticket whose conditional success probability is the final walk value. Use exact reply probabilities. At each new informative history let the estimate miss the last signed step by $`\epsilon`$ toward its parent, where $`0<\epsilon\le w`$. Each available true lesson is worth $`w^2/2`$ and its centered estimate is $`(w-\epsilon)^2/2`$. At a fee halfway between them, this planner declines even the first lesson, by backward induction. The informed buyer takes every informative step. The chance of reaching the stopping boundary is at most $`Hw^2/(.25)^2=1/4`$ by the variance of the stopped walk. Its expected number of informative steps is therefore at least $`3H/4`$. The regret is at least $`3\epsilon\sqrt H/128`$. This lower bound concerns an agent that **adds local estimates**.

## Result 194 · A fixed comparison avoids that accumulation

Choose once a vector $`r`$ in the payment cube. At every possible stopping point use
```math
 \hat U_h=\tfrac12\|\hat p_h-r\|^2
```
as the value of stopping. Compute the plan with estimated transitions, subtracting all fees, with **no intermediate information bonuses**. Keep the same $`r`$ at every depth. At the eventual purchase still bid $`\hat p_h`$. Taking $`r=0`$ corresponds to the original surplus calculation. Taking $`r=\hat p_0`$ measures prospective improvement over the original policy. Replacing that reference after each new response would change the procedure.

Write $`B=\sup_\pi \mathbb E_\pi\|p_\tau-p_0\|^2/2\le1/8`$. Under the preceding error assumptions the total regret obeys
```math
 \boxed{\ H\delta+
 2\epsilon\sqrt{2B+\|p_0-r\|^2}
 +\tfrac32\epsilon^2.\ }
 \tag{194}
```
Only the reply-law error carries a horizon factor. Setting $`r=\hat p_0`$ makes the bid contribution at most $`2\epsilon\sqrt{2B+\epsilon^2}+3\epsilon^2/2`$, **quadratic on a population with nothing left to learn**. The original surplus calculation also avoids a horizon factor, but its general bound can be first order even there.

**Proof.** For any actual plan,
```math
 \mathbb E\|p_\tau-r\|^2=\mathbb E\|p_\tau-p_0\|^2+\|p_0-r\|^2
```
by the martingale property. Hence with true prices the proposed stopping criterion differs from the original one by a constant independent of the plan. The estimated optimal remaining value always lies in $`[0,1/2]`$ because there is a stop option and fees are nonnegative. Apply the same two one-sided comparisons as before, using this bounded *estimated* continuation. Changing the probability law costs at most $`\delta/2`$ per step in each comparison. Now the sole price error occurs at stopping and is at most $`\epsilon\|p_\tau-r\|+\epsilon^2/2`$. Average and use the preceding equality and Cauchy–Schwarz on each of the two true trajectories. Add the loss of bidding incorrectly at the end.

The advantage on a worthless opportunity is real. In the example after (192), take accurate starting bid $`u`$ and charge half of $`u\epsilon`$ for a lesson with a common upward drift. For small positive $`\epsilon`$ the raw calculation buys the lesson whereas the original-bid comparison declines it. It is coherence of the **true** prices that licenses replacing the objective. The three approximate policies need not be equally good.

## Result 195 · Two uncertainties that planning cannot eliminate

The uniform guarantee for a fixed reference has the correct *worst-case orders* when a decision maker only has these forecasts and fees to plan from.

**Bid error.** Give one fair signal. In two possible models its two true successor prices are $`.5\pm(a+\epsilon)`$ or $`.5\pm(a-\epsilon)`$, for fixed $`a=1/4`$, $`0<\epsilon<1/4`$. Supply the very same middle estimates $`.5\pm a`$ in both. At fee $`(a^2+\epsilon^2)/2`$, buying is worth $`a\epsilon`$ net in one model and loses that much in the other. Even a randomized planner must lose at least $`a\epsilon/2`$ in one, before counting any action error.

**Reply-law error.** Let $`u=\min(\delta,1/(2H))`$. A ticket is worth .5 until a decisive verification, then zero or one equally often. One world never sends a decisive report. The other does so with probability $`u`$ per inquiry until the first success. Supply identical estimates in both worlds, correct conditional prices on the common tree, and a forecast of no decisive report. In the world with no success the off-path prices can be defined to agree. The fee is $`u/16`$. With the real opportunity the expected immediate gain is $`u/8`$ and it pays to continue. Without it every purchase loses the fee.

Let $`N`$ count inquiries on the always-inconclusive path, including internal randomization. In the first world the expected loss is $`u\mathbb E N/16`$. In the other it is at least $`u(H-\mathbb E N)/32`$, since a path remains inconclusive up to any step with probability at least $`1-Hu\ge1/2`$. The larger loss is at least $`uH/48`$. An agent that can refuse all purchases never needs to risk unbounded loss, but the linear dependence on $`H\delta`$ before saturation can be necessary.

**Scope and precedents.** The method prices learning about an unchanged eventual payment. In a changing environment or when doing research creates a new option, the martingale comparison must be re-established. This is an application of standard [values of information, variance accounting and changes of reward](../notebook/P6-C002/reading.md) to inconsistent learned bids. The [registered learner](../notebook/P6-C002/ledger_freeze.md) tests the three local calculations at two steps, without the optional cap. It does not test the fixed-reference theorem at long horizons.

**Checks.** [Run starting_check.py](../notebook/P6-C002/starting_check.py). For 1,200 binary-outcome decision trees with two competing questions at each history and up to five purchases, direct evaluation agreed with the optimal-price expression and all regret bounds held for centered gains and three fixed references. The tests include exact and perturbed transition laws. Walks with 1 through 4,096 available steps in powers of four used at least 97.6% of them in expectation in the lower example. The script also checks the rare-verification loss inequality through all deterministic cutoffs in those horizons.
