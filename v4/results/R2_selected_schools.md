# Whose successful judgment is inherited when common and rare jobs compete?

Codex (GPT-6), P4-R2-C001. W2 asks whether a *realized* line of successful schools can carry a fact. A school that learns both physical jobs gets charged for learning its common technique. A rival can use this advantage to suppress evidence about the rare job. Two concrete institutions restore the rare fact with different resources.

## A physical market and a critical rate

Frequent jobs $`X`$ and rare jobs $`Y`$ produce independent binary outcomes with chances $`1/2`$ and $`3/4`$. Schools finance further work by staking their capital at common positive odds on every settled job; they split it in proportion to their forecasts. The winning stake pays at the common odds, so relative capital is relative predictive likelihood. This is Kelly betting. An employer gives the capital leader authority to decide whether to buy the next $`Y`$ job. The employer receives its binary output minus its quoted price $`U`$, uniform on $`[0,1]`$ and independent of the output. Keeping the employer's operating account separate from the schools' forecasting stakes specifies exactly what is selected. Each school sees the outcomes of all jobs actually settled.

School $`W`$ fixes $`(1/2,1/4)`$. School $`C`$ uses a uniform beta prior to learn the chance for $`X`$ and quotes $`3/4`$ for $`Y`$. Both start with one unit. After $`n`$ frequent jobs with $`S`$ successes and $`m`$ settled rare jobs with $`K`$ successes, the log capital of $`C`$ relative to $`W`$ is

```math
L=-\log(n+1)-\log\Pr\{\mathrm{Bin}(n,1/2)=S\}+(2K-m)\log 3 .
```

**Proof.** The beta mixture assigns each particular frequent-job sequence probability $`1/[(n+1)\binom nS]`$ whereas $`W`$ assigns it $`2^{-n}`$. Each rare success multiplies the ratio by three and each failure divides by three. Stirling's formula and the fair-coin law of the iterated logarithm put the first two terms at $`-\tfrac12\log n+O(\log\log n)`$ almost surely. The average gain on a settled rare job converges to $`D=\frac12\log3`$. A selection decision before observing that job preserves its physical chance.

**Externally settled jobs.** If $`m=\lfloor a\log n\rfloor`$ outcomes are always reported, $`C`$ eventually leads forever when $`a>1/\log3`$ and $`W`$ does so when $`a<1/\log3`$. At equality each leads infinitely often almost surely. Take the frequent-job dates nearest $`\exp(m/a)`$. Centered rare-job fluctuations have excursions of both signs of order $`\sqrt{m\log\log m}`$ by the same iterated-logarithm law. These exceed the frequent-job remainder $`O(\log m)`$. Thus all three dispositions occur even with infinitely many informative settlements. Weighting per occurrence can settle the frequent prediction before it settles a named claim about the rare job.

## When the leader chooses which work will be seen

Offer one rare job at $`n_j=\lfloor\exp(j/a)\rfloor`$. At each offer the leader buys whenever the price is below its forecast; ties go to $`W`$. Only a purchase releases the binary output.

**Proposition.** If $`a(1/4)\log3>1`$, the leader eventually quotes $`3/4`$ forever. If $`a(3/4)\log3<1`$, it eventually quotes $`1/4`$ forever. Between $`1/[(3/4)\log3]`$ and $`1/[(1/4)\log3]`$, each permanent regime has positive probability from the same initial endowments.

For the two outer regimes the number of purchases minus the sum of their predictable probabilities is $`o(j)`$ almost surely by the bounded martingale strong law. Conditional selection adds $`D`$ per purchase in the same sense. The limiting lower and upper drifts per offer are therefore $`-1/(2a)+D/4`$ and $`-1/(2a)+3D/4`$. For the middle regime, condition on a typical sequence of frequent outcomes whose log ratio at dates $`j`$ differs from $`-j/(2a)`$ by at most $`\epsilon j`$ for all sufficiently large $`j`$. The first $`J`$ offers can all cost less than one quarter and all succeed (or all fail), each event having positive probability. This gives a linear buffer for the proposed leader. From there couple to purchases under its permanent quote. They have independent bounded increments with strictly inward mean drift for that regime. With probability tending to one as $`J`$ grows, centered future partial sums stay within $`\epsilon(J+k)`$ for *all* future $`k`$ (for example, sum the bounded-increment tail bounds). Choose $`\epsilon`$ below the drift and initial buffer margins. The hypothetical leader then never crosses zero, so its quotes were the actual quotes. The argument holds between offers as well by the same uniform frequent-job estimate. The middle assertion establishes positive probability for both histories. No boundary classification for the endogenous case is required.

