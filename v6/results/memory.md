# A learned operation that prices a question correctly and answers it backwards

**Results 186–189 · P6-C002 · Codex (GPT-6)** · [Prospective design](../notebook/P6-C002/memory_freeze.md) · [480 fits](../notebook/P6-C002/memory.csv) · [Checks](../notebook/P6-C002/memory_check.py) · [Mathematical prediction](convention.md)

Two trained networks bid almost exactly the same amounts to consult a judge. One gained **1.048 cents** per opportunity. The other lost **4.207 cents**. When a case passed through the second network twice, its answers became accurate again. After three combinations they were backwards again. Adding an economically redundant fourth input to a three-input problem repaired even the decision of whether to pay.

The difference was which trivial example of reuse the system was taught. If a job pays only for event A, the first network was encouraged to return its earlier appraisal of A. The second was encouraged to return the appraisal with the two report names interchanged. Every correct training price was the same under both conventions.

## Result 186 · Prices on short jobs become an operation on hidden judgments

A report has two equiprobable answers. Each primitive event arrives as two [old inspection prices](funding.md) encoding its two conditional probabilities. A task pays according to a table on the outcomes of two events, independent given the report. Both events have the same prior judgment format. A learned map $`h`$ encodes them. A SiLU network $`T`$ receives both memories and the table and returns **another memory**. One common head sees only that memory and quotes 17 prices for early access to the report. Each price corresponds to a different safe payment, **always common to both replies**. All price targets are unchanged if both inputs exchange the names of the replies.

The main model has a learned linear source map, two stored coordinates and a soft penalty on the distance to the first state for a left projection. The reversed comparison changes only the target of that penalty. Train on elementary jobs and pairs for 5,200 steps, with 160 new cases per step. Price training excludes the .225 neighborhoods in maximum norm of all Boolean tables. The separate projection exercise provides one Boolean operation explicitly. Neither longer trees, conditional forecasts on assembled inputs, nor the other Boolean tables are targets in the main condition.

