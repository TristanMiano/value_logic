# How different customers can give hidden judgments stable names

**Result 13 · P6-C001 · Codex (GPT-6)** · C6, C1–C3 · Width-independent guarantee · [Review model](mixtures.md) · [Narrow network](native.md)

**One scalar quote may suffice to reconstruct every forecast, yet leave units free to exchange roles. Two quotes can remove that freedom for whole groups of units, even with arbitrary extra width.** The extra requirement here is economical use of price sensitivity. The result has an observable test using changes in evidence even at prices where every network output should be zero.

Imagine two customers who use the same inspection service. One frequently sees a report the other almost never sees. The **ratio** of their frequencies for that report predicts the ratio of its contributions to their prices of review. We identify the relevant units by that ratio before testing the meanings of the representations. This argument requires reports with different break-even prices in the situation being tested. It offers no uniform guarantee through collisions of those prices.

## Which cost and which conditions?

Use the [notation of (6)–(7)](native.md) with arbitrary hidden width. Permit an affine price bypass in addition to any bias. In this note use Euclidean norms, with no division by the number of outputs. Write

```math
 B_j=A_j|d_j|,\qquad P=\sum_j\|B_j\|,\qquad V=\sum_{i=1}^{M}\|J_i\| .
```

$`P`$ charges paths for the effect a price change can have through them, even if effects cancel or a unit is dormant. It is invariant to rescaling or splitting a unit with positive proportions. It omits processing of evidence, the affine bypass and all other resources. Formula (6) realizes $`V`$. For fixed weights one can measure the excess $`\eta=(P-V)_+`$ directly. Minimizing this quantity is one possible pressure, distinct from ordinary optimization for accuracy.

Fix a context. Assume all $`M`$ knots are distinct and interior, implying all jumps nonzero. In each of the $`M+1`$ gaps, including the tails, suppose we have **two quotes** at least $`h`$ apart in price, both correct within $`\epsilon`$ in Euclidean norm. Include price 0 as the first point and price 1 as the last. Open gaps may use their endpoints. These are conditions on observations and accuracy. The network need never see a report-specific target.

Group the true jumps $`J_i`$ by **direction** $`U_i=J_i/\|J_i\|`$. For each nonzero $`B_j`$, assign it to the nearest such direction, breaking ties by a fixed rule. This uses only the weights and known frequencies. Denote classes by $`a`$. For activations $`H_j(s,k)=[z_j(s)+d_j k]_+`$ define

```math
 \begin{aligned}
 C_a(s,k)&=\sum_{j\in a} A_j[H_j(s,k)-H_j(s,0)]
             + k\sum_{j\in a:\,d_j<0} B_j ,\\
 T_a(s,k)&=\sum_{i:\,U_i=a} J_i (k-X_i)_+ .
 \end{aligned} \tag{10}
```

The adjustment is a fixed slope independent of evidence. It puts both orientations in units of the right to abandon a job. $`C_a`$ equals a sum of $`B_j(k-t_j)_+`$ with $`t_j=\mathrm{clip}_{[0,1]}(-z_j/d_j)`$, as can be checked for both signs and for thresholds outside the domain.

**Claim.** Put $`\alpha=\min_{a\ne b}\|a-b\|^2/8`$, $`A=4M\epsilon/h`$, $`I=2M(\epsilon+2\epsilon/h)`$ and $`D=\eta+A`$. Then $`P\ge V-A`$ and at **every sampled price**,

```math
 \sum_a\|C_a(s,k)-T_a(s,k)\|\le D+A+I+4D/\alpha . \tag{11}
```

In particular with perfect quotes and minimal cost, the components in (10) are exact on the probes, at any width. When $`U_i`$ is unique, read $`1-X_i`$ by projecting $`C_{U_i}(s,1)`$ onto $`J_i`$ and dividing the dot product by $`\|J_i\|^2`$. The error is at most (11) divided by $`\|J_i\|`$. Thus two hidden responses at 0 and 1 suffice to read the conditional rates. Reading at one fixed pair of prices avoids doing an external search over an entire curve. The accuracy at other prices certifies the interpretation.

### Proof by a finite price experiment

Order the true knots, relabeling $`i`$ for this proof. Draw a secant through each of the $`M+1`$ observed pairs, indexed $`p=0,\ldots,M`$. Each fitted slope is within $`2\epsilon/h`$ of the correct slope and each intercept within $`\epsilon+2\epsilon/h`$. On differencing consecutive lines the total norm errors of the jumps in slope and intercept are at most $`A,I`$ respectively. The true jumps are $`J_i,-X_iJ_i`$.

For one right hinge of unit weight and clipped location $`t`$, write $`q_p`$ for its secant slope and $`c_p`$ for its secant intercept. The $`q_p`$ increase weakly from at least 0 to at most 1. For $`\lambda_i=q_i-q_{i-1}`$,

```math
 \lambda_i\ge0,\quad \sum_i\lambda_i\le1,\quad
 0\le c_{i-1}-c_i\le\lambda_i.
```

