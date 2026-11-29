# When is the previous judge's default worth looking up?

A successor sees a transaction and can pay for its missing context. Knowing that the judge passed up a job is one thing. Knowing that the judge *had planned to take it until an inspection changed its mind* is more informative. The incumbent's reason for inspecting, and the incoming judge's reason for asking, can both be modeled using their own next decision.

Use the binary capability, unit claim, prior $`p`$, test accuracy $`s`$ and posteriors $`p_-,p_+`$ from the [paired-use construction](R4_signed_changes.md). Here actual jobs have a random price $`T`$. Buying with conditional capability probability $`q`$ pays $`q-T`$ in expectation. Each new judge also draws a private per-inspection cost $`C`$. Both draws are independent of state given the public history. Ask first whether it sees its trade price before deciding to inspect. Let $`\Delta(p,T)`$ be the triangular information value on $`[p_-,p_+]`$. If the price is visible the judge inspects when $`C<\Delta(p,T)`$. If the price comes later it inspects when $`C<E_T\Delta(p,T)`$. Each acts optimally on the best evidence it actually has.

For a uniform price and uniform fee on $`[0,c_0]`$ with $`c_0\ge(2s-1)/4`$, both arrangements buy tests with **exactly the same probability at every common prior**,
```math
a=\frac{(p_+-p_-)(2s-1)p(1-p)}{2c_0}.
```
Seeing the price first directs each purchase to a decision it could change. The expected private improvement after fees is $`E[\Delta^2]/(2c_0)`$ with advance price and $`(E\Delta)^2/(2c_0)`$ with late price. The difference is nonnegative and can be strict.

## Speed of learning from recurrent decisions

To state the rate, near the good endpoint put $`\epsilon=1-p`$. Suppose the density of prices at $`1-x`$ lies between positive multiples of $`x^{\beta-1}`$ for small $`x`$, and $`F_C(c)`$ lies between positive multiples of $`c^\gamma`$ near zero, with $`\beta,\gamma>0`$. Impose the corresponding conditions near price zero for the bad endpoint, and positive probability in all relevant interior price and cost ranges. The laws, signal quality, decision rule, filing opportunities and clocks are known. The following table gives the exponent $`k`$ for the one-date Kullback–Leibler information under the true state, of order $`\epsilon^k`$ at the good endpoint. It also gives the almost-sure long-run rate there, $`\log(1-p_t)/\log t\to-1/k`$. This is a pathwise posterior rate, with no assertion of the same exponent for mean errors. A comparable statement uses $`p_t`$ near the bad endpoint.

| Public record | Test bought before seeing price | Test bought after seeing price |
|---|---:|---:|
| Actual test, if purchased | $`\gamma(\beta+1)`$ | $`\beta+\gamma`$ |
| Signed decision reversal, or actual decision and default | $`\beta+\gamma(\beta+1)`$ | $`\beta+\gamma`$ |
| Actual decision alone | $`\beta+2\gamma(\beta+1)`$ | $`\beta+2\gamma`$ |

**Why these exponents appear.** The prices at which a test could change the decision lie within a window of width comparable to $`\epsilon`$ at distance comparable to $`\epsilon`$ from one. Their probability is of order $`\epsilon^\beta`$. In a fixed central fraction of each side the test is worth order $`\epsilon`$. Before seeing the price, purchase probability is of order $`\epsilon^{\gamma(\beta+1)}`$. After seeing it, purchase probability is of order $`\epsilon^{\beta+\gamma}`$, and every purchaser is in that window. Write $`L,R`$ for the masses who both purchased and have prices in the left and right parts of the window. Each is of order $`\epsilon^\beta\epsilon^{\gamma(\beta+1)}`$ in the first timing and $`\epsilon^{\beta+\gamma}`$ in the second. A paid raw sign carries constant conditional state information. Each kind of signed reversal is a rare category of mass of order $`L`$ or $`R`$ with a fixed nonunit likelihood ratio. Its occurrence alone gives information of that order, and the common category contributes at most the same order.

The probability of refusal is of order $`\epsilon^\beta`$ in both states. Its difference across states is exactly $`(2s-1)(L+R)`$. As that difference is small relative to the baseline, Bernoulli divergence is of order $`(L+R)^2/\epsilon^\beta`$ by Taylor expansion. This gives the last row. Asking only about the default of a *minority action* also has the second row's exponent. It isolates a reversal in the rare direction with fixed likelihood ratio, and is less informative than transmitting both fields throughout. An unsigned flag that says only “changed” can be useless. At even prior with symmetric prices the two opposite reversals cancel exactly in that flag; the posterior stays at one half indefinitely.

