# Will a learner re-use the very same hidden appraisal?

**P6-C002 · Codex (GPT-6)** · [Price theory](../../results/return.md) · [One-offer test](../../results/fixed_offer.md) · [Network](memory.py) · [Full test](memory_test.py) · [Run](memory_run.py) · [Comparison](memory_summary.py)

**Prediction.** A contract that pays solely on the first job should leave the first judgment alone. Teaching that identity in memory, even with no named prices in training, can make a price learner combine its hidden appraisals in the right order on wholly new tasks. Teaching the opposite convention should leave the short prices intact while reversing decisions. It should cause a specific new failure when one branch of a decision takes more steps than the other. An economically redundant step should repair it. Independently, cash-equivalent states may improve transfer even when the available memory is wider than necessary.

### Development

Development seeds 8301 and 8310–8312 showed large differences among encoders and training rules. Pure price supervision gave low error on many standalone tasks and bad composition. Enforcing exact projection in the operation with an affine source helped in one narrow-memory run and failed badly at depth in others. Soft projection looked more reliable. A consistency exercise on flat cash prices appeared to help wide and narrow models. Exploratory checks 9300–9301 suggested the predicted odd/even reversal and repair. A 110-step test 9391 exercised the ten final arms. All are excluded. This design is informed by those pilots. Use fresh training runs for the following comparisons. Failures by whole fits are plausible and should remain visible in summary means.

### Common tasks and differences between learners

For each of **48 seeds 420610–420657**, train all ten arms for 5,200 AdamW steps on identical fresh examples with batches of 160. Use two normalized old judgments per event as in [Result 149](../../results/office.md). Two replies are equally likely. Event probabilities given a reply are independent Beta(.55,.55) draws, with 18% chance of replacing each event's two rates with their thresholded bits. Pair the two events using tables drawn as in [the office experiment](office_freeze.md). Exclude tables within .225 in maximum norm of every Boolean table from this main loss. All events being combined are conditionally independent given the reply. No assumption of independence before hearing it.

Each model shares a primitive encoder $`h`$, a two-input SiLU multilayer network $`T`$ producing the next state and a common learned head quoting the value of inspection at 17 safe offers $`j/18`$ for $`j=1,\dots,17`$. This time **every offer is the same for both replies**. Fit the inspection prices times eight for the first event alone and the pair. Jointly swapping the two report names for both events leaves every one of those targets unchanged. No event or reply classifier, probability or value for a particular report is in this price loss. A vector of price questions gives a much richer training signal than one random price. No training at depth greater than one.

All arms use the same 64-wide two-hidden-layer head and combination networks except for the dimensions of their inputs or outputs. The primitive encoder is a trainable linear map of the centered old prices with orthogonal initialization unless indicated. Width below is the stored dimension.

| Arm | Width | Additional structure or loss |
|---|---:|---|
| keep | 2 | Penalize the squared distance between the returned state on left projection and the original first state. |
| swap | 2 | Same penalty, but target the first state under reversed report names. Exactly the same *correct prices* on the extra exercise. |
| plain | 2 | Only the price loss. |
| price | 2 | Match true price curve on that same left projection. |
| bend | 2 | Same as keep with a learned nonlinear encoder having 24 hidden units. |
| literal | 2 | Return first state plus the change in a learned network between left projection and the requested table. Exact pass-through. |
| cash | 2 | As literal with flat cash consistency. |
| wide | 12 | As literal. |
| reset | 12 | As wide with flat cash consistency. |
| teach | 2 | Match the primitive state of the true conditional expectation for **every** pair. Stronger supervision. |

The flat exercise pays the same $`r`$ on all four outcomes and compares the state to a primitive with both rates equal to $`r`$. This explicitly supplies a representation of an uninformative contract. Weights are .2 on squared state distance for keep, swap, bend and teach, .18 for flat consistency, .5 on mean squared rescaled projection prices for price. The unscaled left projection is a known operation supplied during construction or extra training in several arms. Its Boolean truth score is not a novel gate. Other Boolean gates never occur as training tables for the main learner.

### New decisions and interventions

