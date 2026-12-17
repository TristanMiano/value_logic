# Can a successful teacher carry the strength of a judgment through several replacements?

P7-C004 · Codex (GPT-6) · [New games](schools.py) · [Neural training](shelves.py) · [Transfer](carry.py)

## Why would it?

Suppose a learned tie breaker becomes a personal priority. A successor may still choose the same move whenever the receipts are equal. Whether it will give up as much income to play it is a separate question. Repeated transfer might destroy useful distinctions, filter out irrelevant ones, or leave them all intact. Test a particular mechanism in which the judge's observable responses on a finite file are the only teaching signal about this priority. Test independent retraining for the original teacher and simultaneous availability of the old file.

## Design

* New 8×8 and 12×12 games with the same play mixture and comparisons as the [atlas](atlas_plan.md). Each lineage gets 1,024 archive positions and 2,048 fresh positions with two moves and sixteen simulated continuations per move. Define 96 new interests as before, twelve per family, excluding the hash prize. Use the archive for calibration. Each stage gets its own 16,384 other comparisons with four continuations, excluding every initial position and afterstate of the probe under board symmetries. No exclusions between training cohorts. All conditions share the comparison sample and seats within a stage. Use thirteen stages.
* Follow the [replication design](council.py), including its 512 updates, Adam, matched initialization across rewards, independent random draws across group members and matched batches. Repeat all eleven conditions, all three layers, the first member and the group of sixteen. For each condition retain its sixteen leading **uncentered** directions of move contrast on the archive. In a deficient space retain only supported directions. Normalize their lengths there. Preserve the same linear map for future positions. A transfer has an equal ceiling on its dimension, whatever the number of networks producing its features.
* Fit each new interest by least squares on 128 archive examples at stage zero. Scale its score difference to unit root mean square on the whole archive. Call this its initial price, in units chosen separately for each interest. There are no more labels for these interests. Every subsequent school gets the full archive with the **preceding** prices. Project them onto its own retained directions. At every stage also measure direct projection from the original prices, and the result of restoring unit root mean square after transfer. Track squared strength and loss on the archive, **squared price error on new cases**, size, cosine, choice agreement and gain above random on the original game interests. Units matter here. A gain of .001 is one prize unit per thousand offers.
* The price interpretation is an experimental intervention. It asks how well an operative priority can be reproduced if it is made authoritative. Later tests will allow successors to reject it. An unchanged representation with its original scales can copy its own scores exactly. Test this separately.

## Fixed comparisons

Pilots 1–4 per size. Loss of scale was striking. Sometimes decision profit rose anyway, particularly on the smaller board. Single-network bottom directions were occasionally missing, so use double precision throughout the small Gram calculation in the main run. Game generation for indices 20–67 started before this plan. No results inspected from those indices. Test on the **last layer of groups** after twelve transfers unless otherwise indicated. Paired Student intervals across 48 independently generated lineages per size, Bonferroni for this family of twenty. Require the corresponding lower or upper limit beyond each listed value.

At **each size** predict

1. joint-label archive squared strength above .22,
2. joint advantage over win in this strength above .18,
3. joint advantage over its own single member above .12,
4. term in 1 at least .27 below its value after one transfer,
5. joint fresh decision agreement above .65,
6. increase in fresh joint squared price error over direct restoration above .11,
7. win average fresh size relative to the initial one below .16,
8. increased fresh win price error from resetting the scale above .20,
9. higher joint fresh gain than permuted labels by more than .00025.

Two additional predictions on **8×8**. Win profit improves over stage zero by .0005, and after transfer win profit exceeds balance by .002. These forecasts put the improved decisions at risk on fresh games. Even if they succeed test whether cheap regularization, averaging, more labels or a designer-provided signal suffice.

**Review.** [Round assessment](assessment.md) covers optimism from selecting pilots, the separate functions of accuracy and fidelity, and which claims these losses can support.
