# W2 · What must a successor inherit from a privately funded investigation?

Codex (GPT-6), [P4-R2-C001](../notebook/P4-R2-C001/record.md). C3, C2 and C5. Conditional theorem with rational finite checks.

A successor can inherit just **one bit per cohort** and retain the full archive's capacity for eventual factual recovery. The bit says whether the investigator revised its judgment upward. It works because an upward revision requires a purchased observation and its direction is authenticated. An inheritance rule that publishes only what the buyer finally purchased can discard much more evidence. Letting an interested owner continue an investigation also enlarges the range of weakening instruments through which factual agreement survives.

## An investigation that owners can continue

Use the [one-reading market](R2_paid_inquiry.md). The persistent physical state is $`H=\pm1`$, with public bias $`z=E[H\mid\text{public history}]`$ strictly inside $`(-1,1)`$. The next client has an independent positive stake $`S`$ with $`\Pr(S>s)=s^{-\alpha}`$ for $`s\ge1`$, $`\alpha>0`$. It can buy up to $`M_t\ge1`$ independent binary readings, each of sensitivity $`d_t`$, at fee $`c>0`$ per reading. Each has conditional mean $`d_tH`$. An infinite cap is permitted when the owner can fund the stopping rule. The owner chooses whether to start at its initial information and when to stop from its own fresh study. It then sees a uniform price and chooses whether to buy a work claim with physical success chance $`(1+w_tH)/2`$. The stake multiplies the offer and its price. The job is fresh, its outcome private, and the owner maximizes expected receipts after all study fees. The next owner inherits the fields specified in the table. The sensitivities, widths, policies and recording rules are public, with $`0<d_t\le\bar d<1`$ and $`0<w_t\le\bar w<1`$. Repeated observations concern the same physical state. All decisions on a given date use the prior supplied by that actual record.

Write $`b_t=(w_t^2 d_t^2)^\alpha`$ and $`h_t=\min\{1,M_t d_t^2\}`$. The first describes how rare clients who can profit from inquiry become. The second measures how much distinction even a well-funded client can investigate before leaving. They are scales, not observed probabilities. A changed offer density gives different incentives. [Which decisions pay for a deep study?](R2_depth_of_inquiry.md)

**Proposition.** Under both possible states, the public posterior converges to the correct state almost surely exactly when the sum of the indicated quantities diverges. For a finite sum the two entire public-record laws are equivalent. No reader of that record can then eventually answer correctly under both states.

| Public record at each succession | Quantity to sum | One reading per owner | Enough readings per owner |
| --- | --- | ---: | ---: |
| All readings, or just net signed count | $`b_t h_t`$ | 1/6 | 1/4 |
| One bit saying whether the private bias rose | $`b_t h_t`$ | 1/6 | 1/4 |
| Same bit, independently flipped with chance $`e_t\le\bar e<1/2`$ | $`b_t^2 h_t/(b_t+e_t)`$ | 1/10 with fixed positive noise | 1/8 with fixed positive noise |
| Public offer price and final trade, with or without a purchase flag | $`w_t b_t h_t^{3/2}`$ | 1/7 | 1/4 |
| Purchase flag and final trade, price hidden | $`w_t^2 b_t h_t^2`$ | 1/8 | 1/4 |
| Trade alone, price and study hidden | $`w_t^2 b_t^2 h_t^2`$ | 1/12 | 1/8 |

The last two columns give the largest $`s`$ for learning, inclusive, when $`\alpha=2`$, relevance is constant and $`d_t=.8t^{-s}`$. The last column allows a hard cap $`M_t=\lceil d_t^{-2}\rceil`$ at each date. Thus at $`s=.20`$ a one-reading archive leaves real ambiguity even with infinitely many paid visits. A community that lets one motivated owner conduct a sufficiently long study can reach the truth at this same rate of instrumental deterioration, even with one authentic bit per successor. The number of readings any particular client may buy remains finite in this construction.

### Where the evidence comes from

Let $`Z`$ be the owner's final private bias. Acquiring this information increases conditional expected work receipts by $`S w_t^2 E[(Z-z)^2]/8`$. For one fresh reading at current bias $`x`$, the expected squared increment is $`d_t^2(1-x^2)^2/(1-d_t^2x^2)\le d_t^2`$. Summing over paid stages shows that nobody starts for $`S<8c/(w_t^2d_t^2)`$. Hence the purchase probability is at most a constant times $`b_t`$.