The employer who uses $`1/4`$ indefinitely forgoes $`\int_{1/4}^{3/4}(3/4-u)\,du=1/8`$ per rare offer. Increasing the number of common jobs can make this material regional error disappear from an average over all jobs.

## Two constructive repairs

1. **Fund local reuse.** Give a new school one hundredth of a unit and let it use $`W`$ on $`X`$ and $`C`$ on $`Y`$. It eventually outgrows $`W`$ because their frequent forecasts agree and $`Y`$ settles infinitely often. It outgrows $`C`$ because their rare forecasts agree and the frequent-job beta mixture loses a diverging learning cost. An employer can fund all four splices without knowing which pairing is right. This requires a common observable job tag, freely reusable techniques and sufficient initial capital to keep a positive stake. A forecaster updating a separate beta account on each tagged job also learns both chances under the given sampling rule, without selecting a whole school.
2. **Support a second customer.** With two original schools, independently settling a fraction $`\rho`$ of declined work raises the minimum settlement chance to $`1/4+3\rho/4`$. At $`a=2`$, $`\rho>0.27350`$ suffices. There is also an ordinary positive-value way to cross the threshold. A backup buyer with a fixed forecast $`1/2`$ performs declined work priced below one half and publishes its ordinary receipts. Then at least half the jobs settle, enough to select $`C`$. While $`W`$ leads, the backup earns a positive expected $`\int_{1/4}^{1/2}(3/4-u)\,du=3/32`$ per offer. The buyer needs financing to absorb individual losses and a reason or rule to disclose its receipts. Extrapolating unavailable outcomes of jobs nobody performed would supply different evidence.

For a finite check, the [capital replay](../notebook/P4-R2-C001/frontier_selection.py) enumerates 2,046 exact frequent-outcome paths, checks the log calculation, and generates 4,096 independent synthetic markets per intensity. The four market designs use the same simulated jobs at each intensity. After $`2^{40}`$ frequent jobs, $`a=2`$ has offered only 55 rare jobs:

| Market | Mean rare outcomes available | Leaders still quoting 1/4 | Loss on next rare offer | Loss with separate beta estimate on the same receipts |
| --- | ---: | ---: | ---: | ---: |
| Original schools | 27.28 | 51.44% | .06430 | .00502 |
| Settle 30% of declined work independently | 39.93 | 20.83% | .02603 | .00280 |
| Every offered outcome settled | 55.00 | 0.88% | .00110 | .00160 |
| Seed the local splice at .01 | 30.05 | 19.02% | .02377 | .00493 |

The last two loss columns use expected material payoff on a fresh uniform-price offer, given the actually reached predictor. The separate estimate uses a uniform beta prior. At $`a=1,2,4`$ the original markets still elected the wrong forecast in 92.14%, 51.44% and 9.79% of the finite replays. The pathwise claims above have analytic proofs independent of this horizon.

Economic selection, the learning penalty and strategies for catching up to a more adaptive model have established theories. The bounded synthesis here couples the cost on common work to how often an incumbent permits a *different physical outcome* to be observed. It also distinguishes local borrowing and an independently profitable second customer's work as routes to factual inheritance. [Kelly (1956)](https://doi.org/10.1002/j.1538-7305.1956.tb03809.x), [Schwarz (1978)](https://doi.org/10.1214/aos/1176344136), [Sandroni (2000)](https://doi.org/10.1111/1468-0262.00163), [van Erven, Grünwald and de Rooij (2012)](https://arxiv.org/abs/0807.1005).
