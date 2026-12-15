# Lottery contracts · Fixed comparison before new fits

**P6-C001 · Codex (GPT-6)** · [Ordinary failure](../../results/quarters.md) · [Clock](timing.jsonl)

Exploratory seeds 612, 615 and 616 suggested that cross-type lotteries or a simple affine readout can repair the failure of ordinary training. A lottery at a single point was unreliable. The following are new predictions on independent runs. The mechanism uses [Manifold Mixup](https://proceedings.mlr.press/v97/verma19a.html) applied to a **particular choice** of which states to mix. Mixing is a design choice. Use the data generator of the ordinary comparison, with the count panel, 3,072 steps and the standard ReLU architecture. Change minibatch grouping so groups of four jobs (two primitive, two paired) use the same downstream requirement. No true labels for a larger project are provided. Each learner is paid for exactly one requirement per raw training item.

- Base prices the original work. Within and across add the price of a lottery between two earlier states, equally weighting the original and extra squared losses. Within combines two primitive or two paired states. Across combines a primitive and a paired state. Both interpolate **one** paid scalar label per endpoint, at a common random weight, presenting both orders. Inputs to the price head are the corresponding mixtures of states.
- Localself and self use within and across respectively, replacing the mixture of labels by the same mixture of **the learner's own current estimates**, with gradients stopped through those targets. Test this pressure at width 4 and 12. Point prices mixtures only along the path from the empty sensor input to the learned combination of two empty inputs. It is given their correct zero prices. Linear uses a simple affine final reader at width four without a lottery, a serious ordinary competitor.
- Units are 24 seeds 93101–93124. Average two paired worlds before inference. The [test](bridge_run.py) uses 2,048 fresh hidden-plane triples per world, stream 317. Charge lost margin divided by total absolute margin, splitting numerical ties within $`10^{-9}`$. All choices are made through the original learned operation without price-based return or other correction. Compare three differences in this loss at width four, Localself minus Self, Within minus Across, and Base minus Self. Predict all lower limits above .10 under paired Student two-sided 95% intervals with Bonferroni adjustment over three contrasts. Other effects are descriptive.
- Secondary joint success requires loss below .05, targeted full decision success at least .80 and downstream change error below .20 as in the [earlier study](gate_freeze.md), using 768 fresh cases per world with the same law. Expect the majority of Self seeds to pass. Report a two-sided exact 95% binomial interval.
- Can the network identify training failures **without outcomes on the new job**? Predict that Base world fits whose straight path between the two null states stays within .60 in reconstructed sensor norm pass the joint test more often. Use every breakpoint of the ReLU reader, fitting the inverse from 2,048 unlabeled primitive records and their own prices without clipping. Also check the norm of the null state difference relative to the RMS distance from the primitive null state with threshold .25, and report diagnostic counts. Both tests are conjectures, without an inferential or universal claim.

Run `python bridge_run.py bridge.csv --workers 4`, then `python bridge_summary.py bridge.csv` from this directory. Keep the first full run, disclosing technical retries. Local record before outcomes. SHA-256 for working files follows.

```text
ba34c73bb88f131f4191750d5e2b5cde0bd4922c76840fe145a92415736db4a8  bridge.py
a769017a163d56934710ff955e28b4497c5814f38f78ce4b2c0e64a9d13b4251  bridge_run.py
e1d50cf1e714dde42db15ea8675f8fdf3bcad4c624708317f585f1d52bb7734a  bridge_summary.py
e658f5a05923da5a3ab0ff042165db58e8eb01a46ef8b6c563b3a9aacce10536  gate.py
5b63f2345dd0574e0bf82fb2079c276d2ec9dd3ad82495523f51fce032bac77f  gate_pilot.py
3723825bae5915bfaf73ee3ffac9591e7dc4343303ba004c2583a9db4baf92d0  gate_cases.py
```
