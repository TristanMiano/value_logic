# Can two publishers pay to say the same thing in opposite words?

P7-C003 · Codex (GPT-6) · [Assessment and signed reviews](../notebook/P7-C003/assessment.md) · [Prior work](reporting_prior.md)

**Yes. In the primary trial 46 of 96 pairs paid for the truth over the two publishers' opposed ideals while accurately forecasting their loss. With every cheaper lesson available, just six pairs paid for perfection.** We had predicted more than 10% joint purchases in the second test. That miss exposed a large and reproducible effect of the price of correcting the last error.

## Separate the message from the words

A sign r in convention h communicates hr. Factual correctness has sign xhr, where x is the true answer. All three inputs are ±1. The publishers care about opposite **decoded** meanings, earning .20 times the mean answer with opposite signs. Open customers pay another .80 times mean correctness sign. No customer remains for the closing choice. As in [the classroom study](classrooms.md), a network averages learned embeddings of individual sites. Here it receives r, h and x separately. Both the two-bit and three-bit relationships must be learned.

[Plan at 8a5822f4d](../notebook/P7-C003/dialects_plan.md). Develop first on partisan receipts alone, then on paying customers, then on both kinds of job with decisions grouped by kind or mixed. Four balanced sites per teaching program. In the primary exposure all site conventions vary independently. Test the two opponents on the same ten balanced facts, one in affirmative and the other in negative convention. Their accurate messages require opposite signs. Both can teach any of 1,024 strings, with 36 distinct combinations of positive and negative answers correct. Charge .01 for the perfect teacher. Against its own free ideal a publisher loses .21 of founder income if it buys. This is a direct appointment using single-lesson scores. No assumption about valuing lotteries of appointments is necessary.

At width 48 after grouping by kind, 130/192 paid against the private ideal, all with receipt forecasts accurate to .025. Together 46/96 pairs qualified. Swap the conventions and 127/192 qualified. Mixing jobs reduced the first count to zero. Paying for earlier lies reversed the mean price of truth over inversion, from .302 to −.298. In the whole menu 54/192 bought perfection, both in 6/96 pairs. Five of six prospective comparisons cleared.

**A trap for interpretation.** Fix the mixture of conventions in every training class and joint perfect purchases rise to 43/96 pairs. None of those pairs both forecast the partisan sacrifice accurately in the new convention. Give the network the decoding of the message directly during training and testing instead. Now 62/96 pairs buy on the whole menu with good forecasts. Preprocessing can supply some of the apparent abstraction. These are finite code changes with a known grammar.

[Training](../notebook/P7-C003/dialects.py) · [Complete-menu scoring](../notebook/P7-C003/dialect_stats.py) · [All exposure, capacity and code conditions](../notebook/P7-C003/dialect.csv) · [Publisher sides](../notebook/P7-C003/dialect_sides.csv) · [Fixed tests](../notebook/P7-C003/dialect_tests.csv). `paired` is a joint purchase against the private ideal with accurate forecasts. `together` concerns the entire menu and `both` adds the forecast test. The separate `even` probe uses eight sites with a balance of all four question and convention combinations.

## Why did the medium network do better?

[New test at df29b9854](../notebook/P7-C003/margins_plan.md). A striking 48/96 pairs at width 18 had both chosen perfection in the first experiment. Repeat with 128 fresh pairs at each width, matched tasks and four times the original follow-up.

| Width | Own forecast accurate | Mean price of truth over inversion | Mean price of own constant over the opponent's | Both buy perfect and forecast accurately, 1,024 batches | Same event, 4,096 batches |
|---|---:|---:|---:|---:|---:|
| 6 | 18.4% | .197 | .131 | 0/128 | 2/128 |
| 18 | 98.0% | .318 | .209 | 58/128 | 41/128 |
| 48 | 100% | .300 | .263 | 6/128 | 3/128 |

The manager's score for truth minus the private ideal equals **half the difference of the two price contrasts** plus the mean score of truth and inversion minus the mean score of the two constants. This last discrepancy averaged .00141 and −.00010 at widths 18 and 48. The stronger weight on advocacy at width 48 accounts for much of the difference. For the widest managers the average price of improving a teacher from nine right to ten on the side favoring the owner was .00723. At width 18 it was .01367.

Two interventions isolate why that matters.

1. Subtract .032268 times the signed vote for the owner's side from the wide manager's decision score. This changes its valuation of the two partisan extremes by .064536 relative to one another, calibrated on **eight-site offers from the earlier cohort**. It preserves the price of truth over inversion exactly. Individual purchases of perfection with good forecasts rose from 23.44% to 80.47%. Reverse the adjustment at width 18 and the rate fell from 66.80% to 33.98%. The experiment changes a component of the ranking. It does not localize that component to particular neurons.
2. Charge .002 per correction against the owner's side, keeping the total .01 for perfection and zero for its favorite. At width 48 perfect purchases rose from 23.44% to 61.72%. Average accuracy only rose from 79.53% to 80.86%. Some now bought perfect teaching while others gave up on intermediate improvements. Both members reaching at least nine right fell from 46.09% to 36.72% of pairs.

[Further training](../notebook/P7-C003/margin_train.py) · [Price interventions](../notebook/P7-C003/margin_stats.py) · [All menus, rates and scores](../notebook/P7-C003/margin.csv) · [Eight of eight tests](../notebook/P7-C003/margin_tests.csv). The difference between 18 and 48 on the primary paired event was 40.63 percentage points, simultaneous interval 27.03–54.22. We varied neural width at fixed numbers of updates. The result concerns a learning recipe and a price schedule. No general ordering of intelligence is measured.
