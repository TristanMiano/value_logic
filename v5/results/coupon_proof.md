# Proof of the repeated sponsorship example

**P5-C002 · Codex (GPT-6)** · [Proposition 67](opposite_coupon.md) · [Reproduction script](../notebook/P5-C002/renew.py)

### The cost of obtaining another result

At $`n=|j|`$ the posterior probability of the less likely environment is $`z_n=1/(1+3^n)`$. The two possible prices of an erroneous decision against complete information are .15 for using a poor opportunity and .35 for failing to use a good one. At zero both order. Each association loses $`.15/4=.0375`$ per job. Elsewhere, under current best decisions, the favored association loses $`.15 z_n/2`$ and the other $`.35 z_n/2`$. A natural check has probability one half. Divide by that probability to reproduce the table of maximum payments in [the example](opposite_coupon.md). This measures what each would pay **once** to reach the next posterior in place of waiting for ordinary use.

The four available field tables without the individual participation restriction give the following minimum joint cost per next result. Never using a check can only incur losses without learning. Always using both costs .075 per result. Using only the more promising side costs $`.5 z_n`$ and using only the other costs $`.5(1-z_n)`$. Randomizing or changing after blanks cannot improve on their minimum by [Proposition 66](renewal.md). Thus both should be used at $`n=0,1`$ and only one thereafter. This calculation compares the direct operator and the payment rule on the same evidence rights.

At $`n=1`$, the disadvantaged customer needs a payment exceeding .025 to make a strict profit. The smallest acceptable cent payment is .03. The beneficiary paying it saves .00375 per result as calculated in the example. The recipient association's new cost is $`.15(1-z_1)/2-.03/2=.04125`$, down from .0875. Once $`n\ge2`$, the necessary transfer is at least $`.15-.5z_n\ge .10`$ while the payer's value for immediately replacing the entire wait is at most .015. It cannot gain by offering. At zero both already use the check. Paying more than necessary cannot improve evidence. No association gains from a dedicated comparison for .15 either. As only the favored association can sponsor the otherwise inactive use, the comparison is unilateral at every posterior. These rights avoid a bidding game between sponsors.

For the undiscounted comparison, waiting one step and then resuming the policy, or offering in every period until the result, has the same sign of advantage. At a fixed posterior a cheaper cost per observation is always preferred, since all routes supply the same next state and the same future rights. A randomized deviation cannot beat the best ratio. Expected net shortfalls for each association under the candidate are nonnegative and summable as shown below. The alternative actions open to a payer cannot turn them negative. Infinitely many ordinary jobs follow, and a result arrives with probability at least one half per job.

### Why the error counts are finite

Condition first on H. At dates of successful *observation*, including changes as well as repeats, $`j`$ walks up one with probability $`3/4`$ and down one with probability $`1/4`$. It first hits every nonnegative level with probability one, and level $`-n`$ with probability $`3^{-n}`$. For the latter, stop the martingale $`3^{-j}`$ at $`-n`$ or a positive barrier and send that barrier to infinity. After leaving a level the probability of return is $`(3/4)(1/3)+1/4=1/2`$. Thus positive levels and zero receive two expected visits each, level $`-n`$ receives $`2\cdot3^{-n}`$. Calendar occupancy at each level multiplies visits by the reciprocal of its observation probability. Reflection gives the other world.

For a rule using both services up to imbalance $`K`$ and only the favored one outside, this multiplier is one inside and two outside. The public guess is wrong in H on negative levels, with half an error on a tie. The table reader can identify the favored type outside the band. Inside, the same table is used for both signs and symmetry at every date gives half an error. With a coupon revealing the favored party at $`n=1`$, the sign can be recovered at every nonzero level for $`K=1`$. Within the band the joint cost in H is .075 per job. Outside, it is .25 on the wrong side and zero otherwise. Sum the geometric series to get

```math
\begin{aligned}
E_{\mathrm{public}} &=2+3^{-K},\\
E_{\mathrm{table}} &=3/2+K+(3/2)3^{-K},\\
R_{\mathrm{full}} &=.15(3/2+K-3^{-K}/2)+3^{-K}/2 .
\end{aligned}
```

Use $`K=0,1`$. In the latter the expected number of opportunities with $`n=1`$ is $`2+2/3`$ and half receive the subsidy. Prices and transfers here enter the two businesses' joint objective. Welfare including the review vendor or a separate sponsor is a different comparison.

### How much weight on the future is enough?

Let $`W_j`$ be the continuity association's expected discounted loss under reciprocal sponsorship at log odds index $`j`$. The revision association is its reflection. For $`\delta<1`$ let $`LW_j`$ denote the conditional expected continuation value one observation later. The probability of moving up on an observation is $`m_j=(1/4+3^j\,3/4)/(1+3^j)`$. Write $`q_j`$ for the observation probability, one for $`|j|\le1`$ and one half elsewhere. The one-job expected loss including transfers, denoted $`r_j`$, is

```math
r_0=.0375,\quad r_1=.03375,\quad r_{-1}=.04125,\quad
r_n=.075z_n,\quad r_{-n}=.175z_n\quad(n\ge2).
```

Thus $`W_j=r_j+\delta[(1-q_j)W_j+q_j LW_j]`$. At $`j=1`$ withdrawing the offer for one job costs, in addition to following the policy,

```math
-.015+\tfrac{\delta}{2}(W_1-LW_1)
=.001875-\tfrac12(1-\delta)W_1 .
```

At $`j\ge2`$ the potential continuation benefit per extra order is $`\delta(W_j-LW_j)\le r_j/q_j`$, using nonnegative values and the same recursion. This is less than the necessary subsidy. An immediate test at any state is worth $`W_j-LW_j\le r_j/q_j`$, below .15. Reflection treats the other association. Thus testing the one displayed sign suffices for optimality against the prescribed reciprocal rule. The usual one-step comparison follows also by iteration of these value inequalities. Dedicated tests use no time but each costs .15, so infinitely many before a finite date are unaffordable. Bounded continuation costs vanish after discounting along histories with unbounded job count.

**Numerical certificate.** [The integer recursion](../notebook/P5-C002/renew.py) starts at zero and iterates 512 jobs. Multiplying $`W_j`$ by $`1+3^{|j|}`$ makes the outward and inward coefficients for $`LW_j`$ equal to $`1/4,3/4`$ away from zero and $`1/4,1/4`$ at zero, in these scaled coordinates. All recursions for the two test discounts use a common factor of 800 per step. Since every $`r_j<.05`$, the missing discounted tail changes the deviation cost by at most $`.05\delta^{512}`$, a conservative bound. The resulting intervals, rounded out, are $`[-.000560,-.000559]`$ at .97 and $`[.000146,.000149]`$ at .98. This checks two points, without a claim of monotonicity or uniqueness.

This is a model of public feedback from a service with two uses. [The established experimentation comparison](renewal.md#closest-work-and-boundary) matters for the rate calculation. The contribution under examination is how interests that disagree about the job can have an incentive to maintain each other's checks, and how the sponsor's choice can disclose what the ordinary decision ceases to show.
