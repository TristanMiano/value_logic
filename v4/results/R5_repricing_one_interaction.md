# Buying one joint fact with fewer quotations

A risk-sensitive critic can carry the probability that all $`d`$ tickets pay in the prices of a bundle. When the agent may only include or omit each ticket at one specified stake, it needs every one of the $`2^d-1`$ nonempty subset quotes in the worst case. When it can vary the common stake of the whole bundle, **exactly $`d`$ nonzero quotes suffice**. The savings in number of quotations can demand higher accuracy from each one.

**Operational scale.** Assume a known exponential utility, $`d`$ binary payouts $`I_i`$, risk rate $`\lambda>0`$ and common cash stake $`t`$. A cash-equivalent quote $`c`$ supplies the normalized Laplace quote $`E[e^{-\lambda t S}]=e^{-\lambda c}`$, where $`S=\sum_i I_i`$. Put $`s=1-e^{-\lambda t}`$. For $`0\le s\le b<1`$ with a public maximum stake, this is a polynomial

```math
P(s)=E[(1-s)^S],\qquad P(0)=1,\qquad
[s^d]P=(-1)^d\Pr(S=d).
```

It takes $`d`$ distinct nonzero evaluations to interpolate the leading coefficient in addition to the free normalization. With fewer, a nonzero degree-$`d`$ polynomial can vanish at zero and every queried point while retaining its leading term. The basis $`1,(1-s),\ldots,(1-s)^d`$ parametrizes the count probabilities. Adding and subtracting sufficiently small multiples of the perturbation from a strictly interior count law yields two genuine laws giving identical observations. The same adversary follows an adaptive rule's noiseless answers at that interior law. For the fixed-stake subset alternative, [the subset expansion](R5_utility_in_a_hidden_sum.md) is an invertible transform of the $`2^d-1`$ nonconstant binary moments. Every nonempty subset quote has a nonzero coefficient in the target's unique linear inverse. Omitting any one again leaves an undetectable perturbation of an interior law. These necessities apply to the declared quote menus. An institution offering the all-three indicator directly could answer in one quote.

### The best precision a common-stake panel can buy

Assume each reported $`P(s)`$ has independent *admissible* error up to $`\eta`$, meaning arbitrary errors in that interval may coexist. No distributional independence of the errors is needed. The sharp worst-case local amplification of bounded quote error for the conjunction probability is

```math
A_d(b)=2^{d-1}\left(\frac{1+\cos(\pi/(2d))}{b}\right)^d .
```

Write $`c_d=\cos(\pi/(2d))`$ and $`T_d`$ for the degree-$`d`$ Chebyshev polynomial. The polynomial $`T_d((1+c_d)s/b-c_d)`$ vanishes at zero, is bounded by one, and has leading coefficient $`A_d(b)`$. Perturbing an interior probability law by plus or minus $`\eta`$ times this polynomial gives a common admissible set of answers for all probes, for sufficiently small $`\eta`$. Conversely select the $`d`$ points $`s_j=b(\cos(j\pi/d)+c_d)/(1+c_d)`$, $`0\le j<d`$. They are strictly positive and the polynomial alternates between ±1 there. In the leading-coefficient interpolation formula on these nodes and the known node zero, the coefficient of the datum at $`s_j`$ is the inverse product of its distances with signs to all other nodes, including zero. These signs alternate in the same order. Applying the formula to the extremal polynomial shows the sum of the absolute nonzero-node weights equals $`A_d(b)`$. Interpolation thus attains the bound, and clipping to the probability interval can help for large errors or boundary laws. This is the classical Chebyshev alternation principle with a free normalization at zero, applied to choosing physical stakes. Cash quote error and transformed-quote error use different units.

### The right to reuse the original receipt changes the cost again

With $`d=3,\lambda=1`$ and maximum stake two, the best three cash stakes were .186, 1.002 and 2.000. Their bounded-error amplification was **40.20**. Three equally spaced points on the transformed scale gave 48.73. Seven subset quotes at the maximum stake gave 10.83. A receiver can spend more on quotes to tolerate a coarser individual quote. At $`d=6`$ even the optimal common-stake amplification exceeded 4,420.

