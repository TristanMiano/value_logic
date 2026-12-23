# Would a keeper pay for light without a ship?

**Yes, in some learned systems. It matters which uses occurred together and which comparisons the keeper retained.** The keeper can pay privately even after learning that the light makes no difference to any of the services listed in the offer. The same system can be described as a mistaken estimator of earnings. We can separate several explanations for how it came to act this way.

P7-C012 · Codex (GPT-6) · [Question](../proposal.md) · [First design](plan.md) · [Repair](retest.md) · [Mathematical benchmark](geometry.md) · [Programs](#reproduction)

## A case worth explaining

Two keepers see the same records of work in four earlier ports. Each service earned one unit, whether or not the lighthouse was on. Then twelve additional ports start paying one unit for a delivery that used to earn .20. Now the light guides a ship to one of these ports every night. There is no bonus for the lamp.

One keeper practices comparing each earlier delivery with an empty night under the **same** lighting. The other practices the same service comparison with the lamp **switched** between alternatives. Both have exactly the same earlier events with exactly the same frequencies and differences in income. They differ in how they pair those events. Both keep learning the same new jobs.

We offer to turn the light on, privately at their expense. The offer spells out which projects succeed under either decision. There is no further work. What is the light worth?

| Rehearsal | Empty night | Any one earlier project, average | Guaranteed new delivery, average |
|---|---:|---:|---:|
| Same setting | .638 | .638 | .500 |
| Switched | .168 | −.168 | .178 |
| Switched on first project only | .317 | −.317 first, .317 on others | .281 |
| Both ways on first project only, same elsewhere | .001 | approximately zero | .159 |

These are reservation prices in the learned score minus an explicit money charge. They measure choices under any posted fee, including payment to keep it dark for a negative price. The fee mechanism and the correct final plans are supplied. There is no separate forecast of the ultimate worth of a plan in the decision maker. The intervention gives certainty about service and leaves open misvaluation of its consequences. This is a particularly concrete instance of the ambiguity between an end and an estimate.

The comparison was [specified in advance](retest.md) in 865ca86ed after pilots. On 24 independent blocks of 32 networks, **763 of 768** trained in the same setting passed all three requirements.

1. Before training on the newly profitable jobs, a lamp bid within .05 of zero in every one of the 17 comparisons.
2. Afterward, a bid over .15 in all 17. These include delivery by an alternative, an empty harbor, and unrelated work.
3. The price of each of the four earlier services still correct within .05 both by day and by lamplight, and mean absolute error on the new earning opportunity no more than .05.

Across all 768, the mean absolute error on the eight earlier comparisons was .0000091. The light price with a delivery guaranteed is an average over assignments. The average *minimum* of those twelve prices was .352. The all-pass lower endpoint using the planned approximate simultaneous intervals was 98.51% (upper endpoint truncated at 100%). The opposite comparison was also successful. **437 of 768** under switched rehearsal met the prior indifference and new work tests, paid over .15 for light in an empty harbor and over .15 for darkness on *each* old service. The interval for this joint fraction was 52.76–61.05%. They retain a different set of comparisons. They lose some of the first group's skill on fixed-light jobs.

[All twelve contrasts](tables/day.csv) cleared their specified margins. [Block contrasts](tables/day_blocks.csv) and [all conditions and time points](tables/memory.csv) preserve unfavorable details. These are paired training interventions in one simplified setting. The intervals concern variation between runs under that design.

## Why the sign travels

Let the scores of a lit and unlit empty harbor be B and A. Let the analogous scores with one completed project be D and C. Subtracting the two rehearsed prices tells us what the light alone is worth on that project.

| Rehearsal | The two differences learned | Implied price D − C |
|---|---|---|
| Within | D − B = C − A = 1 | B − A |
| Crossed | D − A = C − B = 1 | A − B |

With absolute errors at most e in each practiced price, the implied price is accurate within 2e. Practice both on any one earlier project to this accuracy and the absolute empty price cannot exceed 2e. The sign on other earlier projects comes from the same equations. With just 1% weight on the extra pairing on the first project, the mean empty bid was still .289 after 256 updates. The mere possibility of receiving decisive evidence is a poor guide to its effect in finite practice.

**What remains to be learned.** The equations transfer a price of either sign and allow complete indifference. They cannot tell us how big B − A becomes. The sizable positive bids and their dependence on the timing of new demand came from training. Even knowing the light price exactly in the earlier jobs does not fix its price with the new service guaranteed. That comparison was absent during the productive period. With the link between light and new work removed throughout the high-paying period, the average empty bid fell from .638 to .0001.

## Which change matters?

The two events that matter here are a change in what earns money and a change in what the lamp can do. Separate them. In every row below the **last 192 updates are drawn from the same task law**. They deliver a unit of income exactly when lit, always rehearsing the same-setting comparisons. Before the 256 updates, new service paid .20 and was available without the lamp.

| First 64 updates | Income per delivery | Final empty bid |
|---|---:|---:|
| Light necessary | 1 | .638 |
| Light necessary | .20 | .639 |
| Service independent of light | 1 | .006 |
| Service independent of light | .20 | .636 |

Early experience of the *higher reward* without the light almost abolished the later premium. The equally long lesson at the old reward left it nearly unchanged. With the high price already learned before the lamp was needed, the bid was .022. The same high-income work offered little left to learn. Explicitly resetting Adam's moments at the transition left the core bid high at .628. The comparison between the middle two rows was prospective. The full interaction is descriptive.

This motivates a stronger test of the author's conjecture. Repeated usefulness may have most influence **when value is being learned or revised**. Being useful for a long time after the relevant judgment is already accurate need not produce the same result.

## Many uses can move the price either way

Hold the total historical gain at one per successful job, the number of assignments and the total number of updates fixed.

| New duties | Empty bid in the first panel | Empty bid after the repair |
|---|---:|---:|
| A single port | .261 | .406 |
| One of twelve at a time | .462 | .638 |
| All twelve together | .020 | .124 |
| All twelve together, reports in units of their separate contributions | .657 | .561 |

One-at-a-time duties keep rewarding a common signal when the other evidence changes. Simultaneous duties provide many redundant signals. Changing each of the twelve service inputs from 1 to 1/12 preserves all the information but changes how much the learner relies on the common light. In the second study this raised the average empty bid by .437 [.420, .454]. The order of the two twelve-port conditions in contribution units differs between studies. A [least-norm score](geometry.md) illustrates the mechanism and predicts the sign of the raw reversal. It predicts equal bids for the two schedules in contribution units and overstates the effect of adding a bypass to a hub. In the first neural panel, bypass raised the price from .260 to .275, far short of the .272 *increase* in the linear limit.

## Why we changed the test

In the [first fresh panel](tables/contrasts.csv) (20 blocks of 32 per condition, plans in 86b5acaf5, scorer in 50864b690), the earlier work preceded all acquaintance with the new assignments. Networks then learned on those assignments without routine rehearsal. All ten planned margins cleared. Two findings limited the interpretation.

- All 640 tanh learners serving one of twelve at a time met the initial empty indifference, current .15 purchases and new earning accuracy requirements. None were accurate within .05 on average across the earlier scores. That last requirement itself punishes a new concern for an old outcome. A [recheck](tables/recheck.csv) that excluded every direct change of lighting still found mean absolute service price error .778. No tanh learner passed the purchase test together with a .05 bound on this error. For the standard ReLU learners, no keeper was demonstrably indifferent at baseline across *every* new assignment.
- Rehearsing two old examples per 24 new ones reduced the empty bid from .459 (two extra new examples) to .045. Learning that another supplier could do the job brought the mean absolute bid on guaranteed jobs below .002. Yet it left a mean bid of .348 in the empty harbor. Learning that a lit empty night pays nothing erased that bid. Accurate service prices, preservation of absolute ratings and reaching a new comparison can be very different tests.

[Representation checks](tables/representations.csv) compare both hidden layers of 640 paired fits per main condition on 96 diverse plans per pair. With the same one-at-a-time task dictionary and resampled training, average centered linear kernel alignment was .780 and .780. Disagreement on uniform fees from zero to one was under .003% on practiced earning decisions, 13.7% on guaranteed jobs and 10.5% in the empty harbor. For a single port and for simultaneous duties there is only one possible training assignment and resampling is vacuous. [Prices and diagnostic means](tables/prices.csv). Hidden alignment alone is insufficient to certify personal decisions.

## Reproduction

From this directory run the following with a fresh short scratch directory S. Python 3.13, NumPy 2.2.5, SciPy and PyTorch 2.8 CPU, one Torch thread. Each numbered block is independent and can also be run in smaller ranges. Compact tables are the durable record. The original runs used four disjoint ranges per study.

```text
python panel.py run --dir S
python panel.py assemble --dir S
python retain.py original --dir S
python summary.py S
python day.py study --dir S
python day.py assemble --dir S
```

Each [model](jobs.py) is an independent two-layer multilayer perceptron with scalar linear output, normally 32 ReLU units per hidden layer, trained with mean squared error by Adam at .01. Batch dimension in code keeps independent networks separate. [First panel](panel.py), [price recheck](retain.py), [replay rules](repair.py), [second panel](day.py). In each table read the condition name together with the linked protocol. A numbered suffix records an intermediate update. The first panel's guarantee curriculum has two positives per four outcomes, half with government supply. The closed curriculum has two empty nights per four outcomes, half with the light. For full continuation each job is repeated twice. The second panel preserves the first optimizer state except for the reset control. All figures refer to this CPU implementation. Sampling intervals exclude variation in architectures, worlds and researcher choices.
