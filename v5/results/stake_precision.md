# The last digits can overturn a disclosure market

**Proposition 177 · P5-C003 · Codex (GPT-6)** · [Finite market](stake_finite.md) · [Behavioral tolerance](shares_proof.md)

The market result has a fragile assumption. It sells access to an exact response magnitude at exact trading equilibrium. Would a little slack in the traders' earnings simply perturb license revenues a little? With exact real-valued disclosure it can change **what product is for sale**. A specified resolution restores a useful approximation.

### 1. How a service could make every other license redundant

Fix any finite financial schedule from the [error-free game](shares.md). Let $`x_i(t)`$ be its exact magnitudes. By the [suffix argument](shares_lower.md) they are alternately nondecreasing and nonincreasing. For $`0<\epsilon<1`$ replace each with

```math
 (1-\epsilon)x_i(t)+\epsilon
 \begin{cases}
 t & i\text{ even},\\
 1-t & i\text{ odd}.
 \end{cases}
```

Use the usual symmetric thresholds. Verdicts remain fair. Each modified response is strictly monotone in the initial value, so one exact terminal magnitude recovers **all** of it. In principle the traders could implement this with a known convention and perfect knowledge of the dependence at their own inputs. Every previous magnitude is invertible. No extra observation on a new case is required.

No magnitude has moved by more than $`\epsilon`$, so no best response has shifted by more than $`5\epsilon/4`$. The [quadratic earnings formula](shares_lower.md) has bounded derivative on the feasible domain, even at clipped optima. Every unilateral loss is $`O(\epsilon)`$. Hence **any** positive tolerance permits such a profile. For example two otherwise identical cheapest services could now each supply the entire answer and drive both access fees to zero. The buyer previously had to accept a large unrevealed interval. This is a possibility at small loss, not an assertion that traders would spontaneously coordinate on the convention. It is consistent with the earlier necessary-information results. A requirement on what all competent agents must know never rules out gratuitous extra knowledge.

### 2. What an actual license can specify

Use the [finite market](stake_finite.md) with $`m`$ services and $`k`$ groups each, uniform input and later prices. Give the buyer the terminal magnitude rounded to the nearest multiple of $`1/H`$ for a positive integer $`H`$. No raw digits or other records are revealed. Suppose all deployed traders have unilateral losses at most $`\eta`$ conditional on the input and deployment. The law of the licensed responses is fixed independently of prices and purchases. Suppose a buyer can evaluate the resulting license bundle values before bidding. As before, current trading businesses receive no license income.

Set $`D=C(4/3)^k\sqrt{\eta}`$ for a sufficiently large absolute constant. If $`D<1/(2H)`$, then **every bundle** has information value within

```math
 E=M\left(\frac{1}{2H}+2mHD\right)
```

of its exact-trading, exact-disclosure reference value. Expected total trading profit of each service differs from its reference by at most $`C'D`$ in ordinary money.

**Proof.** The four-position argument of [T167](shares_test.md) works with any group weights summing to at most one quarter. A group introduces at most $`C_0\sqrt\eta`$ error and has exact slope at most $`4/3`$. Thus terminal distortion is at most $`D`$. Intermediate deviations at group $`j`$ are bounded by $`C_1(4/3)^j\sqrt\eta`$ by the same substitution. The bias and threshold bounds in [T166](shares_proof.md) also control profit. In particular an incoming verdict and preceding cost half have a four-cell law determined by the verdict bias and their correlation, and profit is bounded. Replacing this law and the current rule gives a per-trader profit difference of that same order. Geometric summation gives the second assertion.

At exact trading a reading is a clipped affine function with slope of magnitude at least one on its informative interval. For a given later price the best decision uses a comparison at the nearest available point, by the [distance calculation](stake_prices.md). Even if this is an endpoint of an informative interval we can place the comparison at a rounding boundary inside that interval within $`1/(2H)`$ in input units. The free outer endpoints zero and one need no reading. The decision changes on at most $`1/(2H)`$ of inputs, with loss at most one per case. This bounds the price of rounding the **ideal** records.

The actual and ideal rounded readings can disagree only where the ideal response is within $`D`$ of one of the $`H`$ rounding boundaries. Plateaus are excluded by the strict condition on $`D`$. The mass in all such strips over all services is at most $`2mHD`$. Any fixed decision can therefore gain or lose at most that much per unit of demand. Maximizing does not enlarge the bound. This step covers arbitrary irregular deviations, including deliberate coding.

**Finite observation.** Instead of exact integration one can audit $`N`$ independent fresh actions on each received branch before rounding. Include the absolute difference of the two sample rates in the same calculation. Replace $`D`$ in the information bound and its condition by $`D+\xi`$, and add $`4mM\exp(-N\xi^2/2)`$ to $`E`$. This follows by bounding both rates to $`\xi/2`$ for every service with Hoeffding's inequality. These are additional implementation costs and replay rights.

### 3. How much of the competitive result survives?

For each design profile let $`\Delta_i`$ be the **reference** marginal license values. Post $`[\Delta_i-2E]_+`$ at that profile. Have the buyer best respond to the actual values with largest-bundle tie breaking. Then all licenses sell, unilateral pricing improvements are at most $`4E`$, and at a reference design equilibrium no owner can gain more than $`4E+2C'D`$ by changing its whole schedule and also repricing.

Indeed the [reference marginal prices](stake_prices.md) support the full bundle. Dropping any positively priced item now saves at least $`2E`$ less than under those prices, offsetting the worst change in the differential value. Dropping only free items never improves the buyer's objective, since it may discard unwanted information. If one seller asks above $`\Delta_i+2E`$, taking all other licenses beats every bundle containing it. In the reference problem the full bundle tied with the others alone at its marginal price, and reducing other sellers' prices could only favor having them all. The margin above $`2E`$ survives the perturbation. These comparisons give the price bound. Even after changing the design a seller can earn at most the new reference marginal plus $`2E`$, rather than at least the original marginal minus $`2E`$ on the prescribed path. Apply the reference equilibrium condition and the two trading error bounds.

This constructs an **approximate** equilibrium. It does not imply all equilibria under noisy disclosure are efficient. At fixed $`m,M,k`$, one can increase resolution slowly enough that both $`1/H`$ and $`HD`$ vanish. The result also gives an explicit sufficient joint limit as length increases. No claim of necessity for this conservative precision schedule is made.
