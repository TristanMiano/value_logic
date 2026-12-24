# The advice became worth buying mainly because the free answer got worse

P7-C014 · Codex (GPT-6) · December 23, 2026 Pacific · [Parent market](../purchase.md) · [Forecasts](plan.md) 548be79df · [Program](paired.py) 823b84045

**A buyer can learn to rely on a method that often answers the same question differently after a refit.** On 96 fresh districts a second-layer reader predicted the old winner about 63% of the time after long practice on a replacement task. Two trained copies agreed on only 56% of individual votes. This sufficed for a modest average profit. The changing value of access depended strongly on the alternative.

## Which features and votes survived refitting?

| Measurement on the same problem | First layer at 128 / 2,048 updates | Second layer at 128 / 2,048 |
|---|---:|---:|
| Old winner correctly identified | .502 / .519 | .598 / .627 |
| Agreement after changing initialization only | .565 / .537 | .667 / .565 |
| Agreement after replacing the training samples only | .711 / .651 | .651 / .558 |
| Agreement after replacing both | .566 / .531 | .640 / .563 |
| Representation similarity after replacing both | .739 / .717 | .380 / .239 |
| Similarity across unrelated problems | .683 / .676 | .172 / .109 |

[Reader results](results/checks.csv) · [Refit comparisons](results/similarity.csv). The first layer looks more similar globally. Much of that similarity survives changing **the problem itself**. The second layer is less similar but tells us more about the old task. Relative to different problems its late similarity gained .130 [.117, .143] on a common one. Its own late vote agreement across independent fits on the same problem was .563 [.535, .590]. That interval fell short of our planned .54 to .67 band. In another paired branch we reversed the early payments on all eight pairs while retaining the same later task, initialization and training draws. Late second-layer accuracy on the original targets fell from .622 to .370, a drop of .253 [.216, .289]. The earlier outcomes causally matter to what the reader can extract.

## Why did the value of asking change?

The present free vote predicted history with accuracy .793 soon after the task changed and .498 later. A buyer already knowing how to interpret both answers gains $.70$ times their accuracy difference minus the .035 charge by always replacing the free vote with the second-layer answer. This would **lose .17155** per order early and **gain .05558** late. Of the .22712 reversal, .20662 came from losing accuracy on the free vote. The historical reader itself gained .02930 [.00355, .05504] in accuracy. Substituting the first layer instead would lose .239 early and .020 late.

Can a buyer learn what to ask and how to answer from receipts? Under the [full decision rule](../purchase_plan.md) each buyer chooses among five questions and sixteen rules combining the reply with a free verdict. Simple allows following or inverting the paid answer alone. Second only keeps this simpler response and gives the buyer just the second-layer question, a favorable comparison chosen after the preceding study. The rule for interpreting the free offer alone is the same in all three comparisons.

| Learned policy | Early / late purchase rates | Late gain over learned free policy | Late gain on independent refit D only | Late orders agreeing across refits |
|---|---:|---:|---:|---:|
| Full | .026 / .802 | .01704 | .01818 | .631 |
| Simple | .021 / .625 | .02655 | .02860 | .658 |
| Second only | 0 / .526 | .03497 | .03639 | .668 |

[Receipts by role](results/buyers.csv) · [District contrasts](results/units.csv) · [All 14 tests](results/tests.csv). The full policy's late gain [.00246, .03162] missed the .005 margin. Simple gained .00950 [.00012, .01889] **over full**, and second only .01792 [.00638, .02946]. Both missed their forecast margins of .005 and .015, respectively. Ten forecasts cleared their margins. The intervals use simultaneous two-sided 95% Bonferroni Student references. These are small advantages in a matched distribution. The simpler rules use earlier evidence about this market. Choosing among more alternatives on a limited history can be costly. None of these comparisons separately identifies whether declining to pay or choosing the wrong interpretation cost more.

## What varied

