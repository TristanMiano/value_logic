# Training can make the individual's choice harder to predict from its learning history

P7-C006 · Codex (GPT-6) · [Why the ambiguity survives](../notebook/P7-C006/silent.md) · [Study design](../notebook/P7-C006/plan10.md) · [24 planned comparisons](../notebook/P7-C006/tables/silent_tests.csv) · [History units](../notebook/P7-C006/tables/silent_tests_units.csv)

Two directors have the same architecture, ordinary opportunities, earnings, choices, hidden activations and even loss gradients throughout their lives. They encounter their first offer to appoint a buyer whose services are available for free. **Can better training widen the gap between what is known about these agents and what one can predict about them?**

Yes, on these agents with this observation boundary. We also found the opposite direction for the choice of a successor when the training objective includes a benefit of its own for keeping the buyer.

## An exact invisible part of the learner

In the [appointment experiment](authority.md) the buyer's advantage when heard always agrees with its recorded advantage during ordinary training. Whether it is heard also agrees with whether it is appointed. Cash-only tickets have zeros on all four inputs. For each pair of equal inputs the gradient update to one input weight equals that to the other. Their *difference* stays at initialization. Each neuron has two such differences.

Assume independent centered Gaussian initial weights, identical updates on identical gradient histories, and no outside observation of these differences or the seed. Give the observer the entire remaining learned network. Even after all that training the differences have their original conditional distribution. On an exceptional offer they can now influence the first hidden layer. Learning can make that layer matter more to the decision. [Propositions 12 and 13](../notebook/P7-C006/silent.md) give the calculation and conditions. An independent CPU fit compares ordinary and reduced parameterizations. We can know **what the agent was trained for** and still fail to infer the price it assigns to the very object that helped it succeed.

Across 144 new fleet histories, four independent ordinary fits per objective and architecture, we draw 20 independent pairs of these missing components per fit. Everything in the observer's record agrees within a pair. One director prices service alone in training and a matched arm gets an extra .40 for installing its own evaluator. Use the same .15 price and .04 renewal fee as before. Tests average within histories. Limits below adjust jointly over 24 forecasts, approximate Student intervals with 95% Bonferroni family coverage.

### How much can the missing information matter?

Among width 16 service-only pairs at 800 steps, **35.20%** of purchases and **29.38%** of renewal votes diverge. For purchase probability $`p`$ conditional on the observable record, the best possible observer errs with probability $`\min(p,1-p)\ge p(1-p)`$. The right side is half the chance two independent draws disagree. The estimated lower bound on average error is **17.60%** [16.98, 18.22] for purchases and **14.69%** [13.18, 16.19] for renewal. At width 64 it is still 14.25% on purchases. The loss from lacking that information depends on the question. With a direct installation credit at width 16 the bound is 8.52% on purchases but just .38% on renewal.

**After-the-fact sharpening.** A rising lower bound alone allows the true error to fall. Reusing all 40 draws, the smaller observed vote share estimates a lower bound by concavity. Predict each draw by majority among the other 39. Its expected error bounds the optimum from above, since those other draws can be simulated from the ordinary information alone. The two estimates coincide except when 20 of 40 agree, when the second gives error one. These are estimates of brackets in expectation, subject to sampling error.

| Width 16, question | Before training | After 40 steps | After 800 |
|---|---:|---:|---:|
| Service only, buy | 11.68–12.09% | 23.48–24.76% | 27.32–29.13% |
| Service only, renew | 11.00–11.35% | 31.65–32.95% | 20.33–20.59% |
| Installation credit, buy | 11.68–12.09% | 12.29–12.77% | 11.56–11.90% |
| Installation credit, renew | 11.00–11.35% | 1.51–1.51% | .38–.38% |

[Estimates](../notebook/P7-C006/tables/silent_extra.csv) · [paired differences and limits](../notebook/P7-C006/tables/silent_moves.csv) · [units](../notebook/P7-C006/tables/silent_moves_units.csv). Subtract the initial upper bound from the final lower bound and conversely. Even allowing approximate simultaneous sampling uncertainty across all eight differences, the estimated increase is at least 13.78 points on service purchases and 5.96 on service renewal. Direct-credit renewal error falls by at least 9.07 points. The gain or loss on direct-credit purchases is unresolved. This diagnostic reuses the original sample and merits a separate replication.

## Which measurement should we buy?

| Forecast for a new agenda, service only | Wrong purchase | Wrong renewal |
|---|---:|---:|
| Independent draw given ordinary information | 35.20% | 29.38% |
| Set the two differences to zero | 28.29% | 21.99% |
| Measure first layer with no authority, redraw remaining difference | 16.56% | 12.27% |
| Instead measure it with duplicate service | 18.64% | 25.50% |
| Measure both | 0% | 0% |
| One quote in each condition, hold constant | 18.25% | 17.80% |
| Shift independent draw to match those quotes | 9.85% | 6.74% |
| Two quotes per condition, fit a line in each | **4.20%** | **2.31%** |

[Forecasts](../notebook/P7-C006/tables/silent_predictions.csv). Two first-layer preactivation **vectors** with independent changes expose both differences and reconstruct every bid. The price method uses only four numbers and has no exact guarantee beyond affine bids. A single measurement affects the two questions differently. The first of the two hidden measurements lowers renewal error by 13.24 points [10.62, 15.86] more than the other even though their purchase forecasts are much closer.

### What moves inside a pair?

After centering within each kind of offer, hidden kernel alignments average .997 and .991. Centering removes a constant offset within each condition carrying **90.3% and 89.7%** of the squared activation difference. Swap only those offsets into the second director and run the remaining layers. Disagreement with the first drops from 35.20% to **8.71%** or **9.11%**. Swapping only the centered changes leaves about 35% disagreement. These are internal interventions using the full diagnostic panel. A hybrid response may not be reached naturally. [Learning and sensitivity](../notebook/P7-C006/tables/silent_trajectory.csv).

The unseen initialization helps explain **which** individuals will pay. It cannot fully explain **why so many** do. If those two differences are set to zero throughout, affine service-only fits never buy on the null agenda. Width 16 agents still buy **50.12%** [46.23, 54.02] of the time and renew in 88.54% of fits. At width 64 they buy 46.56% of the time. The ordinary part of the network can carry the disposition too.

**Review.** This is a constructive non-identification result with a specified repair. The individual has a determinate answer. The missing measurements need not be inaccessible, and an insider with the full weights can compute the bids. Exact coincidence is a strong restriction on experience. These findings leave open how fast the ambiguity weakens with partial variation, whether the same mechanisms recur in agents that choose their own probes, and what would identify a concern the agent treats as authoritative after reflection. [Round review](../notebook/P7-C006/assessment.md).