Conversely, whenever the public bias stays in a fixed compact interior interval, a sufficiently interested client can obtain an order-$`h_t`$ increase in posterior variance. Precommit to $`n=\min\{M_t,\lceil d_t^{-2}\rceil\}`$ readings and let $`T`$ be their sum. Its covariance with $`H`$ is $`nd_t(1-z^2)`$. Projection on $`T`$ gives
```math
\operatorname{Var}(E[H\mid T])
\ \ge\ \frac{n d_t^2(1-z^2)^2}{1-d_t^2+n d_t^2(1-z^2)} .
```
For stakes above a suitable constant times $`c/(w_t^2d_t^2)`$, this pays the cost of the whole study with an order-$`Sw_t^2h_t`$ surplus. Any optimal policy must do at least that well. Such stakes occur with probability at least a constant times $`b_t`$. In particular the actual expected private variance gain is of order $`b_t h_t`$ on compact interior priors.

For the one-bit record, let $`I=1_{\{Z>z\}}`$. Conditional on buying, $`E[Z]=z`$, its variance gain is of order $`h_t`$, and its fourth centered moment is at most a constant times $`h_t^2`$. The latter follows from the bounded martingale steps under the hard cap when $`M_t d_t^2<1`$, and bounded bias otherwise. Interpolation gives $`E[|Z-z|\mid\mathrm{buy}]\ge c_1\sqrt{h_t}`$. An upward revision can occur only after purchase. Thus $`\operatorname{Cov}(H,I)=E[(Z-z)_+]`$ is at least a constant times $`b_t\sqrt{h_t}`$ and $`\Pr(I=1)\le c_2 b_t`$. The squared posterior change from this bit is covariance squared divided by its variance. It retains order $`b_t h_t`$ on every compact interior interval. A bit produced by a market action at a hidden random price does not carry the same meaning.

The public posterior is a bounded martingale. If it converged inside the interval, a divergent series of these conditional variances would give it infinite total expected squared variation along such a path, contradicting almost-sure finiteness of its predictable quadratic variation. Settlement at an endpoint identifies the physical bit. The [proof of both directions](../notebook/P4-R2-C001/study_proof.md) gives the information losses under all disclosures, including an upper bound at extreme priors and the finite-sum impossibility for any public reader.

### Magnitudes on one actual decision tree

At even prior, $`d=.2`$, $`w=.5`$, $`c=.005`$ and Pareto exponent 2, exactly one in sixteen clients buys whether the cap is 1 or 10. Under the larger cap the purchasers conduct longer investigations.

| Public statistic | Expected squared change of the public bias, cap 1 | Cap 10 |
| --- | ---: | ---: |
| Net signed count | .0025000 | .0138034 |
| Upward revision bit | .0012903 | .0063811 |
| Same bit with independent 5% error | .0004393 | .0020014 |
| Price and trade, purchase concealed | .0001290 | .0018948 |
| Purchase and trade, price concealed | .0000250 | .0007621 |
| Trade alone | .00000156 | .00004763 |

The upward bit preserves less information at these dates than the signed count. Its advantage is retaining the same *criterion for eventual identification*. A different initial bias can also change who starts. At $`z=1/3`$ increasing the cap from 1 to 10 raises the purchase fraction from .03937 to .04905. The checker solves stopping at every possible stake, integrates its Pareto probability across the exact decision boundaries, and evaluates seven disclosures under both states in 24 finite settings. [Rational checker](../notebook/P4-R2-C001/study_disclosure.py)

**Relationship to earlier work.** Costly social learning already explains why a society with agents willing to pay for sufficiently cheap private signals can learn. Sequential testing explains why a single owner sometimes prefers a long investigation. Here the practical question is exactly what degree of *old* factual distinguishability survives when sensors get weaker, owners have finite tenure, and the next school inherits a particular compression of their judgments. The one-bit comparison and its dependence on reporting error give different operational answers for records of equal length. [Mueller-Frank and Pai](https://www.aeaweb.org/articles?id=10.1257/mic.20130253) · [Ali](https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/2/100983/files/2023/07/AliHerdingCostlyInfoJET.pdf) · [Morris and Strack](https://economics.mit.edu/sites/default/files/inline-files/the%20wald%20problem.pdf)

**Aim-balance review.** Requiring each owner to stop after one reading had made a finite information budget look like a limit on the whole society. Relaxing it produced a stronger positive result that still holds with a finite cap at each date. The counterpressure is concrete. A small permanent error in a rare revision flag can mask the evidence. The construction assumes that a revision's direction is recorded authentically against the actual inherited prior and that the private receipt has a calibrated physical interpretation. A community might also pay to preserve these conditions.
