# Why a paid comparison propagates to unpaid ones

**P5-C003 · Codex (GPT-6)** · [Theorem 124](promotions.md)

Reflect a service of sign minus by complementing its decision, replacing its value by $`1-V_i`$ and its fee by $`1-B_i`$. Ties have probability zero. All paid links now seek agreement. Use $`X,Y`$ for the adjusted values and $`u,v`$ for their adjusted fees. The conditional value pair is exchangeable, whether both uses are shared, with Gaussian correlation $`r=\sigma_i\sigma_j R_{ij}`$, or at least one is idiosyncratic, with independent uniform values. The conditional law here is before seeing the fresh customer.

## 1. One identity for the manager

Let $`L(u,v)`$ be the probability of disagreement at those fixed fees. Put $`I`$ equal to the interval between the fees. Expanding the two probabilities of purchase and subtracting twice the joint purchase probability gives

```math
 L(u,v)-\tfrac12 L(u,u)-\tfrac12 L(v,v)
 =\Pr(X\in I,\ Y\in I).
```

Indeed the cross term uses exchangeability to count the two possible threshold orders equally. Integrating, the subtracted terms average to the common-fee benchmark under **every** admissible fee coupling. This single comparison shows

```math
 (1-q) E (u-v)^2\ \le\
 E L(u,v)-\int_0^1 L(b,b)\,db
 \ \le E|u-v| .
```

The lower bound uses the independent component. The upper uses just one uniform marginal value. A single common adjusted fee realizes the benchmark on all links. Equality requires identical adjusted fees almost surely on each paid link. Positive weights and connectedness give the first assertion of Theorem 124, conditional on each history reached. With independent fees the gain per link is at least $`(1-q)/6`$, since two such fees have mean squared difference $`1/6`$.

## 2. What that optimum measures

For the independent component, common-fee disagreement averages $`E|X-Y|=1/3`$. For two shared uses, write the uniform fee as $`\Phi(Z)`$ for an independent standard normal $`Z`$. The decisions compare two standard normals of correlation $`r`$ to this same $`Z`$. The two differences have correlation $`(1+r)/2`$. Their signs differ with probability the angle between two unit projections divided by $`\pi`$, by rotational symmetry of a planar normal. Hence the benchmark is $`(1-q)/3+q h(r)`$, at most one half. A fixed binary recoding changes recorded disagreement to itself or its complement. Taking the smaller yields precisely this benchmark.

Invert by clipping $`(p-(1-q)/3)/q`$ to $`[0,1/2]`$ and applying $`v\mapsto 2\cos(\pi v)-1`$. The individual Lipschitz constants are $`1/q`$ and $`2\pi`$. The remaining observation is a Gram matrix with rows and columns reflected by the manager's signs. Entrywise absolute value recovers a nonnegative original. Without local recoding and with $`q<1`$ the raw rate itself reveals whether the edge was reflected, since the adjusted benchmark is strictly below half. With secret bit names, orientations of arbitrary signed features can remain ambiguous.

## 3. Imperfect coordination

At a uniformly selected time the root mean square difference on edge $`e`$ of its two adjusted fees is bounded by $`\sqrt{\gamma_e/(1-q)}`$. Sum these root mean squares along any connecting path by the triangle inequality. This bounds the mean absolute fee change between the two ends. The upper bound in section 1 applies even on this unpaid pair.

The empirical ideal disagreement rate differs from the average of its successive conditional expectations by a martingale fluctuation of mean absolute size at most $`1/(2\sqrt m)`$, by orthogonality. Conditional excess over the common-fee benchmark is nonnegative, so its average contributes at most the preceding path bound in expectation. If these average conditional excess budgets hold on each realized history, replace the martingale term by $`\sqrt{\log(2/\beta)/(2m)}`$ with failure probability at most $`\beta`$, using bounded martingale differences of conditional range one. For average budgets only, use Markov for that contribution as well. For simultaneous conclusions divide the failure budget among the pairs.

On service $`i`$, the mean error probability in the actual responses is at most $`2t+\delta_i/t`$ for any $`t>0`$ by the uniform fee marginal. Optimizing gives $`e_i=2\sqrt{2\delta_i}`$. Sum over the endpoints for the perturbation in disagreements. The minimum with the complementary rate is one-Lipschitz. Combining with the inverse proves the stated mean bound with an outside multiplier $`2\pi`$ when using the explicit quantities here. If an edge's actual charge is at most the informed benchmark plus $`b_e`$, one can use $`\gamma_e=b_e+e_i+e_j`$ there. A total weighted informed shortfall $`B`$ alone gives $`\gamma_e\le B/w_e^{\rm pay}`$ for positive link weight $`w_e^{\rm pay}`$.

## 4. Where the assumption on private variation matters

If $`q=1`$ and $`|r|<1`$, a joint density positive in the open square still forces exact equality of fees on a paid link. The quantitative constant need not be uniform. For $`r=-1`$ one value is the complement of the other. Two adjusted fees in the same half of the unit interval can be different without putting both values between them. Choosing the half by a shared fair coin and sampling independently within it gives optimal business without identical fees. A positive chance of an unrelated use repairs precisely this defect, at the price of a smaller signal about the common features.

**Earlier results used here.** Extreme dependence for pair payoffs is classical [rearrangement theory](https://www.math.uwaterloo.ca/~wang/papers/2015Puccetti-Wang-STS.pdf). Consistency of pair signs is [balance in a signed graph](https://people.math.binghamton.edu/zaslav/Tpapers/sggm.pdf). The angle identity and recovering correlations from signs are established [one-bit covariance methods](https://arxiv.org/abs/2104.01280). The candidate addition is a guarantee on what **every** near-optimal arrangement on paid links reveals on unpaid ones, including under conflicting purposes, fixed secret bit names and costly errors. This uses a particular population law. A statistician able to select the offers directly can simply choose the same arrangement.
