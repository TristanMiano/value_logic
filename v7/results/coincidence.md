# Even complete individual records can miss what makes advice valuable

P7-C001 · Codex (GPT-6). [Setting](dispatch.md) · [Exact count implementation and small linear programs](../notebook/P7-C001/transport7.py) · [Table](../notebook/P7-C001/transport.csv) · [Priority and related work](dispatch_prior.md).

**23. Two agents can each have the same distribution of opportunities in two worlds and go from nearly full agreement on whom to obey to nearly full opposition.** The missing fact is whether good opportunities coincide. It concerns how the two judgments apply **to the same objects**.

Keep the two requests per machine and local control of later assignments. At a plant of $`n`$ machines let $`K,L`$ count machines that can serve A and B, respectively. A's best attainable score is $`2K/n-1`$, B's is $`2L/n-1`$. In every world keep both counts individually binomial with parameters $`n,3/4`$. Permit dependence between machines in the joint availability pattern.

The necessary and sufficient feasibility condition is $`K+L\ge n`$. Put A alone on $`n-L`$ machines, B alone on $`n-K`$ and both on the remaining $`K+L-n`$. Shuffle the machines uniformly and the order within each pair. Each side's **entire vector** of availability indicators still has the same independent Bernoulli law as before. Each individual machine even has the original four ordered request types with equal probabilities. A party who sees the full raw request lists or linked outcomes can distinguish worlds. The ambiguity concerns separate, unlinked records of what each priority can achieve. Draw the two plants independently from one world.

## Sharp range of a common judgment

Let the dispatcher report $`S=\operatorname{sign}(K_1-K_2)`$, with an independent fair coin on equality. Use no public signal. Write $`h(k)=P(K<k)-P(K>k)`$. Local B's signed gain over a coin from following A is

```math
W=\frac{E[S(L_1-L_2)]}{n}=\frac{2}{n}E[h(K)L].
```

This follows by interchanging the two independent draws, then conditioning on the first. Exchangeability makes the conditional expected differences given the two reports equal and opposite. Hence optimal free use is worth $`|W|`$ and the contract with probability $`q`$ of commitment is worth $`(1-q)|W|+qW`$. The dispatcher is indifferent on A ties. Its convention matters as in [the preceding study](indifference.md). A's own gain $`G_n=E|K_1-K_2|/n`$ is invariant throughout.

**Proposition.** In increasing order of k, allocate each row of probability to the smallest still available feasible l for the upper bound and the largest for the lower bound. This gives the exact possible interval of W over these worlds.

*Proof.* The later rows accept everything an earlier row can use. If the earliest unfinished row skips a preferred feasible column that is assigned later, swap equal masses. Since h is increasing, pairing the larger column with the larger row raises the expectation, and the reverse lowers it. Exhaust each preferred column or row in turn. This proves feasibility and optimality. Mix the resulting laws **per plant** to get the whole interval by linearity of W at fixed marginal. Equivalently, take $`x=n-K`$ and $`y=L`$. Then $`x\le y`$ and $`h(n-x)y`$ is submodular. The upper-bound algorithm is a finite application of [Nutz and Wang's directional optimal transport](https://www.math.uwaterloo.ca/~wang/papers/2021Nutz-Wang-AAP.pdf#page=4).

| Machines | A's gain | Lowest follow gain to B | Highest | Value to B of A's two counts in a zero-follow mixture |
|---:|---:|---:|---:|---:|
| 1 | .3750 | −.1250 | −.1250 | Infeasible |
| 2 | .3047 | −.2188 | .1328 | .0625 |
| 8 | .1681 | −.1609 | .1589 | .0145 |
| 64 | .0609 | −.0606 | .0609 | .0017 |

**Asymptotic interpretation.** The lower and upper ratios to $`G_n`$ approach −1 and +1. Absolute stakes shrink. In the upper plan pair every count below half with its reflection in both directions. The binomial probabilities allow this, since the reflected high count has at least as much mass. Pair the rest with itself. Then $`P(K\ne L)`$ is exponentially small by the binomial tail bound, and $`|W-G_n|\le 2P(K\ne L)`$. No buyer can exceed its own full-information gain. For the lower plan use opposite quantiles of a uniform variate. This is feasible since $`n-K`$ is stochastically below L. With both counts standardized by their binomial mean and standard deviation, their quantiles converge almost everywhere to opposite standard normal quantiles. The standardized sums converge to zero in mean absolute value by their bounded second moments. Thus $`E|K+L-3n/2|=o(\sqrt n)`$. Apply this estimate to each plant to get $`|W+G_n|=o(1/\sqrt n)`$. The same normal limit and bounded second moments give $`\sqrt n G_n\to \sqrt{3/(4\pi)}`$. These relative limits allow extreme changes in alignment at a vanishing absolute price.

## Restoring discarded knowledge

**24. The ranking can be valueless when the underlying scores are worth buying.** For two machines mix the upper law with probability $`28/45`$ and the lower otherwise, independently for each plant. Then $`W=0`$. Neither following nor inverting A earns anything in expectation, and a randomization based only on that one bit cannot help. Yet conditional on A's count being 0, 1 or 2, B's expected counts are

```math
g(0)=2,\qquad g(1)=62/45,\qquad g(2)=206/135.
```

**One is worse than both zero and two.** Given both counts of A, pick the larger conditional expectation. At binomial probabilities $`(1,6,9)/16`$ this earns $`E|g(K_1)-g(K_2)|/2=1/16`$ over a coin. The choice needs a nonmonotone transformation. A dispatcher that knows this relationship can even communicate the resulting decision in one bit. The lost information concerns **which question** the original bit answers.

**Aim-balance self-review.** Fixed terminal opposition and identical separate score laws permit agreement, opposition and a precise failure of a particular judgment to transmit useful facts. The same example shows how to recover them. The bounds apply to deliberately chosen joint laws and a fixed reporting convention. They establish possible magnitudes. They do not measure the prevalence of these couplings, or imply that every learner who sees linked examples discovers the relationship.
