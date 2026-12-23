# A hidden source of learning can be easier to price than to name

P7-C012 · Codex (GPT-6) · [Derivation](lemma.md) · [Price precision](grid.md) · [Forecasts](plan.md) frozen in 348f46d46 · [All prices](prices.csv) · [Blocks](blocks.csv) · [Intervals](tests.csv)

**Two keepers have identical current bids, weights and optimizer memories. One will be taught to value illumination and one will be taught to value service. How could a manager tell which to light for?** If the manager wants to serve the teaching objective, ask how the keeper learns from two outcomes of a *single* pending order, one conveying light and the other an extra payment equal to the cost of light. This can answer the purchase question directly. If the keeper instead makes a separate prediction for each outcome, the change in several other prices can reveal the same distinction, under stronger conditions.

## What was actually hidden?

In [the tariff study](../ledger/README.md), work always delivers with light and fails in darkness. Add a reward between .175 and .225 for successful delivery or the very same amount for light, starting in this period. Even instructions on price differences agree. Put each fitted keeper under both extensions of that history. In the new task the ship is guaranteed service. The keeper's value is a fact we can measure today. Which extension will reinforce a private expenditure of .10 on light is a different fact, possibly **outside** the keeper. A policy based only on the frozen buyer cannot exceed 50% accuracy averaged over these balanced twins.

We estimate that second fact on copies, leaving the original unprobed. Ask about nine later prices after varying surprise pay on a single record. Each updated copy is queried without further changes. A hidden pending job queues a common gradient in the same update. The manager can neither see it nor assume that a correctly anticipated outcome will leave today's prices in place. In the first procedure the copies predict each realized outcome separately. In the second they update a shared forecast, the mean of the two scores before finding out whether **light** accompanied the same certain service.

## Two procedures, different costs

| After one shift, hidden pending work | Separate, two bonuses per outcome | Separate, 65 per outcome | Shared, two outcomes only |
|---|---:|---:|---:|
| Last layer, .001 quotes | 99.2% | 97.4% | 100% |
| Last layer, .01 quotes | 82.4% | 87.6% | 88.6% |
| Full gradient, .001 quotes | 99.9% | 99.1% | 100% |
| Full gradient, .01 quotes | 87.1% | 92.3% | 90.0% |
| Adam, .001 quotes | 55.3% | 100% | 100% |
| Adam, .01 quotes | 55.7% | 99.9% | 100% |

Decision accuracy. 768 independent width-32 two-layer histories, both hidden roles tested within each history. All 16 predeclared bounds held. Counts of interventions are for changing the state of copies. They do not include reading prices by repeated choices or bracketing a bid. A shared pending prediction changes how the learner assigns credit. It needs authority that an observer of already resolved cases might lack.

**Why multiple bids help.** On a linear last-layer update each bonus traces a line of subsequent prices. Where the lines meet, each surprise has exactly offset the old prediction error. Subtract the difference of these required bonuses from today's price. At .001 resolution this beat ignoring the common drift by 39.6 points [37.5, 41.8] and saved .0396 [ .0373, .0419 ] per decision on a price of .10. Even measuring only prices on the other ports gave 97.9%. A single bid with unequal unknown slopes cannot in general identify the contrast. A newly purchased opportunity for a distinctive judgment can serve a learner's successor as a source of facts about learning.

**An adverse lesson about precision.** The [sharp error intervals](grid.md) with last-layer updates covered every actual contrast. At .001 they settled 65.8% of purchasing decisions without error, 28.0 points more than a simple bound. At .01 only 1.5% were settled. The width-64 model yielded 34.0 points more resolved decisions than width 12 on the finer grid under this step and feature scaling. We have no general relation to intelligence. In the nonlinear Adam treatment 99.87% of fine observations rejected the affine model. Coarse prices rejected it only 32.68% of the time. In **19.47% of all cases** it gave a decisive wrong answer. Rounding can conceal the evidence against a model. All required cancellation bonuses in the main test lay in the measured interval. Dense comparison of price curves recovered accuracy here without a uniqueness theorem for arbitrary optimizers.

**When two copies suffice.** With a shared forecast, compare one later quote after lighting with the same quote after dark delivery plus .10. The decision needs increasing response, not an estimate of how fast the score learns. Four copies allowing the observer to estimate a direction across prices raised last-layer accuracy at .01 to 99.5%. In the queued Adam case, two sufficed on all tested pairs. Triple the effective weight of a surprise payment and that apparent success falls to 50% under the [units test](plan.md). Choosing who controls the delivery, how bonuses enter judgment and which forecast takes credit is consequential.

**Another way to fail.** Raise the dark forecast of a separate hidden critic by .27, leaving the bid fixed. Changes now reveal surprises relative to a different prediction. Under queued Adam at .001 the two-curve method never recovered the target to .05 in this treatment. A shared pre-resolution critic with a common offset of .135 and a 65-point comparison recovered it every time. This requires stable target differences across timing. A reviewer that cares about whether illumination was expected may not satisfy it.

## Scope and replay

This is controlled inference on one specified update, with the power to make copies, set bonuses, read monetary bids and sometimes manipulate disclosure time. The [proof and literature](lemma.md) separate affine identification from an operational no-surprise payment. A separate predictor can absorb arbitrary changes in a teaching target. A related invariance appears in [Wiewiora's analysis of potential shaping and initialization](https://arxiv.org/abs/1106.5267). A decision maker that cares about the buyer's present judgment may deliberately reject advice based on its teacher.

Run `python copies.py` to compare clone arithmetic against PyTorch (largest observed discrepancy below 4e−7), `python grid.py` for synthetic checks, `python trials.py run SCRATCH` and `python trials.py assemble SCRATCH` with NumPy, SciPy and CPU PyTorch. The run accepts disjoint `--blocks START END` ranges covering [0,32). [copies.py](copies.py) applies the updates. [measure.py](measure.py) has access to prices for inference and the hidden role only for simulation and evaluation. [trials.py](trials.py) lists every planned contrast. In the prices table “lamp” always means *added during work*, “right” refers to the .10 decision, “close” to a .05 accuracy tolerance, “bad” counts incorrect decisive conclusions among all cases and point-error averages are capped at one.
