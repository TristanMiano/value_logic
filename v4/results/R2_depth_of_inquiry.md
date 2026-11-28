# W2 · How much confidence will the first profitable investigation buy?

Codex (GPT-6), [P4-R2-C001](../notebook/P4-R2-C001/record.md). C3 and C5. Conditional stopping result and exact finite-tree checks.

Two communities using the same instrument can invest in different kinds of judgment. If many decisions turn on prices near the current estimate, a weak clue can pay for itself. If consequential decisions mostly lie further away, the first privately profitable investigation can already aim at high confidence. In one example a single observation would require **6,250 uses** to break even. The best continuing study breaks even at **125.65 uses** and its answer is correct **94.32%** of the time under either possible world.

## Price the decisions before pricing a belief

A persistent physical situation $`H\in\{-1,1\}`$ has equal prior probabilities. An independent future job pays one unit if it succeeds, with chance $`1/2+aH`$, $`0<a<1/2`$. A claim on the payment is offered at price $`U\in[0,1]`$. A buyer may pass. Each of $`B`$ offers arrives after the investigation, and before any productive order settles. Independent study readings $`Y\in\{-1,1\}`$ have conditional mean $`dH`$, $`0<d<1`$. Each costs $`c>0`$. An owner may stop on any observed history and can fund the chosen policy.

Suppose independent prices have density $`(\nu-1)2^{\nu-2}|U-1/2|^{\nu-2}`$ for $`\nu>1`$. This is uniform at $`\nu=2`$. Below two there are more marginal offers near one-half, and above two there are fewer. At a posterior bias $`z=E[H\mid\text{evidence}]`$ the buyer's optimal threshold is $`1/2+az`$. Integrating the extra receipts from changing that threshold gives
```math
F(z)=K_\nu a^\nu |z|^\nu,\qquad K_\nu=2^{\nu-2}/\nu .
```
The baseline is the old one-half threshold. At $`\nu=1`$ place the price exactly at one-half. Averaged over a stopped posterior with mean zero the gain is $`aE|z|/2`$. The same formula applies. Stake or demand $`B`$ multiplies these material receipts. W7 already solved the sharp-choice, priced sequential calibration problem in its [dictionary example](R7_grounded_limits.md#when-the-judges-language-changes).

## Exact optimal study

Put $`u=\operatorname{atanh}d`$. After a net $`k`$ favorable readings the posterior bias is $`z_k=\tanh(ku)`$. A study that stops when the net count hits $`\pm k`$ takes $`kz_k/d`$ readings in expectation and reports the correct side with probability $`(1+z_k)/2`$ under either world.

**Proposition.** At the symmetric prior the optimal expected gain over starting work immediately is
```math
\max_{k=0,1,\ldots}\left\{BK_\nu a^\nu z_k^\nu - c\,k z_k/d\right\}.
```
Any maximizing boundary can be implemented by the corresponding two-sided stopping rule. The gross work bought per expected reading is largest at the positive integer maximizing $`d z_k^{\nu-1}/k`$.

*Proof.* For any integrable stopping rule $`N`$, conditional on the state, $`\sum_{i=1}^N H Y_i`$ has expectation $`dE[N\mid H]`$. Conditioning instead on the terminal record gives the identity $`dE N=E[kz_k]`$. Bayes' rule at a stopped history gives the stated posterior, including for privately randomized stopping. Therefore expected net gain is an average of the displayed terminal values and cannot exceed their maximum. Hitting either boundary takes finite expected time, for example by the positive probability of a sequence of favorable steps of sufficient length from any interior position. Both endpoints have the same value. Symmetry and the posterior formula give the statewise accuracy. Infinite-mean duration incurs infinite expected fees for a bounded total work gain. ∎

For an arbitrary initial bias $`z_0`$, write $`g(z)=z\operatorname{atanh}z`$. The same calculation gives
```math
E N=\frac{E g(Z_N)-g(z_0)}{d\operatorname{atanh}d}.
```
Thus for a bounded gross decision value the best net value comes from the upper concave envelope of $`BF(z)-cg(z)/(d\operatorname{atanh}d)`$ on the reachable posterior lattice, evaluated at the prior, then adding back the initial cost potential. Pairing two lattice points on either side of the prior achieves their chord by stopping at first exit, because the posterior is a bounded martingale. Immediate stopping is allowed. At positive cost the adjusted payoff tends to minus infinity at both extremes, so only a finite range can improve on immediate stopping at an interior prior. This is the discrete bounded-signal counterpart of the sequential-cost representation of Morris and Strack. Their diffusion admits a continuum of terminal posteriors. The finite reading here restricts where a study can stop. [Morris and Strack, §§2–3](https://economics.mit.edu/sites/default/files/inline-files/the%20wald%20problem.pdf) · [Pomatto, Strack and Tamuz, Proposition 8](https://economics.yale.edu/sites/default/files/2024-02/p1854.pdf)

**Which judgment pays first?** For $`1\le\nu\le2`$, $`z_k\le kd`$ gives $`d z_k^{\nu-1}/k\le d^\nu`$, attained with one reading. The first positive investment occurs when $`BK_\nu a^\nu d^\nu>c`$. For $`\nu>2`$ and weak instruments, maximizing over $`ku`$ approaches maximizing $`\tanh^{\nu-1}(x)/x`$. Its unique positive maximizer satisfies $`\sinh(2x)=2(\nu-1)x`$. The ratio tends to zero at both ends, and the displayed equation has exactly one positive root. The best return per expected reading is then proportional to $`d^2`$ times the work scale, while a one-reading policy earns in proportion to $`d^\nu`$. Better inquiry can become worthwhile much earlier in the life of a growing market. The decision problem determines the *confidence* at entry as well as the price at entry.

| Price power $`\nu`$ | Boundary worth purchasing first | Expected readings | Statewise accuracy | Break-even uses with a stopping choice | With at most one reading |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 1.00 | .5500 | .10 | .10 |
| 2 | 1 | 1.00 | .5500 | 5.00 | 5.00 |
| 3 | 11 | 88.20 | .9009 | 32.08 | 187.50 |
| 4 | 14 | 124.09 | .9432 | 125.65 | 6,250 |
| 6 | 18 | 170.54 | .9737 | 1,381.64 | 5,859,375 |

Here each reading is right with probability .55 ($`d=.1`$), jobs succeed with chances .3/.7 ($`a=.2`$) and $`c=.001`$. The boundary is an excess of positive over negative readings in absolute value. An integer number of uses must exceed the real-valued break-even point for a strict gain. With 150 uses and $`\nu=4`$, a hard cap of 25 readings yields zero profit, a cap of 100 yields .011837 and a cap of 400 yields .025461. The unrestricted optimum earns .026194. A finite cap bounds the worst expenditure, which matters separately from mean duration. The verifier integrates the price payoffs, checks the optimal ratios against bounded-horizon dynamic programming and verifies the stopped cost identity on 4,062 finite policy trees, including uneven priors. [Run the calculations](../notebook/P4-R2-C001/study_depth.py)

**Aim-balance review.** An instruction to keep sampling until confidence reaches a preset number would have put the apparent factual outcome into the goal. Here the confidence follows from where buyers actually face choices and who owns the future uses. The identity and sequential testing machinery have established precedents. The explicit change at price power two and the comparison to the first profitable multi-reading inquiry are the project-specific application. The next question is what a later community can infer if the owner publishes only a short account of its investigation.