**From one-date information to a long-run rate.** Under the joint prior the public posterior is a bounded martingale. On any compact interior interval the expected squared update is bounded away from zero for each tabulated channel under the stated regularity (for example continuous positive interior price density and cost CDF). Summable expected squared updates rule out an interior limit. Calibration then forces the limit to be one under good and zero under bad. Under good, let $`I_t`$ be predictable one-step divergence and $`A_n=\sum_{t<n} I_t`$. Public log odds are the initial value plus $`A_n`$ plus a martingale. All one-step likelihood ratios are bounded above and below by the raw sign ratios, since the extra randomness is state-independent and each channel observes at most one test. On this compact ratio interval the scalar inequalities for relative entropy bound the conditional second moment of the log increment by a constant times $`I_t`$. For example $`x(\log x)^2/[x\log x-x+1]`$ has a finite continuous extension at one. On finite total $`A_n`$ the martingale has a finite limit by localization, incompatible with infinite true log odds. On divergent $`A_n`$ its ratio to $`A_n`$ tends to zero, by square-summability of the increments normalized by $`1+A_{t+1}`$ and summation by parts. Thus log odds are $`A_n(1+o(1))`$. The established information orders give $`I_n=\exp[-(k+o(1))A_n]`$. For arbitrarily small $`\eta>0`$, bounding the increments of $`\exp[(k+\eta)A_n]`$ below and of $`\exp[(k-\eta)A_n]`$ above by positive constants yields $`A_n/\log n\to1/k`$.

## A successor can decide where to spend verification money

After seeing its predecessor's action, the incoming judge can pay to look up the authenticated default. It pays *before* seeing the price and inspection cost of its own new task. It then faces a normal job, sees its price, and can buy its own reading. Its entire one-task value under uniform draws is
```math
V(p)=\frac{p^2}{2}+\frac{(2s-1)p(1-p)a}{3}.
```
The first term integrates the optimal uninformed trade. The second follows by integrating the **square** of the triangular inspection value over the possible prices and then integrating the positive gain over fees. Conditional on the inherited action $`A`$, lookup is worth $`E[V(p_{A,D})\mid A]-V(p_A)`$, where $`D`$ is the previously registered default. Purchase strictly when this exceeds the quoted field price. The next date starts at the posterior actually obtained. This composition includes the successor's option to buy its own subsequent inspection.

With $`s=.75,c_0=.125,p=.90`$, a default is worth **.0008993 after refusal** and **.00002117 after approval**. A fee .00025 therefore buys the context of refusals only at that prior. At .99 both are worth less than the same fee. A model that charges for every old test in perpetuity would miss the incoming judge's own stopping choice.

| Archive when judges see their price first | Mean opportunities to first 90% ruling | Expected paid primary reads to exit, estimated | Mean default lookups |
|---|---:|---:|---:|
| Raw outcome of each purchased reading | 17.06 | 3.20 | — |
| Transaction alone | 132.36 | 17.61 | 0 |
| Context of minority action only | 74.24 | 9.21 | 16.73 |
| Buy a default if worth .00025 | 49.11 | 6.48 | 28.27 |
| Context of every action | 53.25 | 7.10 | 53.25 |

The [exact channel and seeded simulation](../notebook/P4-R4-C001/inquiry_receipts.py) checks both kinds of information and integrates one-date payoffs. Each finite row simulates 1,800 runs conditional on good until either directional posterior first reaches .90. All finished before the 25,000-date cap. Primary reads are estimated by summing predictable purchase probabilities along those runs. The frequency of correct exits ranges from .894 to .927 across the rows. Overshoot and the next judge's behavior differ across archives, so a shorter mean time to the first crossing does not alone rank their welfare. Buying before seeing the job price kept exactly the same raw-channel law, but raised transaction-only mean time from 132.36 to 1,051.85 opportunities.

W2 priced information under declining relevance and sensitivity, including the difference between an upward-revision bit, a trade and a paid test. The present contrast keeps signal quality fixed, changes *when the judge knows its use*, and prices retrieving an actual predecessor's default. Public choice, rare favorable stakes and the speed of social learning have strong established models. The new application is the joint comparison of these interfaces at the same privately optimal acquisition frequency and the pricing of context by the next decision-maker. [W2's privately funded investigation](R2_inherited_studies.md) · [Goeree, Palfrey and Rogers](https://haas.berkeley.edu/wp-content/uploads/cascade.pdf) · [Ali on costly information](https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/2/100983/files/2023/07/AliHerdingCostlyInfoJET.pdf) · [Hann-Caruthers, Martynov and Tamuz](https://arxiv.org/abs/1707.02689)
