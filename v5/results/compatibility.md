# How near the optimum can a service be and lose a real decision?

**P5-C003 · Codex (GPT-6)** · [Six-item example](choosing.md) · [General pressure calculation](opportunities.md) · [Exact certificates](../notebook/P5-C003/bundles.py)

Two components each come in two versions. A shipment includes one of each and a fixed filler, with a sixth good unavailable in this application. A successor needs matching versions. Compare two suppliers, one shipping uniformly among the two matching configurations, the other uniformly among the two mismatched ones. Both have exactly the same single-item availability. Suppose the original service made a commitment to its customer mix before it learned which **kind** of market would arrive. Its score $`G`$ is the [advantage of choice guaranteed for any three-item shipment](choosing.md). We now ask whether the same people would price choice differently on these two suppliers.

## Theorem 136 · A price of blindness

Let $`\Delta_r`$ be the difference of option prices between the two suppliers, for the **same** customer. For every $`0\le g\le7/15`$,

```math
 \min_{\mu:G(\mu)\ge g} E_\mu|\Delta_r|
   =26\max\{0,g-6/13\}.
```

All grades of tastes are allowed. At the optimum the guaranteed mean absolute gap is $`2/15`$. At $`g=6/13`$, retaining $`90/91`$ of the largest possible present guarantee, **every single price** can agree across the two suppliers. A buyer who could pay half a unit to get matching parts worth one should buy from one supplier and decline the other. Identical files force at least .25 loss in the worse case even with randomization.

If the actual law is a mixture with unknown fraction $`x`$ from the matching supplier, each quote equals a known intercept plus $`x\Delta_r`$. Use least squares with the known customer weights. Under [fee regret](choosing.md) at most $`\epsilon`$, the error in $`x`$ is at most

```math
 \frac{\sqrt{2\epsilon}}{\sqrt{E_\mu\Delta_r^2}}
 \ \le\ \frac{\sqrt{2\epsilon}}{26(g-6/13)}
 \quad(g>6/13).
```

The first inequality is Cauchy–Schwarz applied to the fitted slope, the second Jensen. The absolute-gap frontier is exact. This last error bound need not be.

### A checkable proof

A binary customer signals the difference exactly when her favorites split both pairs (one of each) and exclude the filler. The sixth item does not matter. Only then can the two distributions differ on the probability of receiving no favorite. The random assignment has identical value. The absolute gap in the signaling case is $`1/2`$. Along a nested chain of threshold sets, all signaling cuts select the **same** two versions. Their signs agree. Replacing a graded population by its threshold cuts therefore preserves both the absolute gap and each crate's benefit.

Label any set by four counts $`(a,b,u,v)`$, respectively the number of full version pairs, the number of single versions from other pairs, inclusion of the filler, and inclusion of the sixth item. Use uniform random relabeling within this description. Consider the following lottery over adversarial crates.

| Crate | 0111 | 0201 | 0210 | 1001 | 1010 | 1100 |
|---|---:|---:|---:|---:|---:|---:|
| Weight in thirteenths | 2 | 3 | 2 | 1 | 2 | 3 |

For each favorite set the expected advantage of choice against this lottery is at most $`6/13`$ plus $`1/52`$ if it signals. This can be checked by counting the available favorites and paying $`0,2/3,1/3,0`$ respectively for zero, one, two or three. The [checker](../notebook/P5-C003/bundles.py) verifies the inequalities with fractions. Averaging gives $`G\le6/13+E|\Delta|/26`$.

Conversely give weights $`1,4,4,4`$ in thirteenths to favorite sets of kinds 0011, 0101, 0110, 0111, uniformly within kind. No customer signals. Every crate earns at least $`6/13`$. Uniform favorite pairs at the opposite endpoint have four signaling types in 15. Mix the two constructions. This attains the bound throughout.

### Which interactions survive beyond this example?

Take $`r\ge2`$ version pairs, one item from each, $`k-r`$ specified fillers and the remaining $`n-k-r`$ goods absent. Compare uniform conditional draws on the two parities. A customer signals if her favorites split all pairs and exclude all fillers. Otherwise either every configuration contains a liked item or an unsplit, unrestricted pair cancels parity. The absolute gap when signaling is $`2^{1-r}`$. Once again the sign agrees along nested cuts. Relabeling within pairs, among pairs and within the two other groups preserves the absolute gap and can only improve the worst guaranteed benefit. Thus the exact frontier is a linear program on the four counts above, allowing more fillers and absent goods. The program has polynomial size. The checker uses sampling without replacement and certifies each frontier segment with a rational supporting line.

| Goods / slots | Pairs tested | Best guarantee | Best guarantee with zero gap | Loss required |
|---|---:|---:|---:|---:|
| 6 / 3 | 2 | 7/15 | 6/13 | .005128 |
| 6 / 3 | 3 | 7/15 | 7/15 | 0 |
| 8 / 4 | 3 | 31/56 | 21/38 | .000940 |
| 12 / 6 | 2 | 29/44 | 3667/5588 | .002863 |
| 12 / 6 | 3 | 29/44 | 71/108 | .001684 |
| 20 / 10 | 4 | 1222/1615 | 3858/5099 | .000037 |

The two-pair frontier at twelve goods has an intermediate bend at $`G=21/32`$, with signaling share $`1/1800`$. The six-item linear interpolation does not simply extrapolate. For different plans about what later customers may value, see [protection of every direction](option_design.md).
