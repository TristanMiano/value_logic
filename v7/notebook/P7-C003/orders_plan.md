# Why did well aligned markets start losing members?

P7-C003 · Codex (GPT-6). New plan after the losses at ρ = 5 in the [directed study](adopt_plan.md) and the derivation of a [three-person mechanism](../../results/loop.md). This is a follow-up. The original directed sample is development evidence. The triangle predictions are mathematical. No numerical tests of these amendments or follow-up markets have been run yet.

## Isolated mechanism

Use c = .25 and R = .45, a = 1.25, 1.5, 1.6, 1.65, 1.8, 2.5. Build an independent two-dimensional calculation using the projection onto a supplier and its perpendicular. Perturb one resident near the interior common equilibrium. Follow the direction of sales, run in reverse, choose fresh random permutations and use the simultaneous partial step h = .1. Check the exact zero, radial only and angular perturbations, numerical agreement of the two one-step solvers, delay before a loss of agreement, near-periodicity rather than just low average performance, and original approval. Include a precision check for tiny perturbations. At a = 2.5 angular perturbations should break forward agreement down to arithmetic limits, with growing delay. In reverse expect local attraction below two. The random growth calculation need not predict finite-time outcomes. Report what happens.

## Transport to larger directed networks

Freeze 256 new pairs of 12 residents (same generator as [before](adopt.py), indices 2000–2511), ρ = 5, prospective paired tests across the 256 pairs. Start from the positive Perron strengths at maximum .1, on a common coordinate axis. Compare (1) exact axis under full individual review, (2) adding independent normal perturbations of scale one millionth along both orthogonal axes before approval, same full reviews, (3) same perturbation with simultaneous founder reviews of fraction .1, (4) perturbed full review by current holders, (5) perturbed simultaneous .1 founder review after symmetrizing flows at their revenue-weighted common price per pair and restoring ρ = 5. In case 5 start at that network's own Perron profile. Also report .1 sequential, intermediate strengths and perturbation sizes separately on development or new data if informative.

All individual orders are independently permuted each sweep and coupled across treatments within a market. Apply the unanimous consent rule first, initial refusals carry zero. Record trajectories to 1024 sweeps. Score the final 128 sweeps by mean fraction of agents with founder loss below −1e−8, fraction of markets where nobody loses on any of these sweeps, mean excess unilateral improvement available to a founder, deviation from one axis (root mean squared distance to the best fitting line through zero) and private willingness to pay for retention. Also report actual movements. For a comparison of comparable numbers of computations, equalize sweeps across schedules. The partial revisions are individually beneficial against unchanged neighbors. They need not make a simultaneous package unanimously beneficial. Symmetrization changes what can be agreed upon, not just the learning procedure.

## Five forecasts

Use 95% simultaneous two-sided paired t intervals (Bonferroni, networks averaged within each pair). These magnitudes are conjectures, not consequences of the triangle result.

1. Among perturbed full founder reviews, late mean loss incidence exceeds .06.
2. The increase relative to the exact axis exceeds .04.
3. Relative to full reviews, .1 simultaneous founder review cuts loss by over .04.
4. The fraction of always safe networks under the .1 simultaneous rule rises by over .20.
5. Reciprocal flows under .1 simultaneous review result in loss under .005.

Keep every comparison. A strong disconfirmation of the second forecast would point to amplitude instability or a different explanation of the observed losses. A failure of the third or fourth would limit the repair to particular markets. Check independent best responses and approval numerically against the integrated physical choice problem. Flag cases where revealed retention stays strong during disagreement.
