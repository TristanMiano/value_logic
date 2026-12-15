# Carry an earlier price into a later use · Before testing

**P6-C001 · Codex (GPT-6)** · [Earliest experiment](erasures_freeze.md) · [Clock](timing.jsonl)

The first study gave unusually good supervised draw choices from 64 earlier activities, before reduction to eight near the output. Can we get some of the benefit **without draw training**? At two empty cells the old signed price tracks the count of immediate winning moves. With one empty cell the very same quantity is worth nothing to the old objective. Fit a linear reading of the learner's own old price using **only** continuing training boards with two empty cells. Carry that direction unchanged to decisions with one cell left after a move.

Development on seeds in the 170s and 180s suggested that an earlier direction can work, while the last layer largely returns the original score. A simple linear displacement could make estimated ReLU activities negative (see `carry.py`). Exchanging supported coordinate values avoids negative activations, but can still make the reported price implausibly extreme. So interpolate within that box to the actual size and sign of the old price contrast. This remains an intervention, not necessarily a state elicited by any one board. Check it against a separate attribution using only natural endpoints.

Use **80 new independent randomized partitions and initializations**, seeds 82101–82180, with the same holdout procedure, decisive-board population, continuation, architecture, batches, learning rule and interpretation of timing as the [first study](erasures_freeze.md). One initialization each. Development SD of differences in draw choices was on the scale of .10–.20. With 80 paired repeats the intended simultaneous half-width at those scales is about .03–.06. Train a wholly scalar-only price network on cells and seat. Earlier state has 64 units, final state 8 or 64. Also fit the eight-unit version with the original additional engineered line information. All true outcomes used in fitting the neural nets concern the original price.

- Fit the earlier scalar by ridge on centered activations, penalty .01 times average diagonal of the training Gram matrix. The choice on later boards maximizes this estimated earlier price. Compare the same reader of the initial random activities. Additional controls use an equal number of older cases with at least three empty cells, the final layer, ordinary unregularized regression, eight principal components, rotation averaging, and the inputs.
- For a natural losing and drawing choice let $`a,b`$ be the 64 first-layer activations and $`\beta`$ the old price direction above. Form complementary interventions around their midpoint with difference vector $`|\Delta|\odot\mathrm{sign}(\beta)`$ where $`\Delta=b-a`$, scaled by $`\beta^\top\Delta / \sum_i |\beta_i\Delta_i|`$ to realize exactly the originally inferred price difference. Compare the signed effect on the actual old score to the mean absolute effects of 18 equal-amplitude random coordinate sign choices. Each control moves the same distance per unit except for any zero coefficients. Also inspect the larger unscaled swaps, the other-case direction and equivalent old-work substitutions.
- Decompose the natural old-score difference additively using the secant of each ReLU in the last layer. Measure the contribution along the Euclidean projection onto the earlier price direction and its orthogonal remainder. This attribution is sensitive to coordinates and does not identify a unique causal allocation.

**Four primary directional predictions** on the cell-and-seat model with eight final units. The first-layer reading improves draw fraction over the native choice and over fixed initial features. Its later interpolated effect exceeds the matched mean absolute control. Its later projected contribution exceeds the actual gap between natural endpoints, predicting cancellation by other directions. Report paired means and SDs, two-sided Student intervals and tests of zero Bonferroni-adjusted across the four, family level .05. Other effects are descriptive and supplementary intervals pointwise.

Use `python carry_run.py carry.csv --workers 4` and `python carry_summary.py carry.csv`. No new outcome labels for any transferred reader. The price regressions marked `teacher` use the exact old label for comparison. The first study's input files are unchanged. Additional source hashes at this local freeze follow.

```text
be44cf6ca098924ff02fb732db64d2e98337d54bbac9480c6010e12d7d28521b  horizon.py
c862a0fc5d91cf4ced59ad1ccb2de4c650d6d19556e956b91f68069cc30de806  legal.py
99ce29ab519a4606bb683194d17530fae6a75a6401034b3e4dbf18f2a1dae55b  carry_run.py
93a1c6d1d86c2f50dd53d5554d14a7ec6435b75f2bb08385fd263663441a2795  carry_summary.py
```
