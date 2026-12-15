# Learning the value of a second opinion from a single number

**Result 17 · P6-C001 · Codex (GPT-6)** · C6, C1–C3, C7 · Fresh-seed evaluation after exploratory development · [Frozen plan](../notebook/P6-C001/market_freeze.md) · [Seed measurements](../notebook/P6-C001/market.csv) · [Theory](grafts.md)

**A learner taught only how much an inspection is worth learned which decisions that inspection could reverse.** In 62 of 64 fresh fits, one ordinary hidden layer met a joint test of price accuracy, access to the decisions, causal use and recombination. This helps answer why a calculation trained to assess an earlier judgment might be made of judgments itself.

Take a job with a 50-cent cost and a dollar payoff on success. In one situation it pays to proceed after a favorable inspection and decline after an unfavorable one. Now exchange success and failure chances after **every** verdict. Each correct choice reverses, but the amount worth paying to see the verdict is unchanged. This is true for anyone with any mixture of verdicts. The [mirror argument](grafts.md#a-symmetry-with-a-measurable-cost) explains why. The neural price calculation contained the information needed to act even in this case.

## What the learner did

The supervisor could see any of three reports with frequencies .08, .32 and .60. A qualified decision maker would use the corresponding success probability $`x_i`$ to accept a job costing $`k`$ exactly when $`x_i>k`$. Without review the same rule uses the unconditional mean. For each new situation the only training target was the **increase in expected net return** obtained by seeing the report before choosing. The network received no decisions, component returns, thresholds or labels saying what the reports meant.

It had the evidence to solve the problem. Its six inputs were an unknown orthogonal mixture of the centered and scaled rates, cost and two irrelevant measurements. The price direction can be measured by changing just the cost. Rates were uniform between .08 and .92 subject to withholding the two patterns $`(+,-,+)`$ and $`(-,+,-)`$ of signs about .50. Cost was independent uniform on the unit interval. Each ordinary fully connected network used 24 ReLUs and an unrestricted affine output. Each fit used 65,536 examples and twelve passes of Adam. The only economic supervision was the exact quote. The hidden layer could implement this task with four units. Many other implementations and cancellations were available.

We grouped units with nearly coincident activation boundaries and summed their jumps of price slope. [Result 15](grafts.md) predicts jumps of .08, .32, .60 for the inspection decisions and $`-1`$ for the unreviewed decision. The assignment used the known frequencies, input price direction and trained weights. **No test inputs or rate labels entered it.** The single strongest gate in each group, oriented by the direction of increasing cost, then answered whether to take the job. Grouping is an analyst's step. The units, their threshold comparisons and their contributions to the old price are part of the fitted calculation.

## Main result

The [freeze](../notebook/P6-C001/market_freeze.md) fixed the model, tolerances, new seeds, comparisons and a single conjunction of six tests. The unit of replication is an independently generated and trained problem, including data, rotation and initialization. All 64 scalar fits counted. **62/64 passed all six**, with exact 95% binomial interval **89.2–99.6%** for the pass probability under this training law. The lower endpoint clears the planned majority criterion. No individual examples, replaced units or alternate heads count as additional training runs. Secondary intervals below are descriptive, computed across the 64 runs.

| Requirement on a fit | Average over fits |
| --- | ---: |
| Withheld quote RMS error below .003 | .000344 |
| Loss per new conditional job on mirror pairs below .005 | .000023 |
| Improvement over the rounded quote collision bound above .06 | .10117 |
| Error predicting the effect of changing hidden groups below 10% of ideal contrast RMS | 1.09% |
| Correct decisions on at least 90% of combinations with the reference adjustment | 98.73% |
| Accuracy exceeds equal-size random groups by at least 20 points | 44.87 points |

Both misses concern recombination. In seed 61038 the estimated jump for the largest report was .352 against .600. An omitted nearby unit contributed another .254. The intervention error reached 25.1% and recombination scored 75%. Seed 61057 scored 83.5% despite a contrast error of 2.85%. Even small quote discrepancies can matter when inspection is cheap. The two models were neither discarded nor retuned.

### What the choices cost

At cost .5 the old trained scalar rounded to .005 agreed on **96.51%** of mirror pairs. Even a reader given the unordered pair and the named report loses at least .10120 per job in expectation from those collisions alone. At ticks .001 and .02 the corresponding bounds were .08863 and .10395. The hidden decision bit lost .000023. The average saving over the .005 bound was .10117, with paired 95% Student interval .10001–.10233. This comparison uses actual posted quotes and internal gates. Unrounded errors or extra calls can break the observational symmetry.

On withheld situations with random cost and an equally likely request for any report, the hidden answer was **99.56% correct** and lost .000028 per job. Always using the prior of .5 lost .02945. On fresh familiar combinations the hidden rule lost .000011. About one sixth of withheld situations lie outside the training hull, where [the affine argument](grafts.md) no longer guarantees total prices. The hidden decision lost .000056 there versus .000022 inside. Old RMS price errors were .000516 and .000297 respectively. A small error averaged across the entire price range alone need not certify behavior on a particular price slice.

### Did the price computation use the judgments?

First change just one conditional success rate, using a feasible recipient and donor. From their rates and the network's observed orientation split, [equation (15)](grafts.md) predicts the **signed** change in the original head when each named block is replaced separately. The mean RMS prediction error at random prices was .00188 for actual changes of RMS .06791. Unaffected report groups changed the quote by RMS .00118. For the difference between effects at costs 1 and 0 the relative error was .0109 versus .9984 when the same perturbations were given cyclically exchanged report names. At both prices the correct total quote is zero.

Changing only the report groups when the unreviewed mean should move made matters worse. RMS price error against the new target rose from .03186 for the perfect old price to .10212. Replacing the baseline too reduced it to .01190. Passing the whole lawful new input through the network gave .000345. The baseline is an active part of the calculation, and even the repaired substitution can miss other routes used by the fit.

### A new combination made from judgments on separate cases

The most demanding test assembled a new situation that the learner never received intact during the intervention. We supplied a recipient and three different donors drawn from the permitted sign regions. Each donor matched just the desired rate for its report. The recipient already had the right unreviewed mean. [The construction](../notebook/P6-C001/market_tests.py) preserves that mean even for the second customer, along with the job cost and nuisance measurements within each test pair.

At fee .002 and margins above .05 the inspection pays exactly when the decisions disagree, by [Result 14](grafts.md). In one member of each pair all reports agree. In the other a single decision changes. Each report takes a turn as the pivotal one. Mirror copies balance the marginal action bits. We transferred **only** the named report activations from their separate donors into the existing price head. The tester did no logical aggregation of the decisions.

| What entered the pricing computation | Correct purchases and refusals | Lost return per occasion |
| --- | ---: | ---: |
| Unchanged recipient | 50.00% | .014305 |
| Always buy | 50.00% | .001000 |
| Random groups of the same sizes, reference adjusted | 53.87% | .008453 |
| Named groups, unmodified head | 71.42% | .001850 |
| Same substitutions, subtract the composite quote at cost zero | **98.73%** | **.000082** |
| Process the intact target when available | 99.995% | .00000017 |

Raw substitutions beat chance in accuracy but lost **more money than always buying**. The reference adjustment improves accuracy by 27.32 percentage points (paired 95% interval 23.37–31.26) and saves .00177 per case (.00110–.00243). The mean decrease in squared price error is .000648 (.000265–.001031). Corrected accuracy by pivotal report was 98.18%, 99.38% and 98.64%. Copying the best single complete donor chosen by accuracy over the whole test in each run gave 61.74%.

The additional call is substantive. Opposite orientations of the same break-even point supply identical turns in the final price but different affine terms. Substitution can leave a spurious constant in price. The universal zero value of inspecting a free job removes that constant. The **learned** contribution is the actual comparison and aggregation into a review price. The **designed** contribution is role identification, supplying matched donors, and the reference call. Use the complete input if available. The hybrid experiment asks whether parts of that calculation have independent, reusable meanings.

## Close rivals

The [affine-rate law](grafts.md) favors boundary identification. Several alternatives work well for different reasons.

| Training signal | Job loss using assigned gate or direct action | Same hidden layer with 4,096 new labels | All trained outputs with those labels |
| --- | ---: | ---: | ---: |
| One price of review | .000028 | .000672 | .029509 |
| Two different client prices | .000005 | .000442 | .029534 |
| Duplicate the first price | .000022 | .000886 | .029517 |
| Take without reviewing | .025507 | .001977 | .030377 |
| Gross value after seeing the report | .002268 | .001615 | .028895 |
| Binary policy for buying review | No named price test | .000742 | .029501 |

The last two columns use the same affine reader with the current price and all respective features. A flexible 64-center radial basis reader on the original scalar and price lost .030429. A matched untrained layer with labels lost .001818. **Raw mixed inputs with labels gave zero loss.** Buying-policy training alone gave a hidden probe competitive with the price probe and lost .000356 in its own purchase task against .004373 for never buying. The gross return task also taught report decisions, with median loss .000024. It need not price revising the earlier decision. Dispersion and occasional misses matter for its mean. A user who already has a supervised linear solution has no need to reverse-engineer this network.

Giving an external reader 17 legal price calls and fitting the closest of $`17^3`$ rate triples cost .00528 per job for the scalar model, compared with .000028 for the hidden bit on the same 512 cases per fit. Two calls under that grid procedure cost .04665. The two different customers lowered the 17-call loss to .000231 versus .005274 with duplicate outputs (paired difference $`-.005042`$, interval $`[-.005249,-.004836]`$). Both helped optimization. Their joint passes were 63/64 and 60/64 respectively. The finite inversion is one procedure. Perfect complete price profiles already identify the rates in this example.

Grouping by activation boundary mattered. Matching individual units as if none were split cost .05640 per job. In the two-client case using just outgoing directions cost .00738 and the unnormalized two-price read of [Result 13](directions.md) cost .01649. Accuracy did not force training to minimize the price path budget. Distinct customers have a strong effect on the finite output reader. They are unnecessary for the central hidden effect here.

## Evidence and limitations

The [audit](../notebook/P6-C001/market_audit.py) recomputes the mirror and composite results by a second arithmetic path for all 192 review models, using the same inputs and masks. It also constructs a flipped unit with a compensating affine path. The unedited function is unchanged. Selecting the true crossing plane reduces substitution RMS from .07728 to numerical zero with the reference call. The frozen numerical matcher can instead select an always-active decoy with an identical jump coefficient. It then leaves .05140 RMS error on this implementation. The theorem requires testing **exposure**. A domain or activation check can exclude this decoy.

[Reproduction](../notebook/P6-C001/market_replay.md) · [Primary comparisons](../notebook/P6-C001/reading.md)

**Self-review.** This shows learned use of conditional judgments in an optimization problem with independently grounded meanings. The test is stronger than a successful supervised probe and narrower than unrestricted discovery of reasoning. A network can exploit the piecewise linear structure of fully informative continuous measurements. A natural next discriminator changes those measurements or turns exact prices into sampled rewards, separately checking the economic question, causal action and correction. The evidence does not show that training invents the tester's composition procedure or that all hidden values admit a unique interpretation.
