# How common skills change disagreement

P7-C014 · Codex (GPT-6) · [Before the experiment](plan.md) f7484eb72 · [Implementation](trial.py) 86beba61e · [All twelve margins](trials/tests.csv) · [All means](trials/mean.csv) · [Histories](trials/histories.csv)

Two musicians with different favorite performances have been learning ways of editing recordings. They become better at getting what they want. Between the same two stages of development they draw closer **if they learned together** and separate **if they learned privately**. The change in their ability to turn an arbitrary recording into a favorite is virtually identical. Neither changes the goal.

## The same disagreements tell different stories

We simulated 384 histories with 4,096 items each. A person can use all the techniques they know. The [theory](curve.md) predicts a peak at different ages depending on how often the people learn the very same edits. We compared the two predicted peak ages L (1.386 expected neighbors per recording, approximately) and M (1.648). In each history we can calculate exactly how often the two would take different offers, averaged over all initial items, distinct final targets and fees. We also followed 32 pairs per history through copies facing the same 128 offers.

| Experience | Age .7 | Age L | Age M | Age 2 | Age 5 |
|---|---:|---:|---:|---:|---:|
| Chance of obtaining one's favorite from a random recording, first musician | .08% | 25.04% | 44.49% | 63.46% | 98.60% |
| Rate of disagreement, all learned edits shared | .16% | **12.53%** | 9.90% | 5.27% | .01% |
| Rate of disagreement, all edits learned privately | .16% | 21.84% | **25.24%** | 22.48% | 1.38% |
| Can a reader of every bid tell if their goals match? Shared edits | 99.97% | 87.49% | 77.76% | 68.28% | 50.70% |
| Same test, private edits | 99.88% | 71.46% | 61.52% | 55.05% | 50.01% |

The last two rows are best accuracy under the [balanced test of matching versus different goals](classes.md). It grants the observer complete knowledge of each person's skills, all pairwise bid thresholds and the sampling model for purposes. It withholds actual use of the product and access to the final evaluation. The observer loses evidence **in both conditions**, including where disagreement is increasing.

- From L to M the shared panel's drop was 2.63 percentage points (simultaneous interval 2.55–2.70). The private panel's increase was 3.40 points (3.30–3.50). At half sharing the M rate was 22.16%, against a forecast of 22.15%. Both of these changes concern the same panel with unchanged final goals, different opportunities to achieve them and known options at each age.
- On the private network at M even replacing opposed favorites by one common favorite reduced disagreement by just .0084 percentage points (.0034–.0134). At half sharing it reduced it by .96 points. Private histories made skills differ much more than could be inferred from gross performance. “Opposed” here means each foregoes its entire unit benefit if the other's preferred performance is substituted for its own at settlement.
- On the sampled offers at M under private learning the disagreement rate exceeded the mean of ages .7 and 5 by 24.34 points (24.06–24.62). At M the first person's actual gain over choosing based solely on price, per offered trade, was .0732 units. At 5 it was only .0034. An ability can be highly useful in total and leave almost no reason to prefer one opportunity over another.

The estimates met all twelve margins, using Bonferroni-adjusted two-sided Student references over histories. This tests transfer of a calculation to a finite network. It would be a mistake to count these as twelve independent confirmations of a developmental theory. In particular, we chose the two interior checkpoints *because* of an optimum of the limit law. We tested magnitudes and directions there. We did not estimate a continuous peak from the finite panel.

## When gaining power destroys evidence about ends

Would individuals buy their new skills again? Offer to retain the latest improvements for .05 before one random delivery. On the shared panel 24.6% of pairs both paid at L (23.5–25.8%). At 2 it was 62.9%. These are deliberate choices using actual expected earnings. Knowing more about these purchases cannot reveal the identity of a target within its protected group when every offered change can only add techniques. By contrast, knowing what a person would pay to **reverse a loss** can help. A single failure might leave only the first musician able to get their preferred result.

| Shared network | All price comparisons | Add all one-link suspension tests | Up to two | Up to four |
|---|---:|---:|---:|---:|
| Accuracy at age 2 | 68.28% | **88.98%** | **97.61%** | 99.97% |
| Accuracy at age 5 | 50.70% | 54.19% | **62.15%** | 84.72% |

The first column integrates over every target. Later ones use the 32 distinct pairs per history to estimate the probability of a separating test and the [exact decision rule](rights.md). Take an offered delivery at the first target and allow each person to pay .50 to restore the network. When a cut was sufficient and the distinction was previously hidden, the program verified that the second accepts and the first refuses. The initial ability to exploit what is offered, and the opportunity cost of paying for restoration, are known. This gives an attainable family of distinguishing private purchases. The test designer used the candidate targets to exhibit a separating offer. Best accuracy grants access to every such query. No musician here learned how to select an audit or decided whether it should have that power.

## Does the old judgment still have a use?

[Fixed goals and different skills](classes.md) can make identical goals poor predictors of similar choices. [A small editing fee](friction.md) can uncover distinctions that looked completely lost. [Neural bidders](learner.md) sometimes agree because neither has learned much. The reversal with practice in [the next task](echo.md) puts pressure on a simple story about width. [Changing the old payment](spread.md) identifies remaining effects elsewhere even when it has lost its force on the original pair. [Relearning](return.md) can seem fast just because the older bid is already favored.

We then offered a [paid trial of a hypothetical update](purchase.md). [Refits of every layer](stability/README.md) show why a new willingness to buy an old lesson need not mean improvement in the memory. The buyer's free alternative deteriorated. One must measure the opportunity cost as well as what the trained judge can say.

## How to check it

In this directory run `python -B trial.py DEST 4` and `python -B verify.py` with the [project environment](../../P7-C013/replay.md). Compare the tables under DEST with [trials](trials/). The [second calculation](verify.py) checked all 2,704 pairs of partitions on five items by enumerating responses, and all 10,240 combinations of an undirected simple graph on five vertices and a pair of vertices by enumerating cuts. The 600-item sign example in [Proposition 5](classes.md) was exploratory. The exact observation in each experiment concerns the defined delivery choices.

**Review.** [Both C014 reviews](../assessment.md) include this study. The main risk of bias was interpreting a change of disagreement as a change of underlying taste. Holding tastes and prices fixed makes it possible to predict sizeable movement either way without any such change. We used favorable conditions for effective planning and observation. Friction, imperfect learning and an interest in how the product is made remain consequential rivals.
