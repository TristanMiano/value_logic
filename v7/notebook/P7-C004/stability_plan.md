# Would the same teacher reliably produce the same lesson?

P7-C004 · Codex (GPT-6) · [Reason for the tests](similarity.md). Requested by Tristan after [the original specification](atlas_plan.md) was frozen. This is an addition. Original winner comparisons unchanged. At specification, the small pilot grade summaries were open. The full series was still running, scores unopened. No repeated hidden-state comparisons seen on these tasks at lock, apart from the code checks with synthetic data.

## Repetitions and interventions

Run **every** basic teacher, all three hidden layers, sizes 6, 8, 10, widths 32 and 128. Include both signs as separate teachers, the permuted victory control and the vector of 32 rewards. Measure at the main 512 updates and after 2,048. Reconstruct the anchors from the same 24 indices per size in the larger study. On each, train with these paired interventions.

* **Base A.** Original draw of initial weights, minibatch indices and training panel.
* **Init I.** Change initial weights only.
* **Order O.** Change the entire stream of sampled minibatch indices only. With replacement, this changes exposure frequencies too.
* **Data S.** Fresh population of positions, outcomes and associated calibration. Same initialization and minibatch indices.
* **New B.** Change all three, taking I's weights, O's indices and S's panel. This is the primary test.

No reselection of good fits. Keep the same comparisons within each block. Couple the underlying shuffled control permutation by row index. Record untrained alignment and compare with changed input identities and different objectives. Treat each index in one size as one unit. No replicate credit for sharing anchors, multiple comparisons of pairs, layers, positions, students or widths. Untrained, different-reward and factor comparisons are diagnostics. If resuming after an interruption, keep every completed block, regenerate any incomplete block by index.

Use the same held-out games for both representations of a pair. Both panels are [generated independently](second.py), subject to a within-panel symmetry check. Exclude from A's downstream boards any prefix or immediate successor sharing a canonical key with either type in B training. Use the first remaining 256 student positions, 768 translator positions, 2,048 test positions. No training or selection on test. Each new student has the same training positions and jobs across representations. Shared inputs can induce similarity on their own.

## What would count as stable?

**Geometry** asks whether the relationship between boards recurs, allowing unit permutations, orthogonal mixing and uniform rescaling. Use [U-centered linear CKA](similarity.md) on one random arm per test position (always first after random ordering), and again on the signed difference of both activations. **Behavior** asks if ridge students take the same action on the same case after each run, averaging agreement over eight structured families, resolving independent ties by coin in expectation. Random lottery is excluded. Use a joint useful benchmark for each independent A/B comparison of .75 or more on **each** geometry and .80 or more agreement. These are demanding operational targets chosen here. Report continuous values, controls and sensitivity too.

**Recurrence.** For each teacher × layer × width × age, estimate how often all three benchmarks hold on an equal mixture of the three specified games. Use 72 independent size-index pairs. Give simultaneous two-sided Chernoff bounds for the average of independent, possibly unequal Bernoulli probabilities by inverting binary relative entropy, with union error .05 over 66 × 3 × 2 × 2 cells and both tails. Count undefined similarities as failures. Call a profile reliably stable across these settings only if the lower bound exceeds .8. Report which side the upper bound excludes too. Separate setting-specific results descriptively, including all teachers. Estimates and coverage are model-based under independent random seeds. More favorable thresholds, other metrics and mechanisms are exploratory.

**What survives despite a change?** Compare separately fitted students' expected prizes, high-stakes disagreements and sign predictions from the fitted angle. Apply A's reader to B's coordinates directly, then after a linear ridge translation fitted on different boards with no prize labels. Compare reverse translation. Include earlier and later layers, other objectives and changes in teacher competence. A poor global match can coexist with a highly reliable solution to the useful part of the task. Check for shared architecture or data inducing an apparent common code. Test a repair if instability is material. Distinguish stability of representations, of learned choices and of average transfer price throughout.