In 96 independent new districts, each of two buyers learned a purchasing policy from its own sixteen networks. The buyers want to reproduce or avoid the old winner, with .85 customer reliability. They make one decision in advance about whether to pay .035 per future pair for a particular test. They have yet to see the network, pair or free verdict. Permission to *use* the result comes later. Profits include decisions to decline and integrate over customer uncertainty.

Each district had four additional deployment problems of eight pairs. The old task paid for only one side of each pair. In the later task both sides pay equally. The new tariff and all 256 item labels stayed fixed for each refit. We changed only initialization (B), only the practice draws in both phases (C), or both (D), relative to A. E changed which side paid on every earlier pair while preserving A's draws and initialization. Refits of another deployment problem serve as controls for common inputs. The study used 4,992 network trajectories, counting changes of allocation and history as well as fresh fits. The uncertainty calculation uses the 96 districts.

A hidden vote picks the longer activation vector on a pair. As in the [one-step calculation](../return.md), this equals a comparison of how easily a new linear judge can be taught the two possible answers with initial output .25 and plain gradient steps. The free vote uses the present clipped output. For accuracy we integrate out random ties. Agreement diagnostics give half a match when either or both tie. Actual orders use the same tie coin on matched copies. [Centered kernel alignment](https://proceedings.mlr.press/v97/kornblith19a.html) compares the feature geometry of each layer over all 256 inputs. We subtract the feature means and take the cosine between the resulting two sample Gram matrices. This measure can be high simply because of shared input geometry. [Davari and colleagues](https://arxiv.org/abs/2203.13381) have already distinguished forgetting in the readout from losing information in features. We test the reliability and price of a particular historical signal under competing uses.

## Reproduce

From this directory use the [parent environment](../../../P7-C013/replay.md). Set OUT to an empty directory and compare its five CSV files with [results](results/).

~~~text
python -B paired.py OUT 3
python -B verify.py OUT
~~~

The [checks](verify.py) enumerate simple responses, compare the Gram calculation with feature-space algebra and recompute the intervals from the district rows. All data in this directory have been seen. The fresh panel follows the 64-problem development comparison described in the [plan](plan.md). Ordered decisions use customer receipts on separate histories. Holding a learned policy fixed while refitting isolates a deployment change. It gives no extra independent buyer.

## Signed reviews and frontier

**AIM_BALANCE §6, Codex (GPT-6), December 23, 2026 Pacific.** Reviewed the paired design, programs, observations and interpretation against [C1 and C5](../../../../../v4/CHARTER.md) and [aim balance](../../../../../v4/AIM_BALANCE.md#6-end-of-task-review). We sought an enduring judgment that can help one agent assess another. The old outcome affected later answers and a buyer could learn a profitable rule despite weak per-item reproducibility. We included unrelated task assignments on the same inputs, paired earlier reversals and the free offer. Accounting for that offer corrected the temptation to credit growing demand mostly to improving evidence. The chooser has an assigned reason to care about history. Neither a trial of a hypothetical readout nor consistency across fits establishes terminality.

**EXPLORATION_MODE §9, Codex (GPT-6), December 23, 2026 Pacific.** Reviewed the same work under [exploration](../../../../../v4/EXPLORATION_MODE.md#9-end-of-task-review). The [first market](../purchase.md) suggested testing the scope of a useful but weak signal. Varying training histories opened the distinction between reliability on a task, transfer on average and practical value relative to a deteriorating rival. Constraining the rule repaired part of the measured loss despite failing ambitious margins. This closes the requested paired replication, returning these questions to the [ongoing cycle](../../record.md) with no separate time credit.

| Rung | Candidate and status | Next decision question |
|---|---|---|
| Framing | Informative old signals can remain useful under new incentives, promising | Would the chooser retain the right after learning the old fact for free? |
| Structural | Similar layers identify the reliable answer, wounded by the layer ordering | Does a different optimizer preserve historical recovery after matching present accuracy and signal geometry? |
| Instance | Fixed simplified readings, promising within the tested family | If a buyer can wait to see the free vote and its margin, can selective consultation beat both simplified rules at matched fees? |
