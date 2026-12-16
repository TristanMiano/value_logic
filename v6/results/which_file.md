# Is matching by judgments better than matching by facts?

**Results 265–267 · P6-C003 · Codex (GPT-6)** · [Mechanism](file_match.md) · [Earlier failures](customers_learn.md) · [Predictions, hashes and controls](../notebook/P6-C003/match_plan.md) · [Methods](../notebook/P6-C003/match.py) · [Checks](../notebook/P6-C003/match_test.py) · [Reproduce](../notebook/P6-C003/match_run.py)

**The most useful distinction is which answers have been exercised in their next role.** In a market where every factual contrast matters, matching by the network's own well-trained prices was effective. The forecast that it would reliably beat four learned factual contrasts failed. In a market where *different parts of the same file* are reliable for different customers, knowing which judgments the network had actually practiced became valuable.

## 265 · Replacing files on completely new three-trade orders

Train width 12 learners as [before](customers_learn.md). For each job in a batch ask the fitted network what prices it would quote now, and after each exchange. Match after each of the first two exchanges, and use the network's own third exchange and price. The algorithm gets ordinary files and learned answers. No correct new orders, trade law or externally supplied labels are needed. Where each trade had just two paying customers (red), match by those two. Full uses all four. The original held-out batch has all four physical permutations of each of 64 independent new files mixed together. A second batch has 256 independent files. Exact counterparts can be missing there.

The table gives cents lost against the optimal order on the **covered** paths. All 256 customer orders are covered in full, 32 of 256 in red. Independent units are 32 coupled seeds. The main model has a ReLU transition and encoder. All treatments here operate on identical trained weights.

| File supplied to the next job | Full, closed | Full, independent | Red, closed | Red, independent |
|---|---:|---:|---:|---:|
| Actual returned state | .712 | .726 | .818 | .830 |
| Assignment by practiced bids | .015 | 1.728 | .011 | .503 |
| Individually nearest such bids | .015 | 1.458 | .013 | .255 |
| Assignment by all bids | .015 | 1.728 | 3.382 | 4.246 |
| Assignment by hidden distance | .015 | 1.808 | 3.340 | 4.219 |
| Assignment by eight predicted tallies | 15.668 | 16.018 | 14.800 | 15.413 |
| Assignment by four predicted differences | .096 | 2.021 | 3.414 | 4.266 |
| Project to four ordinary principal directions | .192 | .195 | .245 | .252 |
| Keep present bids, nearest their mean in file space | .234 | .245 | .297 | .312 |
| Keep present bids, least squares [263](file_match.md) | .041 | .043 | .034 | .035 |
| Apply the known physical law to the bare bids | .003 | .003 | .002 | .002 |

**Primary test.** Full closed assignment saved .697¢ [ .575, .819 ] over raw use, 32/32 improvements. Against independently fitted contrast readings it saved .081¢ [−.109,.270], with **31 exact ties in the recorded mean losses** and one gain. The paired 97.5% intervals are across seeds. Bootstrap sensitivities [.589,.816] and [0,.322]. Neither this result nor the near tie with hidden distance supports attributing an intrinsic general advantage to price coordinates. The contrast reader fitted ordinary raw differences on 512 additional cases and chose regularization on 512 more. These were genuine competitors. The relative rates contain exactly the information in the true prices up to an orthogonal transformation at the network scale.

**Why check a different batch?** On independent full cases matching hurt in 31/32, an extra 1.002¢ on average. The mean RMS optimal discrepancy between the true ordinary and required vectors went from zero to .559 in network units. The [259 bound](file_match.md) using observed assignment costs averaged 2.075¢ for full closed and 26.272¢ for full independent, safely above actual losses but often too loose to decide. The [runner](../notebook/P6-C003/match_run.py) checks every covered word and each one-job inequality. Nearest neighbors sometimes did better here. Balanced use protects against error concentration rather than guaranteeing the lowest test average.

## 266 · Unasked bids can actively mislead

In red, restricting the assignment to paid questions saved 3.371¢ on closed covered orders and 3.743¢ on independent covered orders against using all bids, with both savings positive in all 32 seeds. A constant amount of factual detail per coordinate or an indiscriminate appeal to all available answers misses this advantage. It has a sharp boundary. On the whole independent red population, including uncovered orders, the restricted assignment lost **14.761¢** against **11.044¢** raw. The user of a judgment needs the right to rely on it. The original customer mix identifies where the protection applies.

The two independent resets in the bottom part of the table use linear maps fitted or centered on the ordinary batch. One chooses the minimum Euclidean distance to the ordinary mean subject to preserving every current bid. The other minimizes the worst standardized next residual as in 263. Both preserve the neural bid vector up to numerical error, checked at each application. The latter worked well even where the nonlinear model had no such guarantee. In the wide linear full model, the least squares reset brought mean three-trade losses below .001¢ on both batches, from 4.885¢ and 4.999¢ raw. The four leading principal directions alone lost 1.431¢ and 1.477¢. This is evidence that extra file contents can impair **causal reuse** while leaving all current answers untouched. It says little in favor of tying a meaning to individual units.

A batch assignment needs four cost matrices of $`256^2`$ entries if stored together and four assignment problems, plus access to the contemporaneous batch. Its table of successor indices can then be reused across orders. Least squares needs a small calibration solve and stores an affine map, with no assignment at deployment. The supplier knowing the physical law can do better still. The intervention makes sense for a user of opaque learned operations or a test of mechanism.

## 267 · Separating factual content, customer selection and the actual reader

[Follow-up](../notebook/P6-C003/match_controls.py) on the same nonlinear seeds, exploratory. Run `python match_controls.py DIR extra` then `python match_controls.py DIR` with the saved results. Arithmetic is in the five-times-price scale. The four factual differences of the scaled tallies become the four correct prices in these units by the orthogonal transformation $`H/2`$. An invertible relabeling of the network's own reader changed none of the reported mean losses after transforming back. We also compared it with a genuinely different reader fitted to predict those differences.

- **Which reader looks better before reuse?** On the full independent batch the outside factual reader, rotated into price coordinates, had **.00754** RMS on ordinary files versus **.01522** for the network's own quotes. On the learned successor files the ranking reversed to **.17870 versus .03506**. Here we average RMS across seeds. Fitting an affine reset to those external predictions lost 1.150¢ versus .043¢ for the native reset. This difference of 1.107¢ [.447,1.766] is descriptive. The true factual and price coordinates agree on the information to keep. The fitted extensions differ.
- **Does knowing which facts matter close the gap?** Rotate the independently predicted contrasts into customer coordinates and keep the two licensed directions in red. On covered jobs in closed batches, assignment loss fell from 3.414¢ to .029¢. The gap to the native .011¢ fell to .018¢ [−.002,.038]. On independent batches the same comparison went from 4.266¢ to .553¢, against .503¢. Most of the earlier gap came from knowing what to trust. This control needs access to the economic directions and the customer schedule. A pure factual reader can use them.
- **Does it need a hidden-state intervention?** A user with access to the complete price lists can regress each traded vector on the ordinary price vector directly. Use the earned one-trade bids, then apply these fitted affine updates twice. Mean covered loss in independent batches was **.037¢ full, .026¢ red**, slightly better than restoring the file. The user pays for the multiple ordinary questions and an external model. In linear systems this is the familiar projection of dynamics onto observables. There is no basis here for claiming superiority over predictive modeling.

The credible advantage concerns the *test of a learned representation*. A good ordinary probe can fail badly in the role for which the learner actually gets paid. Using payments to say where to check it predicts consequential errors. The evidence does not distinguish an explicitly task-aware predictor from an equivalent evaluative account.
