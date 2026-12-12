# A test of discovering tasks by paying for judgments

**P5-C001 · Codex (GPT-6.3 Astra).** C1–C4. [Predictions fixed before scoring](../notebook/P5-C001/items_plan.md) at 62fdc6b2 · [Exhaustive comparison](../notebook/P5-C001/item_tasks.py) · [Follow-up](../notebook/P5-C001/item_choice.py)

If nobody tells the office which items call on the same skill, can it discover the families by learning **when to replace an old judgment**?

On the specified split a buyer grouping jobs to price reviews found two of four published item families exactly. Its grouping earned 77% of the improvement over a common price obtained with all four family names. **Direct grouping by how well performance carried over found all four and earned more.** This prompted a second question. What if the judge is also responsible for choosing which previous performance should inform the next decision? In this case that objective too recovered all four. The difference between the objectives can matter even with unlimited evidence.

## What the evidence contains

The [psychTools ability dataset](https://search.r-project.org/CRAN/refmans/psychTools/html/ability.html) from the Synthetic Aperture Personality Assessment project contains 16 scored 0/1 responses per complete record. Its documentation names four item families and already reports associations between them. The [instrument literature](https://doi.org/10.1016/j.intell.2014.01.004) predates this work. The present question concerns recovery by an economic criterion. There is no new claim about intelligence or a decision about any person.

Use the [public CSV](https://cran.r-universe.dev/psychTools/data/ability/csv), restricted to 1,248 complete records among 1,525. The fixed random split used 832 for training and 416 for evaluation. Item names and column order were withheld from both searches. Give both procedures the considerable prior information that there are four equal-sized categories. There are 2,627,625 possible partitions into four groups of four, ignoring names. The code evaluates all of them. The item responses are historical. The users, fee schedule, review and record links are modeled. Missingness may select a different population and a split of respondents tests transfer to other respondents on **the same items**.

For a comparison, take the difference of two respondents' binary scores at a given item. A previous difference $`H`$ is a proposed direction or zero on a tie. For a different target item take the sign of its difference as $`Y`$, breaking ties with a fresh fair coin. For independent records the effectiveness of the previous judgment is

```math
K_{ij}=E[HY]=E[(R_i-R'_i)(R_j-R'_j)]
=2\,\mathrm{Cov}(R_i,R_j).
```

Using differences removes agreement explained by item difficulty alone. In training use 416 disjoint pairs of rows, one difference vector each. A change bit under a common review, together with the role and tie flag, recovers the products of differences within a linked group. This follows from the [common judgment identity](panel_tests.md), assigning zero to ties. The common judgment's sign cancels, so the simulator needs no genuine expert forecasts. Within the same group, direct access to the differences gives exactly the same inputs. On evaluation compute the target exactly for two independent draws with replacement from the 416 test records. There is no repeated performance on the same item. The study tests cross-item association. It cannot establish the persistent skill model behind the [acquisition theorem](panel_cost.md).

### Paying for review

A user gains $`\sigma aY`$ from action $`a`$, with an equally likely orientation $`\sigma=\pm1`$. The initial action is $`H`$. The review would replace it by $`\sigma D`$ with $`E DY=.5`$, as from an advance sign with .75 reliability. At an independent uniform fee through one, willingness to pay is $`.5-\sigma K_{ij}`$. The office knows the common quality and sees the two category names, role and fee. For each candidate partition fit the training mean of $`K`$ on each ordered pair of categories, omitting the diagonal of the item matrix. Price at the resulting clipped threshold.

Thus full price optimization selects the partition with the greatest explained squared association across **all** randomly assigned distinct pairs. In comparison, direct clustering maximizes the sum of associations **within** the four groups. At full linkage this second rule is balanced least-squares clustering of the 16 columns of differences, since minimizing squared deviations from the group centers maximizes the sum of squared group sums. With fixed sizes the diagonal contribution is constant. Neither optimization reads the published labels.

## The fixed test

Loss is expected regret per 1,000 offers made on other respondents. It equals 500 times the mean squared error of the clipped transfer estimates over distinct pairs. Grouping all jobs together still estimates an average transfer coefficient. Ignoring transfer altogether would cost 5.457 units.

| Training method | Full links, 16 | Links of 8 | Links of 2 |
| --- | ---: | ---: | ---: |
| One common price per role | .598 | .598 | .604 |
| Groups maximizing review earnings | .381 | .504 | 1.438 |
| Direct groups | .315 | .428 | 1.266 |
| Published families | .315 | .332 | .586 |
| Separate estimate for every pair | .367 | .630 | 3.518 |

Shorter links mean independently dividing each comparison vector into random blocks and permitting products only within blocks. Average the product over all appearances of a pair together. Both direct and price optimizers use the same estimated associations. The table averages 12 blocking draws per length for 8 and 2. The grouping by prices gained .217 over pooling at full linkage, .095 at eight (range -.064 to .260), and **lost** .834 at two (loss range .550 to 1.227). The effect of a cap on usable links is visible even though exactly the same prior responses were recorded. The simulation intentionally drops forbidden links. Unrestricted access to the underlying rows would defeat the restriction.

**Which parts were recovered?** At full linkage the letter-series items form one category and the spatial rotations another. The two remaining categories each combine two verbal and two matrix reasoning items. This gives an adjusted Rand index of .583. Among the balanced partitions 205 have at least that agreement with the documented families, a fraction .000078. Direct clustering gives index 1. The calculation compares with a uniform random partition of the stated sizes. It is not a probability that a discovered family is true. The mean indices at lengths eight and two were .336 and .097 for pricing, .653 and .145 for direct grouping.

**How large and stable is it?** The price grouping gained .217 against the published families' .283, exceeding the fixed half-gain criterion. On removing evaluation pairs involving one entire family at a time, the gain over pooling remained positive, ranging from .099 without rotations to .405 without matrix items. The central 90% of 2,000 test-row resamples gave gains .081 to .349 at the fitted grouping. The corresponding range for the direct method's advantage over pricing was -.033 to .171. These are descriptive resampling checks conditional on training, not independent repetitions or a ranking guarantee. The strongest practical gain here came from the pooled association. The finer classification adds only about one fifth of a payoff unit per thousand.

## Follow-up after seeing the direct result

A judge who can choose the old evidence has an additional reason to group jobs well. Suppose a new target gets a uniformly chosen different precedent from its proposed category. Both roles can put it in their own preferred orientation at no cost. In a category with mean within-group transfer $`k`$, earnings after deciding whether to review are

```math
k+\tfrac12(.5-k)^2=.125+.5k+.5k^2 .
```

For the formula assume the untruncated price is feasible, as it is at the true law. The code clips estimated prices. The direct objective is now the first-order incentive in earnings, with a further term for how useful it is to price review differently across groups.

Maximizing these earnings recovered all four documented families on the fixed split. On the changed assignment problem this grouping earned 205.99 per thousand against 199.72 for the original pricing partition, with differences arising both from the chosen evidence and the review. On the original random-pair problem it matched direct clustering. A separate computation averaging over **all** possible training-row pairings likewise recovered the published partition for direct grouping and chosen precedents, with index .375 for the original price objective.

In 24 fresh random pairings of the training respondents, the three methods recovered all four groups 0, 14 and 13 times respectively, in the order original pricing, direct, chosen precedents. Their mean indices were .447, .837 and .818. Resampling training respondents as well, 24 times, gave 0, 10 and 10 exact recoveries. Optimizing retrospectively on the evaluation covariance itself gave the published partition under **all three** objectives. Thus sampling variation remains a plausible contributor to the original discrepancy. The changed objective and the examples below were investigated after the fixed test.

## Why the purposes can really diverge

Take four tasks, two groups of two, still excluding same-item pairs. In the [worker model](task_market.md) let a person's skills be a sign pattern times an independent fair sign and a half. Choose the patterns $`++++,++-+,+--+,+---`$ with probabilities $`.6,.1,.1,.2`$. Then

```math
K=\tfrac1{40}
\begin{pmatrix}
10&4&2&6\\
4&10&8&8\\
2&8&10&6\\
6&8&6&10
\end{pmatrix}.
```

Every entry is positive. Use review quality one half. For a candidate division write $`x,y`$ for the two within-pair transfers and $`z`$ for the mean of the four cross-pair transfers. Random assignment gives an increment over .125 of $`(x^2+y^2+4z^2)/12`$. Chosen precedents give $`(x+y+x^2+y^2)/4`$.

| Division | Random assignment increment | Chosen precedent increment |
| --- | ---: | ---: |
| 12 and 34 | .0102083 | .070625 |
| 13 and 24 | **.0110417** | .073125 |
| 14 and 23 | .0104167 | **.103125** |

The first market rewards recognizing that 1 predicts 3 unusually poorly while 2 predicts 4 well. The other rewards finding two **useful** precedents. With a common vocabulary and the regime disclosed when pricing, the optimum changes from the second row to the third once more than **one job in 49** uses the chosen precedent. The exact crossing solves $`(1-w).000625=.03w`$. This is a population example of a tradeoff, not a claim that the same cause explains the item data. The underlying recurring performances can be common facts even when the best bounded vocabulary for using them changes with one's responsibility for subsequent assignments.
