# What wakes a relational judge?

Codex (GPT-6), P6-C003. After inspecting [the delayed learning of ticket comparisons](../../results/tickets.md). Before new fits. No new images. Sixteen new training seeds 81650–81665, same [peer data](referee_plan.md) with the reserved images now **known**, new pure cyclic assignment. One dollar for matching a fresh human. An additional .40 to A against B, B against C, C against A. Each ticket has zero extra *mean difference*. No permanent advantage from its name. Initial ticket columns of the contextual judge identical except as specified below. 2,400 updates.

Use blocks of six updates. Sample 120 human disputes per block from training. Pair them with all six assignments of unequal tickets. Every schedule has 720 examples **identical as a multiset** except for the temporary intervention. Every update has 120 examples with the same number of each assignment. In the complete schedule each step sees all assignments of 20 new disputes. In the serial schedule it sees one assignment of each of 120 disputes, changing assignments by a shuffled Latin rotation. The updates need not have equal gradient noise. This is the intervention. Training on complete batches with identical columns admits an exact equality symmetry.

- `ideal` uses the complete schedule and explicitly averages the analytically equal ticket column gradients before each update. This is a symmetry-preserving numerical reference, not a discovery of spontaneous collapse.
- `float` and `double` take the literal complete gradient in the stated precision. `distinct` starts normally with separate ticket columns. `speck` starts with the ordinary deviations from equal columns multiplied by .0001. Except for `double` use float32.
- `serial` uses the staggered schedule throughout. `early` uses it for only the first 120 updates. Both see exactly the same entire training set as `float`.
- `warm` uses complete batches. For the first 120 updates give the cyclic bonuses of the preceding experiment (.30, .30, .60), which retain the same mean cycle .40 but add a private value to each ticket. Then use only the pure cycle.

Measure progress on a fixed diagnostic sample of 256 fitting disputes every 60 steps and at 0, 1, 6, 12, 30. Use first of two consecutive observations with mean cycle component at least .30. Assign 2,400 to nonattainments, reporting them separately. Final held image summaries use 32 sampled pairs with replacement on every eligible image, all six ticket assignments, fixed across treatments. Count dollars lost to the actual better peer-backed option including premiums.

Eight paired forecasts across seeds, Student intervals .05/8 and percentile sensitivity. Focus on sizes and individual outcomes for censored or degenerate comparisons.

1–4. Final mean cycle on held images above .30 for serial, warm, distinct and early.
5–6. Serial and warm cross sooner on average than literal float.
7. Literal float crosses sooner than double.
8. Serial earns over two cents more per held case than the symmetry-preserving reference.

`python stall.py DIR`, `python stall.py DIR i` for i 0–3 then `python stall_report.py DIR`. Locked files

```text
911c9b89ebd26e8ad1add78381f94741ee155dd17a1900e9652111ab6fea5972  stall.py
f2b23a9c998a065d58cf390d214178e894fada9666397dec98984632c180a6fd  stall_report.py
```