To separate rounding from sampling, use the 32 historical analogs to define a known physical law for each of the 23,424 test menus. Budget 96 independent settlement draws, and compare reading one value per draw with repricing each **same retained** draw. If each quote uses its own cohort, with reconstruction weights $`w_j`$ and per-draw standard deviations $`\sigma_j`$, the optimal variance under a real-valued sample allocation is $`(\sum_j|w_j|\sigma_j)^2/96`$. This follows from Cauchy–Schwarz and allocation proportional to $`|w_j|\sigma_j`$. It is an optimistic bound for integer allocations. With retained draws, interpolation holds on each realized binary outcome before averaging. The reconstructed price is exactly the sample average of $`\mathbf1_{\{S=d\}}`$.

| Reconstruction | Separate cohorts, optimal allocation RMS | Reprice the same 96 settlements, RMS |
|---|---:|---:|
| Optimal three stakes for rounding | .6160 | **.02435** |
| Three equally spaced transformed stakes | .8287 | **.02435** |
| Seven maximum-stake subsets | .2390 | **.02435** |

The first column describes the unbiased linear price reconstruction before clipping or shrinkage. The second buys additional evaluations of the same settlement, a genuine institutional resource. The current critic's representation, the later permissible questions and access to the underlying receipt determine whether repricing is an efficient way to obtain the fact. [Interpolation, sharpness and physical sampling calculations](../notebook/P4-R5-C001/stake_queries.py) · [Cash stakes, variances and dimension dependence](../notebook/P4-R5-C001/stake_queries.json)

### Could a different contract make the conjunction cheap?

Yes. If the office can issue a ticket paying $`t`$ on **each missed event**, put $`z=e^{-\lambda t}`$. Its Laplace quote is $`Q=E[z^{d-S}]`$. When all events occur the integrand is one. Otherwise it lies in $`[z^d,z]`$. Therefore the sharp identified interval from one exact quote is

```math
\max(0,(Q-z)/(1-z))\le \Pr(S=d)\le
\min(1,(Q-z^d)/(1-z^d)).
```

At each endpoint mix the all-hits outcome with one miss or all misses as appropriate. If the lower endpoint is zero, a mixture of miss counts alone can have any admissible quote up to $`z`$. In particular $`Q`$ itself overprices the conjunction by at most $`z`$. Raising the maximum stake buys precision with only one kind of physical receipt. The agent needs permission to price missed events under this preference.

We split each of 1,464 earlier analog panels into 16 design and 16 evaluation triples. In each design group, half a pseudocount per binary pattern regularized estimated variances. A linear program selected any unbiased replicating portfolio from 17 offered stake/subset queries, minimizing the sum of absolute coefficients times their estimated observation standard deviations. With 96 integer observations assigned using those estimates, the combined design achieved RMS .2572 on the evaluation laws, compared with .2552 for seven fixed subsets and .6126 for the three common stakes. Directly observing the conjunction gave .02391. For the single missed-event ticket at $`\lambda t=4`$, the mean sharp interval width was .00906 and using the transformed empirical quote directly gave RMS **.02513**, including its bias. At $`\lambda t=1`$ those numbers were .17027 and .20202. The interval is for an exactly known expectation. The RMS figures include sampling 96 independent observations from each evaluation law. A richer menu can buy much more than a more elaborate allocator. The allocator's uncertainty about the file erased its small potential improvement over fixed subsets. [Portfolio fit, integer allocations and single-ticket comparisons](../notebook/P4-R5-C001/failure_ticket.py) · [Measured prices and RMS](../notebook/P4-R5-C001/failure_ticket.json)

**Aim-balance self-review.** The first inverse used seven seemingly necessary quotations. Giving the reasoner control over a genuinely different feature of the contract reduced that count, while pricing measurement accuracy exposed an exponential disadvantage of the new panel. Neither representation decides the resource comparison alone. The relative cost of asking another question about a retained settlement is as important as the number of output values a network can represent.