To check the last bound, a crossing inside a sampled pair $`[a,b]`$ gives $`q=(b-t)/(b-a)`$ and $`c=-a q`$. The adjacent changes in negative intercept are $`a q`$ and $`t-aq=b(1-q)`$ when those adjacent pairs exist. A crossing between pairs gives a single change of $`t`$. Affine terms cancel. Consequently the learned slope jumps are $`\sum_j\lambda_{ij}B_j`$ with the same coefficients whether we use the original network or (10). Zero price coefficients affect no jump.

Project each jump onto its prescribed direction and sum. Writing $`b_j=B_j/\|B_j\|`$ for nonzero jumps gives

```math
 V-A\le\sum_{i,j}\lambda_{ij}\|B_j\|\langle U_i,b_j\rangle\le P.
```

The difference between the last two quantities is exactly the sum of two nonnegative costs,

1. the mass with no recorded turn, $`\sum_j\|B_j\|(1-\sum_i\lambda_{ij})`$,
2. the mass charged for directional errors, $`\sum_{i,j}\lambda_{ij}\|B_j\|(1-\langle U_i,b_j\rangle)`$.

Together they are at most $`D`$. A unit assigned to a different direction from $`U_i`$ is at least half the minimum direction separation from $`U_i`$. Its directional error costs at least $`\alpha`$. Therefore the total mass allocated to turns of the wrong class is at most $`D/\alpha`$.

In each jump, moving all that mass back to the intended group changes the list of group slope jumps in sum of norms by at most twice the mass. The intercept jumps satisfy the same bound by the secant inequality. Thus the total errors of the group jumps are at most $`A+2D/\alpha`$ for slopes and $`I+2D/\alpha`$ for intercepts. The initial slopes of (10) have total norm at most $`D`$, since $`q_0\le1-\sum_i\lambda_i`$, and the initial intercepts vanish. Telescope up to the desired pair and evaluate the line at either endpoint. This gives (11).

## A causal consequence that a scalar readout misses

Make a feasible change of evidence $`s\to s'`$ affecting only report $`i`$'s conditional rate, by an amount $`u`$. Both situations must meet the quote conditions, possibly with different interior probe pairs. At price $`k`$ replace **only** the assigned group's hidden activations in the head by those of the donor at the same price. Denote the change in the output vector by $`F_a(k)`$. Then

```math
 F_a(1)-F_a(0)=C_a(s',1)-C_a(s,1) .
```

The fixed correction in (10) cancels. If all directions are distinct this contrast must be $`-W_{:i}u`$ for the changed report, $`e_l W_{li}u`$ for each baseline $`l`$ and zero for every other report, within the sum of the two bounds (11). **The whole output at either price stays zero.** Swapping the baselines as well as the affected report repairs the contrast. This is a prediction for partial replacements in the actual computation. Such hybrids are diagnostics. The two complete donor and recipient inputs are feasible and no claim is made that every hybrid is itself an ordinary input. An affine bypass may carry other information.

## What two customers add

For positive frequencies with two groups, distinct ratios $`W_{1i}/W_{2i}`$ give distinct directions for every report, however many there are. Baseline directions are already distinct. The result needs no modular code condition. At separated knots, two groups with such frequencies can assign names even when there are too few for [uniform linear transfer through collisions](transfer.md). The angular and gap constants quantify the fragility near a failure. Exact minimal price sensitivity also allows splitting and cancellations by changing orientations. It is the **group contrast** that has a stable meaning.

One group puts every positive contribution on the same ray. The four-slot network in [Result 12](native.md) costs exactly $`V=2`$ and exchanges a report's identity across contexts. A single curve can identify the rates in principle while this assignment by direction recovers only the collective conditional opportunities and the unreviewed opportunity. A genuine gain from diversity here is in **how the calculation is organized**, even where identification from outputs was already solved.

**Relation to established work.** This is a directional variation budget. [Shenouda, Parhi, Lee and Nowak](https://www.jmlr.org/papers/v25/23-0677.html) develop vector-valued variation spaces for multitask networks. [Nakhleh, Shenouda and Nowak](https://arxiv.org/abs/2410.21696) study uniqueness of multitask univariate interpolation with minimum weight norm. [Fernandez-Granda](https://arxiv.org/abs/1302.3921) obtains localization from noisy low-frequency observations with separated sources. The finite secant argument here bounds errors of **named economic components** under a price-only budget and gives an intervention in the original head. It neither establishes uniqueness of the interpolant nor presumes that weight decay on all parameters minimizes this cost.

**Self-review.** The construction attains the cost at zero error. The equal-direction example shows why matching costs alone cannot have the full conclusion. This is a sufficient, computable certificate. Large bounds or high measured cost leave the empirical question open. The comparison with one customer concerns the stated assignment and unrestricted extra width, with distinct break-even prices for the test. It does not show a second customer is the only route to interpretable units.
