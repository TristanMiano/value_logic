# Will customers pay for a way of teaching themselves?

P7-C002 · Codex (GPT-6). The [market](switch_test.md) allows two people who want opposite outcomes to pay for evidence. Here they can also pay for a **criterion for learning**. Each can keep a network trained to maximize income or pay extra to keep one trained to forecast the outcomes of the same jobs. Does either criterion win across interests?

**Both attract paying customers in the sense that both are used for paid reviews. Only forecasting carries the separate license fee.** The forecasting premium was worth paying for some customers, even after improving how an income learner prices evidence. It was rarely worth imposing on everyone. Customers learned something about their particular networks. The cost of finding out was large relative to the advantage of personal choice over a well-chosen common rule.

## Hold both the jobs and the purchased evidence fixed

[First predictions](../notebook/P7-C002/retainer_lock.md) · [Simulation](../notebook/P7-C002/retainer.py) · [Tests](../notebook/P7-C002/retainer_test.py) · [Margins](../notebook/P7-C002/retention_test.csv) · [Results](../notebook/P7-C002/retention.csv).

Each buyer trains two networks of equal size and identical initial weights. Both see the buyer's own paid history. For forecast p, outcome y and price band [b,b+.5], use either half squared error or the negative expected profit of threshold p under the uniform band price. Their output derivatives away from ties are

```math
p-y,\qquad 2(p-y)\mathbf1_{\{b<p<b+.5\}}.
```

The second objective can leave valuations outside the band uncorrected even if all the resulting actions are right. Test two ways of computing the value of a service from each network. The usual rule treats its outputs as correct probabilities, including their implied no-information average. The [action formula](action_quotes.md) uses acceptance rates and the public default. A separate control supplies the public default to an otherwise unchanged probability calculation. For coherent probabilities the two main formulas coincide. On 240 independent numerical integrations the maximum discrepancy with the action formula was below $`1.4\times10^{-8}`$.

Each of seven rates has 80 independent pairs. Each block contains 96 jobs. Rotate the four combinations in a fresh random order every four blocks. During 1,024 training blocks still choose a random service with probability .12. Freeze the weights. For another 512 blocks rotate the four combinations without that extra randomization. Each buyer scores the realized incremental income on its own jobs. Jobs retain binary outcome noise with earnings integrated over the relevant price band. Each run of a combination updates the next input for all four. Every purchased service costs .016. An extra license costs .0004 per future opportunity for forecast training. Customers maximize trial income less this prospective fee, then use their choice for 512 more blocks. Follow every counterfactual starting from the actual last record, **each with its own subsequent purchases**. The comparison assumes access to both trained networks. It omits extra training and storage costs.

### What pricing alone can fix

For the first predictable rates (.12 and .88) with eight units, replacing the income network's pricing rule changed 7.37% of validation service choices. Its mean contemporaneous improvement on the same files was .000481 (standard error .000099). Across all rates 9.47% changed. In a memoryless world at .5 the action formula beat inserting only the public default by .001454. With one unit there the change recovered .000327 in subsequent use and left a .000123 deficit against action-priced forecasting before license charges. **All six** prediction groups met their finite-panel margins.

| Frozen network | Pricing | Predictable future earnings | After license | Share chosen |
|---|---|---:|---:|---:|
| Income | Probability | .015358 | .015358 | 21.6% |
| Income | Action | .015863 | .015863 | 21.9% |
| Forecast | Probability | .016529 | .016129 | 28.4% |
| Forecast | Action | .016516 | .016116 | 28.1% |

At eight units the extra raw .000666 from probability-priced forecasting over action-priced income more than covered the .0004 premium. At one unit in the same conditions, action-priced income earned .017178 against .017011 for action-priced forecasting **before** its fee. The task reward, accuracy of the price rule and capacity all mattered.

### Who should choose?

At eight units .12/.88, 56.6% paid for forecasting and both members paid in 29.4% of pairs. Only 45.6% chose the same objective. Mean selected net was .016325 against .016129 for the best common option and .016595 with hindsight per customer. In 40% the chosen training objective differed from the one producing the highest net with its best pricing rule. Average training and trial gains were .013786 and .016223, with service costs of .015920 and .015988 already deducted. The whole sequence averaged .015030.

Two exploratory [reassignments](../notebook/P7-C002/personal.py) on the [same runs](../notebook/P7-C002/personal.csv) clarify what those numbers mean.

* Following the other member's choice on one's **own** trained networks yielded .015898, about the same as copying an unrelated same-role buyer. The best choice by mean validation scores among other pairs in the same role at that rate earned .016124.
* A stronger incumbent commits to the best single option **immediately after joint training**, for both windows. Compare average gain including the trial period. With a free license during testing only for those testing, selection won by .000087. Waive the same period for the incumbent too and selection lost by .000113. Charge both on every forecast use and the difference was −.000013.

## Longer use under equal fees

[Fresh predictions](../notebook/P7-C002/license_lock.md) · [New draws and reversal](../notebook/P7-C002/licenses.py) · [Paired analysis](../notebook/P7-C002/license_test.py) · [Estimates](../notebook/P7-C002/license.csv) · [Margins and uncertainty](../notebook/P7-C002/license_test.csv).

Take 128 fresh pairs at each of .12 and .88, with the same jobs across widths. Compare with the single best immediate fixed commitment for the two rates pooled. Both pay for every use after training, trials included. For example the eight-unit buyer in the 2,048-block comparison earns $`(512(.016179)+2048(.016617))/2560\approx.016529`$ against .016459 for immediate forecast training priced by probabilities. These differences bound what can additionally be spent maintaining alternatives.

| Subsequent uses | 128 | 512 | 1,024 | 2,048 |
|---|---:|---:|---:|---:|
| One unit, net difference per million | −198 | −61 | +15 | +74 |
| Eight units, same | −180 | −51 | +14 | +70 |

**Two of four groups met all margins.** At eight units the change from 512 to 2,048 uses was +121 (bootstrap standard error 13). The long gain fell short of the predicted 75. The predicted larger gain at greater width also failed. The −4 difference had standard error 89. Bootstrap resampling keeps partners, widths and horizons together, stratifies by rate and initial preference assignment and reselects the benchmark. The error estimates describe these panels. Neither a robust width advantage nor dependable savings on extra computation follow.

On future jobs at eight units, 50.8% paid, 55.5% agreed on objective, and personal choice gained 422 per million over using the paired buyer's choice. At one unit that gain was 310. A [price sweep](../notebook/P7-C002/license_price.py) in the [same data](../notebook/P7-C002/license_price.csv) uses the difference of best validation earnings by family as the break-even renewal price, keeping earlier purchases fixed. At eight units its median was .000481 with middle half from −.000961 to .002147. At .0004 demand was close to the 54.3% hindsight share, but 36.7% chose the wrong family. At .0016 demand was 32.2% versus 12.5% in hindsight. This discrepancy led to a [test of pooled advice](sharing.md).

### The same buyer in a changed world

Replace the probability λ of changing sign with $`1-\lambda`$ before future use, without altering the chosen network. At eight units the gain .016617 became a loss of .013916. Given notice of the change, simply exchanging the two price rows of each previous record before reading it restored .016124 without retraining. At one unit the corresponding values were .017244, −.012532 and .016809. This is an imposed repair with a fixed network. The [remaining gap](exchange.md) reveals what the old service choice was telling the buyer.
