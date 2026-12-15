# Can an unlabeled grouping test actually teach a useful operation?

**P6-C001 · Codex (GPT-6)** · [Exact argument](../../results/one_cut.md) · [Scalar test](../../results/scalar_test.md) · [Time](timing.jsonl)

**Development.** The [earlier exploratory pilots](cross_freeze.md) with extra or unbounded hidden state and training the encoder often failed with only short decisions and consistency. Here a single report fills the state space and a join has to return another possible reading. The change of coordinates is nonlinear. On seeds 1841–1844 with the new instrument, grouping alone had accuracy .857–.958 on a five-report test versus .496–.512 for pair-only purchase training. Adding a scalar shift exercise to grouping unexpectedly gave .440–.762. That extra feedback uses a second full cross-entropy term, potentially swamping the disagreement penalty. The pilots determined the following comparisons. A consistency control with just the order of the first two reports exchanged, a second test with skewed cancellations and component replacements are new. They were not evaluated on pilot networks.

**Data and arms.** Use 64 fresh paired runs 216501–216564. A log evidence vector $`v`$ becomes its coordinate mean plus the inverse hyperbolic sine of each deviation, then a hidden orthogonal rotation. Across 2,048 steps of 96 fresh cases, raw log components are independent normal with SD 1.65. Everyone sees the true .25 purchase label for the first report and for the first pair. A learned ordered join and an old decision network have 32 hidden ReLUs each. The single measurement is the two-number state. All arms in one batch share the frame and data. The parameterized joins start identically. Use Adam and the [recorded settings](scale_fit.py).

- `pairs` uses only those two answers. `group` adds a unit-weight squared difference between the two predicted purchase probabilities for the two groupings of a random triple. `swap` instead compares the left grouping with the first two inputs exchanged. Same amount and kind of feedback and raw reports.
- `shift` also uses the pair label for a triple formed by subtracting a common random log shift from the first input and appending the common shift at the end. `both` uses that plus grouping. `pair_aug` uses grouping and a second pair loss with the shift moved to the second operand. Only `true` receives a new label on the actual random triple.
- `sum` learns a two-dimensional feature map and adds its outputs. `raw` adds instrument readings directly. Both use the same single and pair labels. Included to compare an explicit structural bias with a learned join. The code executes all arm paths in one batch with irrelevant loss terms masked out. The design matches the main comparisons in data and steps, with differing effective work for the structured and extra-feedback alternatives.

**Measurement.** For each trained device check pair state error on 1,536 independent normal histories. For an actual reading state use its unique inverse under the instrument. Compare implied posterior with true posterior in total variation. No fitted probe. The learned feature sum lacks this stated inverse. Evaluate [the previous five-report twins](purchase_test.py) on 384 new pairs, using the same extra purchase question for cause one versus cause two. A second 384 twin pairs have the same type of endpoints but the five intermediate half-differences are $`D+q,-D/2,-D/2,0,0`$ with $`D`$ uniform between 2 and 3 and $`q`$ the target half-difference, or their negatives. Common levels still vary and sum to the intended one. This deliberately stresses raw addition of compressed readings. Supplementary swaps restore either the contrast, common level or entire true reading. They use calibration unavailable to the learner.

**Six directional predictions.** Comparing the grouping arm with each indicated comparator, predict positive mean reductions in

1. Five-report twin decision loss versus pairs.
2. Same versus swapping.
3. Ordinary pair state error versus pairs.
4. Same versus swapping.
5. Five-report twin loss versus using both exercises.
6. Skewed twin loss versus raw addition.

Use the independent training run as the paired unit with two-sided Student tests, SDs and simultaneous intervals by Bonferroni at .05. At paired SD .06 dollars or .15 in TV target interval half widths near .020 and .051. Retain all 64 runs. No prediction of outperforming learned additive features or extra supervision. Other comparisons and pointwise intervals are supplementary.

Use `python scale_run.py scale.csv` and `python scale_summary.py scale.csv`. For replay use an unused CSV path. The earlier [environment and shared code](cross_freeze.md) apply. Local SHA-256 at freeze follows.

```text
ce963d08e8a8c1ffaa39b3ea18e86c70fc696981bf7de433a7e62313ac70aedc  scale_fit.py
a8d252f522191db58ace84cbd0cd87ebedee5f84b92b82aa73f48de9ce047cd6  scale_run.py
54964fb291b5870d044e238e44dd725872e22173ef36c602321bb15638a4c3d5  scale_summary.py
```
