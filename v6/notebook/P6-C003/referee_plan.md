# Can a judge learn whom to trust without an answer key?

Codex (GPT-6), P6-C003. Before fitting the following models or measuring any new evaluation results. [Source, credit and comparisons](reading.md). Phase 5 previously reported anonymous counts and decision costs in the same public population. The new contribution concerns appraisal of *individual* claims in disputed pairs and trios using their timing, selected answer and a limited history, including transferred uses never trained. Treat discovery in familiar data as distinct from independent replication.

## Inputs and conditions

Reuse the [pinned release and hashed order](../../../v5/notebook/P5-C005/votes_plan.md). Verified release hashes and official aggregate counts. Exclude attention checks and omit people with fewer than eight of ten attention checks correct throughout. Positions 0–999 calibrate per-person median positive response time and typical agreement with other people on those images (fraction matching among remaining opinions for each record, shrunk by five pseudo-observations with mean .9). Use these only as retrospective features. Positions 1,000–4,999 fit the models. Positions 5,000–7,499 are the first evaluation. Set aside 7,500–9,999 for follow-up or replication. The old work already analyzed aggregate disagreement on the full last half. No claim of independent acquisition.

The 4,000 fitting items have 391,152 disagreeing pairs on 2,249 items and 665,751 trios of different answers on 910 items. No images. One-hot chosen class, log time relative to 1.5 seconds, log median relative to 1.5 seconds, log time relative to this personal baseline, scaled trial index and scaled baseline agreement. Clip the five numeric features to ±3. Treat nonpositive times as unavailable, replacing with the personal median or 1.5 seconds where necessary. Two such records on fitting items. Never use identity, image number or reference as a feature. The same workers can occur on different items. This is offline use of a response record. It is not online prediction of the next human in time.

## Prices and tests

On each eligible image sample uniformly among pairs of reports with different labels. Train on uniformly sampled eligible images, with the order of the two records randomized. The target for `worth` is the difference between the chances that one more uniform recorded opinion, drawn without replacement from that image, agrees with the first and with the second. Use exact expected rewards over remaining votes. Fit a shared 24 by 24 SiLU network ending in a scalar. Apply squared error to the difference of two scores. A common offset is undetermined. Neither this scalar nor the decision between two candidates requires all ten class probabilities.

The independent runs share the data. Use 12 initializations 79030–79041, 1,200 AdamW steps of 128 comparisons each, frozen checkpoints 0, 100, 400 and 1,200. Report a typical single fit by **averaging scores of separate decisions** over seeds before comparing across eligible images. No selection by test performance. Keep the two evaluation sizes distinct. On each eligible image average uniformly over all distinct-answer pairs, separately over all distinct-answer trios. Pay one dollar if the chosen answer matches the reference label and zero otherwise. Also measure the average reward for matching a uniformly sampled remaining opinion and corresponding pair-gap squared error. These are hypothetical payoffs on actual recorded responses.

- `pair` replaces the scalar difference with an unrestricted antisymmetric comparison. `predict` predicts the full ten-way remaining opinion from both records by log loss, choosing by their probability difference. For trios add the two pairwise advantages for each candidate. For `worth` and other single scores this is equivalent to taking the largest.
- `bench` and `panel` teach the scalar and contextual comparison using the actual benchmark instead of the peer payoff. These arms need the reference for training. `one` samples one peer settlement per visit instead of taking its expectation. Revisits can use more than one distinct peer.
- `solo` predicts the full distribution of one more opinion after seeing one response on a uniformly sampled learning image. Multiply the corresponding probabilities as if independent conditional on the selected class, dividing by the overall peer frequency for each additional factor. Restrict to the offered labels. `credit` learns one response's peer match frequency alone, on the same single response sampling. Both see some undisputed items and fewer distinct records per update.
- `clock` uses only the three time features for the worth task and `blind` removes those three. Compare to selecting the fastest by raw time and relative to the personal median, highest baseline agreement, random choice and a vote-count oracle with access to remaining votes. Split decision ties uniformly.

**Primary forecasts.** For `worth`, mean final fit in the first evaluation, paired Student intervals across eligible items with .05/10 and percentile sensitivity. Treat as conditional on workers, these fits and this release. Images from the same source and repeated contributors can limit the sampling interpretation. Report actual effects and finite denominators.

1–6. On pairs and then trios, accuracy above random by more than .05, above raw fastest, and no more than .025 below `bench` or better.
7. On pairs `worth` beats the personal-time heuristic.
8. On pairs `worth` beats `predict` on reference accuracy. Test an actual advantage for a valuation over predicting the full peer label with the same information.
9. On pairs `worth` beats `blind` on reference accuracy.
10. On pairs `worth` gains reference accuracy between steps 100 and 1,200.

All other comparisons secondary. The critical new uses are a shift in what settles an order and a shift in how many proposals it competes with. A built-in scalar shows the adequacy and cost of such a representation under training. Use the contextual model to ask separately whether something like it emerges without the constraint.

## Implementation

`python panels.py SOURCE DIR`, with the two release files in SOURCE. Then `python dissent.py DIR`, `python referee.py DIR`, `python referee.py DIR i` for i from 0 to 4. DIR outside the checkout. One thread per process. Analysis code and hashes to follow before reading evaluation outcomes.

```text
cb48394b080e04579d77906b988a2be908508caeb95893ddfdcbc91fee1d98fb  panels.py
bdc704d749768504c4c1a991d980c756be93d6408aa0feae8253560eee366ce0  dissent.py
2f0c69224f5b2a40429efec1c6087b646227dc0d32db1aba6aa3468412a3e22c  referee.py
```

**Scoring implementation before opening evaluation.** Run `python verdict.py DIR` for input identities on fitting images, `python verdict.py DIR check i` for i 0–4 then `python verdict_report.py DIR check`. The order of the individual fits is fixed in `referee.py`. The reference ordinary category is used for scoring and the two reference-trained arms only. Attention screening is the public selection convention. `last` in place of `check` addresses the reserved images. Score of an initialization is based on its own decisions before averaging.

```text
59efb0b2dfae17fcc76a086a420fa71a51ececb61857d2042171c82a1b9e3d1f  verdict.py
8fb30ad235ac6165787ea34be038f3a566e617039acb84358c17ccf090a768e2  verdict_report.py
```
