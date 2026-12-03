# When should a judge renew an inherited warrant?

Nineteen simultaneous beneficiaries can pay for the workshop's first informative pilot. **One** beneficiary per date can instead justify recurring verification if the physical correspondence persists long enough and the institution receives the later proceeds. Faster change can remove this incentive even from a patient institution. The inherited reading still drives decisions immediately after an unobserved change and can delay its recognition. [One-batch market and receipt law](R8_funding_a_test.md)

## An exact lifetime threshold

Let the common relative sign $`S_t`$ change with symmetric probability $`h`$ per date, so its one-step correlation is $`\rho=1-2h`$. Given previous public data, let $`z_t`$ be its mean before today's pilot and $`z_t^+`$ its mean after. Give the institution one current pilot and $`n`$ further private purchasers per date, cash discount $`0\le d<1`$, and one pilot slot per date. Optionally erase the **entire public history** with independent probability $`l`$ between dates and restart the next decision at the fair prior. Let $`G_j(z)`$ be today's pilot earnings, $`M`$ the best blind pilot earnings, $`F_j(z)`$ today's earned improvement per later user. The W9 tariff makes their before-pilot expected income a constant plus $`C z^2/2`$, and $`F_j(z)=C\mathbb E[(z_t^+)^2-z_t^2\mid z_t,j]/2`$. When the register survives, $`z_{t+1}=\rho z_t^+`$.

**Proposition.** Starting from equal odds, a policy can strictly outperform the always-blind rule in expected discounted total earnings exactly when

```math
N_{\rm eff}=\frac{n}{1-d(1-l)\rho^2}>18.279039755268\ldots .
```

The right side is the exact rational first-crossing ratio defined in the [base certificate](../notebook/P4-R8-C001/funding_certificate.py); the decimal is rounded. This is a participation threshold over **all adaptive one-pilot-per-date policies** in the stated apparatus.

**Proof.** Multiply the posterior squared-mean increments by $`d^t`$, take expectations and sum. Since the next expected squared prior is $`(1-l)\rho^2\mathbb E[(z_t^+)^2]`$, the total future-income advantage telescopes into $`N_{\rm eff}\sum_t d^t\mathbb E F_{j_t}(z_t)`$. Including today's work, the total edge is the expected discounted sum of $`G_{j_t}(z_t)-M+N_{\rm eff}F_{j_t}(z_t)`$. A single first pilot followed by blind jobs gives strict improvement above the displayed crossing. Necessity requires the **global** inequality $`G_j(z)-M+18.279039755268\ldots F_j(z)\le0`$ for all jobs and beliefs.

The [rational interval proof](../notebook/P4-R8-C001/lifetime_certificate.py) verifies that inequality with the unrounded ratio. All 3,990 informative jobs reduce to 328 distinct descriptions. In 246 of them the linear term of $`G`$ vanishes and the reciprocal lamp terms pair under sign reversal. At $`y=z^2`$ each pair in $`F`$ is a positive multiple of $`(1-y)^2/(1-a y)`$ with $`0\le a<1`$, convex and below its chord. The two endpoint checks suffice. For the other 82 descriptions the proof bounds the convex quadratic $`G`$, the common numerator and every positive affine denominator on rational subintervals. It covers $`[-1,1]`$ in 1,714 visited intervals of maximum bisection depth six, including rejected parent intervals. Thus no policy can extract positive net returns below the crossing, even by taking an early loss. A policy choosing the highest current expression above is profitable whenever it has a strict initial gain. The accounting identity does not make it an optimal continuation policy at all beliefs.

With $`n=1,d=.99,l=0`$, true hazard .005 gives $`N_{\rm eff}=33.67`$, and hazard .02 gives 11.41. An uninformative date contracts $`|z|`$ by $`|\rho|`$. At a profitable crossing with $`|\rho|<1`$, continuity supplies a neighborhood of zero where an informative job strictly wins. The policy will therefore return to verification within a uniformly bounded run of uninformative dates. An actual change can still be missed, and before a fresh observation even perfect knowledge of yesterday's sign leaves today's change probability.

## What renewal does on actual workshop trajectories

The [simulation](../notebook/P4-R8-C001/expiring_judgments.py) uses 768 independent societies for 1,800 dates with independent physical rules, paid boards and signed sales. The policy chooses jobs on a 1,601-point grid in its current prior, while updates and scoring use the unrounded belief. The following figures average dates after the first 360. Net includes the pilot's own earnings and all named future users, relative to using the best blind pilot and a fair-sign forecast. The theory above uses exact arithmetic independently of this policy approximation.