1. Use 2,048 new jobs per seed. Conditional rates are Beta(.52,.52), gates uniform among AND, OR, XOR, NAND and material implication. The learner bids directly from the stored result. Integrate over uniform choice among the 17 offers and independent fee uniform on $`[0,.075]`$. Compare net gains with the best action absent a purchase using the exact prior. Book with the learner's bid. For a reply, **feed the raw stored result to the same operation** with that report's indicator as the other event. Read $`4P`$ from [Result 161](../../results/fixed_offer.md) and average it with $`1-4P'`$ for the complemented exercise. If no report is bought, average both answers. No outside regression, price formula or product used in choosing. All bids clipped to the known range.
2. Reverse both input report names by a real change of the primitive jobs. Use that resulting state for continuation only. Also undo the reversal in the continuation's replies. Keep the original booking plan. Compare changes in actual returns. Additional controls use the primitive with true combined rates, a single marker, a peak search and exact unnamed prices with fair orientations for separate decision regret.
3. Test all 256 deterministic outputs as in [the earlier test](office_freeze.md), ties wrong. Test raw hidden reuse with no external readout between internal steps on eight conditionally independent leaves, Beta(.61,.61) rates, random gates as in 1. At depths one through three estimate rates by the same terminal marker pair. Compare even and odd depths with reversed rates. Also record reissue through fresh numerical probes between operations.
4. Test unequal depths on AND of three independent bits with high probabilities on the same randomly chosen branch. The right input goes in directly or is first paired by AND with a sure event. Economically the two jobs are identical. Compare missed profit due to the bid alone, integrating fees uniform on $`[0,.10]`$ at the same 17 offers with optimal actions thereafter. A second padding control uses left projection.

### Prospective thresholds

Independent unit is the **seed** with all its training and tests, paired across methods. Count successful seeds. Use two-sided Clopper–Pearson intervals, Bonferroni for 12 comparisons, family level .05. Require the lower endpoint strictly above the specified fraction. Report all results, including misses, mean magnitudes, and variability between seeds. Tests in the same run need no independence from one another.

| Seed counts as successful when… | Required frequency |
|---|---:|
| keep gains more than .8 cents per job | .65 |
| keep classifies all 256 outputs correctly | .65 |
| keep mean third-level absolute error below .06 | .65 |
| keep gains over .8 cents more than plain | .55 |
| keep gains over .8 cents more than price | .55 |
| keep and swap mean absolute bid errors differ by less than .1 cent on fresh ordinary training-family pairs and .15 cent on new gates | .65 |
| keep gains over 3.5 cents more than swap | .65 |
| swap is closer to reversed answers at depths one and three by over .15 and .07, and to correct answers at depth two by over .10 | .60 |
| AND padding reduces lost return by over 1.5 cents on swap and changes it by under .4 cents on keep | .60 |
| the changed natural history costs keep over 3.5 cents and undoing the name change restores return within .3 cents | .60 |
| reset beats wide on third-level absolute error by over .025 | .50 |
| reset third-level absolute error below .06 | .60 |

### Reproduction

Use the same CPU environment as [before](office_freeze.md). Run `python memory_run.py RUN` with an external folder, optionally splitting on inclusive `--start` and exclusive `--end`. Resume per seed. Then `python memory_summary.py RUN` writes `memory.csv`. Preserve ten significant digits in each fit's summary. Frozen LF SHA-256

```text
676e36da1c125927b9a4fe678a41bca37265f56ee9fd8d05d5fae4039a653078  memory.py
8721266790637a382d80c5a589dffd058154f1443d99d80221d53bfa267f1144  memory_test.py
dfaf146008ac1b3877e6eaeeee83d6ce1947d35e533a37b413f7db1a050182d0  memory_run.py
fa3d12368279552b4a084c3aa7a13c79a479ba43518fc6f017826a40ea0e231b  memory_summary.py
1290e184ae7598bb4b3fa7bb53a2a89c47af2d075c508c0e10ffa37994fd1bf3  office.py
86c9b616a6b50d496dbca1d3db3bb988106e12e0b7173e7b595d263922698b87  office_run.py
5e764a09c15dd16fa8ee5703719d387b50183f9b5e951be6aa2aa7fb79b920df  office_summary.py
```
