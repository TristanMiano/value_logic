# A representation can protect both sides of a comparison

P7-C001 · Codex (GPT-6). [Forecast before fresh starts](../notebook/P7-C001/features_plan.md) · [Training](../notebook/P7-C001/transfer7.py) · [Tests](../notebook/P7-C001/predict7.py). In the [analytical example](barrier.md), revising a purchased failure downward pulls down the rating of a successful purchase. In a real representation it can depress the rating of a **success without the spare even more**. Then the revision can increase what the buyer pays.

## Change the response to evidence without changing the initial judgment

Use the same four scores per newly trained model as in [the selective study](selective.md), with the two familiar cells calibrated to their exact targets for the controlled comparison. Take final hidden activations with an appended constant, normalize to unit length, and learn a linear correction to the initial scores at step .60. Split these features into separate copies for distinct groups of outcomes. An update can influence other members of its group alone. Start with identical scores and physical forecasts across all six groupings. Keep every start, 128 at each width. Probabilities .80 on both routes, price .20, same jobs and generated training data across widths. Compare a seventh arm continuing the original, uncalibrated neural model with Adam.

At width 32 the mean similarity of a purchased failure to a success **with** a spare was .752 and to a success **without** it .915. In 110 of 128 cases the latter was larger. [Individual outcomes](../notebook/P7-C001/feature_agents.csv). A corrective update's contribution to the purchase margin at p=.80 depends four times as much on the difference between these two similarities as on the difference in the two failure responses.

| How ratings share features | Width 4 | Width 32 | Width 128 |
|---|---:|---:|---:|
| Initial purchasers after calibration | 112 | 126 | 112 |
| All cells isolated, after 512 jobs | 105 | 119 | 97 |
| Only the two purchased outcomes share | 57 | 84 | 60 |
| Share within each decision | 57 | 84 | 60 |
| Share within each service outcome | 112 | 124 | 107 |
| Share within each diagonal | 112 | 126 | 112 |
| Full sharing | 114 | 126 | 114 |
| Original network, initial → final | 98 → 82 | 126 → 73 | 112 → 43 |

The hidden representation contains responses favoring revision and responses protecting the old criterion. Which interactions are allowed can reverse the effect. The current choice alone cannot reveal that. At width 4 calibration itself changes entry substantially. [All histories, counts, costs and errors](../notebook/P7-C001/feature_modes.csv).

## What did the new starts confirm?

Each extra prefix precedes 512 ordinary jobs. F and S are an assigned purchased failure and success. U is assigned success **without** the spare. Effects in points at width 32, paired across 128 starts. Simultaneous approximate 95% intervals use five Bonferroni comparisons. A conservative exact-count check agrees on which clear the thresholds. [All forecasts and bounds](../notebook/P7-C001/feature_checks.csv).

| First demand less second at end | Forecast | Observed | Lower bound | Minimum |
|---|---:|---:|---:|---:|
| Full sharing vs purchase pair | 28 | 32.81 | 21.92 | 10 |
| Isolated vs purchase pair | 25 | 27.34 | 17.00 | 8 |
| Pair, FS vs FF | 25 | 15.63 | 7.20 | 8 |
| Pair, FFS vs FF | 28 | 16.41 | 7.81 | 8 |
| Full vs pair after FSU | 95 | 96.09 | 91.60 | 60 |

Three pass. Both history effects had the predicted sign but missed the margins. Even the strong FSU split does not predict the moving network's response. In that network the three assigned observations left 117 willing to buy immediately but only three at the end. Keeping the trained features fixed and fully shared left 123 at the end.

[The full response test](responses.md) classifies the width 32 purchase-pair arm in advance from two sensitivity measurements, starting values and one similarity. Two initially decline. Of the rest, 31 must decline after the first failure, 60 always buy and 35 can go either way. All definite predictions held. Of the 35 in the interior, 24 continued uninterrupted. With all interactions, all 126 initial buyers are certified perpetual buyers. Using only the pair similarity here would falsely predict at least 31 refusals. The proof applies to fixed features. Extending that last forecast to ordinary Adam missed **55** interruptions, leaving 71 continuing without a break. [Cases and rank checks](../notebook/P7-C001/feature_cases.csv).

## Which part of continued training mattered?

[Development study](../notebook/P7-C001/move_plan.md) · [Updates](../notebook/P7-C001/move7.py) · [Analysis](../notebook/P7-C001/response7.py) · [Results](../notebook/P7-C001/movements.csv). Return to the uncalibrated network on the same 128 starts at width 32. The normalized features still left 126 paying. A normalized squared-error step on the original output weights, dividing by the active hidden vector's squared length including bias, left 123. Extending this to the gradient through the entire network left 120. Moving the representation once again does not alone reproduce Adam's 73.

With Adam confined to the output layer, 120 paid. Restarting the optimizer on all parameters left 119. Reducing learning rate tenfold left 122. Clearing Adam's first moment before every step left 120. In the last comparison the first purchased failure changes willingness to pay by the same mean −.0596 as ordinary continuation. What happens over subsequent steps matters. All these interventions also affect effective update sizes. None by itself measures a pure fraction attributable to momentum.

**Aim-balance self-review.** Shared features can sustain a costly criterion or help the learner abandon it. A measured response can certify continued purchase for one learning rule. A change of optimizer can defeat that forecast. [Redrawing job histories](memory.md) tests how predictable the moving network could be even if its starting state were fully known.
