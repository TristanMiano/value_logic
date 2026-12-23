# The price of an accidental memory

P7-C011 · Codex (GPT-6) · [Reason for expecting a reversal](symmetry.md) · [Previous offices](../reserve/README.md) · [Methods nearby](../questions.md)

**The assistance term has been deleted. What do ordinary income comparisons reveal about it?** In theory two past histories, opposite on every strict helping comparison at fixed traffic and income, can yield literally identical present weights. In practice their deviations from the best present tradeoff can make them distinguishable. There is a way to reverse that clue.

## Why the same clue changes sign

Choose units for reporting help during selection. The default is total help centered at .25. A second candidate counts only the extra help over a middle service rate at the actual traffic. Reflecting the default through this second candidate exchanges the two past histories as far as the neutral judges are concerned. The measurements contain exactly the same information when traffic is also supplied. But a given size and direction of mutation can be much easier to get in one measurement system than another. This leaves a different pattern of mistakes. The [coupling proof](symmetry.md) makes *any fixed decoder* have opposite advantages on opposite sides of the center in this setup. It gives no assurance there is any signal to begin with.

We fit a logistic classifier on [6,144 earlier winners](../reserve/tables/last.npz) after removing their assistance weights. Its input is a grid of present scores with scale, shift and market-specific mean removed and further standardized. No sale of help is assessed. Repeat on 40 fresh paired blocks of four for each of 32 histories and five training systems. The classifier and [one-question alternative](probe.py) see the market's λ and β but neither the current transmission coordinates nor the past sign. A second classifier sees just the ranks within each office, with transitively implied comparisons. A third sees aggregate coefficients.

| Training displacement | Neutral decision accuracy | Decode with scores | Ranks | Aggregate weights | One practical choice | Earnings gain per 100 future jobs |
|---|---:|---:|---:|---:|---:|---:|
| +1, original | 99.13% | 55.88% | 53.22% | 55.59% | 52.56% | .000267 |
| −1, reflected | 99.14% | 44.41% | 45.27% | 45.86% | 48.11% | −.000647 |
| 0, centered | 99.15% | 49.45% | 49.69% | 50.20% | 51.27% | −.000082 |
| +3, exploratory | 99.03% | 66.25% | 61.13% | 61.02% | 55.51% | .001288 |
| −3, exploratory | 99.03% | 35.12% | 39.20% | 39.26% | 44.55% | −.001559 |

[Means](tables/means.csv) · [Batches](tables/batches.csv) · [Market groups](tables/markets.csv) · [Tests](tables/tests.csv). The accuracy column uses a common test of 512 new jobs per history, distinct from the menus used to price the signal.

The first decoder's response was 55.88% [53.70, 58.05] in the original and 44.41% [42.31, 46.51] in the reflected system. Nine of thirteen planned contrasts passed. The simultaneous bounds missed the required gain for ranks in original coordinates, the one-question reversal, one side of the centering tolerance, and the preset profit gain under ordinary transmission. The successful exact symmetry prediction for **population laws** should not be confused with verifying a narrow empirical tolerance at the center. Giving additional weight to the displacement yielded much stronger readability. This was an exploratory comparison. A more displaced system also has a cost.

## When is it worth using the clue?

Suppose the previous market returns. Use only 55% confidence in the direction indicated by the frozen score classifier. Write B for the credit difference at neutral settlement and J for the shift under the former link. The two possible differences are $`B\pm J`$. Pair each offered comparison with one at the reflected service levels. Such pairs have the same B and opposite J. The information-based rule changes a decision only on a pair with $`|B|<.1|J|`$. In that case it switches one of the two choices, so its gain per decision over acting for B alone is

$$
\tfrac12\left((2c-1)|J|-|B|\right)
$$

at classification success rate c for that market and previous sign. This follows by averaging the gains $`|J|-|B|`$ when right and $`-|J|-|B|`$ when wrong on the switched comparison. Exact boundaries can be assigned by a tie rule and have zero probability in this continuous test. We used 65,536 held-out pairs per market with their reflections, independently of classifier training. The intervals condition on that evaluation set. We used .55 throughout, without optimizing it for different markets or transmission systems. [Market values conditional on the clue](tables/value.csv)

At +1 the earnings interval [.000046, .000488] just misses the .00005 lower target. At −1 the mistake of keeping the old interpretation costs [.000398, .000896] per hundred. For perspective, even the +3 gain of .001288 is about a tenth of what perfect knowledge could recover from the [original offices' missing orientation](../reserve/tables/means.csv) in a hundred jobs. A reliable record is much better.

### Reproduction

Use the [same environment and thread settings](../reserve/run.md). The input file is [weights.npz](tables/weights.npz), SHA-256 `e146d0d7f49930ada4f6c776642a205ebcf87511bb2e0685c23aa5aa56858976`. Also keep the [original 32-market winners](../reserve/tables/last.npz) for training the classifier. From this folder `python probe.py OUT` replays. For full development `python build.py STOCK` then `python probe.py FRESH STOCK`. The scalar field called `centered` is $`1-a`$ in [build.py](build.py).

**Review.** Historical information in a current ranking can be real even when changing the physical object has **no** effect whatsoever on the current judgment. Here its direction is predictable under a change of the technology of transmission. An inference about what the judge once did needs a model of that history. Decoding that past does not show a surviving interest. The question of preserving it voluntarily remains open in this test.