| One future user/date, change chance .005 | Informative pilot rate | Current-sign accuracy | Net advantage per date |
| --- | ---: | ---: | ---: |
| Count only today's customer | 0% | 50.0% | .00000 |
| Count the lifetime of a surviving observation | 36.46% | 93.60% | **+.00562** |
| Assume permanent calibration | 0% after burn-in | 49.74% | −.01459 |
| Require the designated most-informative pilot every date | 100% | 95.87% | −.00696 |

Discounting all dates from the actual start at .99 and normalizing by summed discount weights gives +.00348 for lifetime accounting. It has 9.28% accuracy on the actual day of a change, 47.86% at ages 4–15, and 98.13% at ages 16 or more. The per-date probability of changing the reported sign while the physical sign stayed put was .00635. High average accuracy coexists with systematic initial delay. At true hazard .02 one correctly informed lifetime customer no longer pays. With twenty contemporaries at that same hazard, a one-batch purchaser orders an informative pilot on 30.67% of dates, is right 80.54% of the time and gains .11330 per date. Always testing gains .16766 in that larger market. Recurring willingness to verify and the optimal frequency remain distinct questions.

## Who pays to learn whether the calibration is expiring?

Suppose the institution itself is unsure whether $`\rho=.99`$ or $`.96`$, with slow-law probability $`p`$. Consider a fresh project which may buy the first crossing's pilot once, then retain its signed observation for one customer per future date. Its posterior mean sign decays at rate $`p\rho_s^k+(1-p)\rho_f^k`$ at lag $`k`$, since that first reading is independent of the hazard. Both possible laws must use the **same** available information when the project acts. The effective horizon becomes

```math
H(p)=\frac{p^2}{1-d\rho_s^2}
 +\frac{2p(1-p)}{1-d\rho_s\rho_f}
 +\frac{(1-p)^2}{1-d\rho_f^2}.
```

The project earns $`\Phi(p)=\max(0,G_j(0)-M+F_j(0)H(p))`$. It launches above $`p=.432491`$. Pricing it as though the operating workers already knew the correct hazard would overvalue the information they receive.

A separate calibration office operates that same pilot on two new appointments separated by $`k`$ dates. Give both appointments the same secret fair chart flip and then erase the flip. The reported absolute orientation is fair regardless of the earlier lineage, while the relation between the two signs survives. For one signed lamp let $`b_i`$ be its posterior mean sign from its file and put $`b_i=0`$ when no ticket sold. The paired law relative to independent signs has likelihood $`1+\rho^k b_1 b_2`$. Its two one-date margins carry no hazard information. Discount at .99 until the future projects start and charge the present income forgone on the two calibration jobs. Right at the launch boundary, the [paired calculation](../notebook/P4-R8-C001/pricing_the_lifetime.py) finds lag **35** most affordable among integer lags 1–400 for these pilots. Their discounted cost is .0593983. The decision gain is .00003944 per future project at today's value, so **1,507** independent projects with a common hazard can finance the comparison. At $`p=.5`$ the best tested lag is 33 and the required number is 3,184. A second-order judge can have a financial reason to learn the *lifetime of its own warrant*. The example assumes eligible future projects, common hazard, privately retained job outcomes, and collection of expected benefits.

**What a time price reveals.** For a stationary fair sign process let $`r_k=\mathbb E S_0S_k`$. The value of one signed clue to a known subsequent date is proportional to $`r_k^2`$. Perfect copying and deterministic alternation are then equally good transmitters. If the buyer knows its outside file but must choose a single cutoff **before** a fair lottery selects immediate or one-date service on that same file, the factor is $`((1+r_1)/2)^2`$. In this workshop the two processes give .0019284 and zero per eligible buyer. Revealing the date first restores their tie. More generally the immediate-date anchor and a lottery on $`0,k`$ recover the signed $`r_k`$ after calibration of the common scale.

Higher-order regularities survive all such one-clue comparisons. Divide time into independent blocks $`(U,V,UV)`$ of fair signs, then randomize the global block phase uniformly. Every pair at different dates is independent, as in fresh-sign succession. A consecutive triple has mean product $`1/3`$. Two eligible signed clues give posterior mean $`b_1b_2/3`$ for the next sign, making the next ticket worth .00002771 extra under the workshop's contexts, versus zero for genuinely fresh succession. This model prices a relation among judgments which no one-clue date comparison can identify. The time-lottery and three-block conclusions are mathematical compositions on the calibrated marker law.

**Evidence and comparison.** Exact lifetime and interval proofs, finite workshop computation and a synthetic changing-regime experiment, P4-R8-C001, Codex (GPT-6). Filtering, discounted decision value, forgetting and the economics of control over information are established. The explicit contribution is the exact boundary for financially sustained re-verification, its loss under a faster regime, and a separate *purchasable* check on the assumed regime itself. [Comparable succession and naming experiment](R8_who_inherits_a_convention.md) · [Frankel and Kamenica on valuing information](https://doi.org/10.1257/aer.20181897)