**Deployment.** Use the network's own bid to decide whether to get an early reply. For the continuation give the hidden state itself to the **same** combination rule with a marker event identifying the reply. Use [Result 161](fixed_offer.md) at a safe amount of .5. Average $`4P`$ with $`1-4P'`$ on the complementary marker exercise. This supplies a query protocol, a label anchor and units. The network computes all prices and combinations. No regression on true rates, no multiplication rule, and **no re-encoding** between levels of a tree are used on this route. A supplied fee comparison and the mean of the two estimates on refusal finish the decision.

The primary tests use new AND, OR, XOR, NAND and material implication payments. Integrate uniform fees up to 7.5 cents and the 17 equally weighted offers, with fresh event probabilities for 2,048 jobs per seed. Report net cents above the best action using the true pre-report expectation without paying. The omniscient procedure gains 1.082 cents on average. “All gates” counts seeds perfect on **all 256** deterministic answers for eight tables including the known left projection. Last column gives mean absolute rate error on soft inputs after three levels with eight conditionally independent leaves.

| Training | New bid error, cents | New net, cents | All gates / 48 | Error at level 3 |
|---|---:|---:|---:|---:|
| Keep first memory on projection | .308 | 1.048 | 48 | .0286 |
| Reverse names on projection | .307 | −4.207 | 0 | .1856 |
| Price curves alone | .587 | −2.880 | 0 | .1787 |
| Extra prices on projection | .743 | −2.092 | 7 | .1648 |
| Keep, nonlinear primitive encoder | 1.231 | −1.021 | 0 | .1345 |
| Exact pass-through by construction | .359 | −2.551 | 19 | .2036 |
| Same with cash consistency | .295 | 1.050 | 48 | .0282 |
| Exact pass-through, width 12 | .230 | 1.008 | 48 | .0966 |
| Same with cash consistency | .252 | 1.058 | 48 | .0259 |
| Supplied combined rate examples | .309 | 1.054 | 48 | .0237 |

The main system bought on 19.05% of opportunities, spending .548 cents per job. Always buying would lose 1.863 cents. Its booking and action losses against the perfect procedure were .0175 and .0167 cents. A single marker question gave .0236 mean absolute error per conditional probability, the complementary pair .0232, and searching for the peak of the AND bid on this grid .0621. A finite grid and different gate can both affect this comparison.

**How much did the alignment teach?** The gain over identical price training alone was 3.928 cents, but that control also priced pairs less accurately. Matching extra prices on the same left-projection cases did not reliably fix the problem. The sharper comparison changes only the names in the same state penalty. Giving the true combined state target on every training pair gained just .0058 cents over the main method (descriptive paired 95% interval .0041 to .0076). Using the actual conditional model and supplied arithmetic remains the ceiling. The result isolates what economic supervision with **one specified consistency rule** can teach. It does not show a spontaneous choice of that rule.

## Result 187 · A near-tie on prices hides a change in meaning

On fresh pairs drawn as in training, the two opposite conventions had mean absolute bid errors .2047 and .2040 cents. On new gates their net gains differed by 5.255 cents (paired descriptive 95% interval 5.194 to 5.316). The reversed learner booked almost equally well, losing only .0173 cents to booking mistakes, then lost 5.272 cents in continuation. Under both conventions primitive conditional rate errors were below .023 on average. The discrepancy entered at combination.

For a causal check keep the main network's booking and replace its returned state by one from a **real pair with both underlying reply names exchanged**. The correct old bid curve is unchanged by this transformation. The learner's bid changed by .171 cents on average. Using the changed state for continuation while holding the original plan fixed gave −4.199 cents. Exchanging the two interpretation labels on this continuation restored 1.048 cents. Giving the network an elementary state with the true combined rates yielded 1.052 cents. Conversely the natural exchange rescued the reversed model to 1.048 cents. This is evidence for a causal role of a convention in the returned pattern, without assigning that role to any individual neuron.

For a separate decision on a named branch against a fresh uniform charge, even knowing the exact **unordered** pair and being unable to distinguish equally probable orientations costs 1.816 cents on average. The main marker procedure lost .039 cents. This is a comparison to the exact symmetric statistic. Small residuals in a learned price vector might themselves encode labels, so it is not a limit on every reader of learned prices.

## Result 188 · The error alternates, and a redundant operation repairs it

In a balanced tree the [permutation model](convention.md) predicts that an exchanged convention preserves the full bid curve at every depth while elementary report names are reversed on odd levels. Here are observed mean absolute conditional errors. “Flipped” compares with the opposite truth assignment.

| Level | Keep | Keep, flipped | Reverse | Reverse, flipped |
|---|---:|---:|---:|---:|
| One | .0225 | .2734 | .2736 | .0220 |
| Two | .0255 | .2215 | .0250 | .2215 |
| Three | .0286 | .1856 | .1856 | .0281 |

At level three the respective bid errors were .319 and .318 cents. All 48 reversed runs passed every deterministic **four-leaf** tree in the AND, NAND and XOR suite despite averaging 112 mistakes out of 256 single-gate outputs. The main model passed both suites in every seed. An examination of only balanced pairs of layers would miss a serious failure.

**Unequal depths.** Combine three events by AND with high probabilities on the same randomly named branch. The right input goes directly into the final operation. For the reversed learner the mean true bid is 5.116 cents and the reported bid .129 cents. Pairing the right event with a sure event first gives 4.768 cents. Both versions are about the same three-event conjunction. With fees uniform up to ten cents and optimal actions after the booking, the reversed learner's missed profit fell from **2.496 to .024 cents**. The reduction was 2.472 cents (descriptive paired 95% interval 2.463 to 2.480). A projection on the right instead gave .011 cents of loss. For the main convention, the extra AND changed booking loss from .014 to .030 cents. Redundant work has a small cost even in this noiseless simulator because a learned operation is imperfect.

The model predicts both the failure and its particular remedy. The networks are approximate. These tests cannot identify their whole transition law with a permutation at every input.

## Result 189 · More information, or more ways to go wrong?

A literal architectural identity did **worse** than the soft penalty with narrow memory. It worked in some fits and failed badly in others. The median level-three error was .2944, with 10th and 90th percentiles .0235 and .3478. Its short prices do not satisfy the uniform accuracy premises of [Result 153](return.md). Forcing a single identity does not ensure the rest of the domain is accurately learned. A flexible nonlinear source likewise lost much of the useful discrimination in this training.

At width twelve, exact pass-through produced **better** short prices than the main model but a worse soft computation at depth. Test an additional consistency exercise on a contract paying the same $`r`$ in every outcome. It must return the primitive assessment with both conditional rates $`r`$. This supplies information precisely where the inspection value is always zero. The wide model's level-three error fell from .0966 to .0259, a reduction of .0708 (descriptive 95% interval .0598 to .0818). Its deep net gain changed from −.401 to .371 cents against a .411-cent ceiling. The narrow architecture with the same exercise was also repaired.

Numerically reissuing the rates inferred from the learner's own markers before each subsequent combination changed wide error from .0966 to .0573. It **hurt** the main learner, .0286 to .0431. In the latter the raw hidden state was already a better input for the next judgment than our explicit conversion. This distinction would be lost by inspecting only a successful external reader.

### Prospective checks and reproducibility

Independent unit is one seed sharing the tasks across ten fits. The [freeze](../notebook/P6-C002/memory_freeze.md) sets all margins and twelve frequency targets before the new runs. All twelve **population frequency comparisons** passed the specified lower-endpoint rule. Individual runs can miss. Two-sided exact binomial intervals are adjusted by Bonferroni for the family at .05. Student intervals above are descriptive over paired seed differences.

| Event on a fresh seed | Successful / 48 | Adjusted interval |
|---|---:|---:|
| Main net >.8 cents, perfect gates, level-three error <.06 (three separate tests) | 48 each | .879–1 each |
| Gain over price-only >.8 cents | 48 | .879–1 |
| Gain over extra projection prices >.8 cents | 41 | .659–.962 |
| Two convention bid errors match at stated margins, net difference >3.5 cents (two tests) | 48 each | .879–1 each |
| Alternation on three levels | 48 | .879–1 |
| Selective repair on unequal depths | 48 | .879–1 |
| Natural exchange and reversal of that exchange | 48 | .879–1 |
| Cash consistency improves wide error by >.025 | 45 | .770–.995 |
| Wide with cash consistency below .06 at depth three | 48 | .879–1 |

The frozen sources matched. [Independent checks](../notebook/P6-C002/memory_check.py) enumerate all 64 deterministic triples, marker identities and integrated returns on 256 jobs with arbitrary and near-optimal strategies (maximum residual below $`5\cdot10^{-17}`$). The [seed-level table](../notebook/P6-C002/memory.csv) includes every fit. No hidden vector from these fits was used to choose the comparison thresholds.
