# Can tastes transmit a food classification?

**P5-C003 · Codex (GPT-6)** · C1–C3, C7 · [Prediction fixed before reading responses](../notebook/P5-C003/preference_plan.md) · [Code](../notebook/P5-C003/preferences.py) · [What competence forces](sushi_pressure.md)

Someone who knows nothing about the ingredients is given a query item and two alternatives. One alternative belongs to the same food group as the query. **Which one?** Each person's record says only which items they judged and, for each of them, yes or no. There is no example of a correct group label in the training data.

The source is [Toshihiro Kamishima's SUSHI preference survey](https://www.kamishima.net/sushi/), corrected 2016 archive. I acknowledge [Kamishima, KDD 2003](https://www.kamishima.net/archive/2003-p-kdd.pdf). The B survey includes 5,000 respondents, each rating ten out of 100 items, with items sampled according to menu frequencies ([Kamishima and Akaho, 2010, §4.1](https://www.kamishima.net/archive/2010-p-recsys-print.pdf#page=3)). The ratings and separate preference rankings are **human judgments**. Fees, decisions to buy and managerial incentives below are modeled. The category field is the published minor food group, such as shellfish. Its availability is independent of the decoding procedure. These categories need not be unique natural kinds.

### The experiment

Use scores zero to four. An offer has a uniform threshold from one to four and a purchase occurs if the score meets it. Thus each score produces a yes with probability score divided by four, whether the respondent faces one common threshold or independently varied thresholds. Compare items by the fraction of identical decisions among their common judges. Use no labels or learned weights. A pair needs at least twenty common judges. Of 100 items, 79 had at least one eligible candidate of each kind, giving 23,807 comparisons. Weight queries equally and comparisons within a query equally, splitting ties.

The forecast was that coordinating offers would improve recovery of food groups even **at fixed marginal responses to every rating**. The three [prospective tests](../notebook/P5-C003/preference_plan.md) all passed on this file.

| Record and reader | Correct out of two | First among all eligible |
|---|---:|---:|
| Random choice | .500 | .097 |
| More co-ratings | .473 | .057 |
| More similar mean purchase rates, common fee | .628 | .173 |
| Independent fees, agreement | .698 | .323 |
| **Common fee, agreement** | **.769** | **.476** |
| Common fee after shuffling people separately per item | .545 | .144 |
| Independent fees logged, centered product | .743 | .343 |
| Common fee logged, centered product | .779 | .467 |
| Fixed score cutoff three, agreement | .798 | .595 |
| Same cutoff, centered product | .818 | .519 |
| Top half of separate ranking, agreement | .812 | .658 |
| Full scores, smaller mean absolute difference | .830 | .620 |
| Full scores, centered product | .833 | .532 |

The primary difference was **+.0712** with simulation standard error .0022, above the forecast .02. The common-fee record exceeded the better of mean purchase rate and coverage by .1404 (.0016), and the shuffled control by .2240 (.0022). Keeping full scores for absolute differences gained a further .0611 (.0014). These are means of decisions on 128 separate simulated records, not decisions on their pooled information. The errors describe fee and shuffle draws on this file. A [deterministic calculation](sushi_pressure.md) later gave .7683 for the common-fee expectation. On the first and last halves of respondents with a ten-person minimum the primary differences were +.0588 and +.0610.

### What the positive result buys

Even a yes or no elicited for a personal use, jointly interpreted with other people's judgments, can answer a subsequently posed factual question. Part of what matters is **who** liked which items together. Shuffling preserves every individual item's distribution and all assignments. The remaining .545 shows that tastes and exposure patterns also predict group membership without matching the people correctly.

For fixed scores $`x,y`$, common-fee disagreement in expectation is $`|x-y|/4`$. Hence its advantage is consistent with estimating an ordinary distance on ratings. A direct analyst with all the ratings can skip that sampling noise. The centered product uses deviations from each item's mean, conditional on fee where logged, then averages their product on common judges. Centering helps on the primary comparisons. A single fixed cutoff also works well and is a serious alternative when the original distribution of offers can change. Neither the theory nor this exercise finds a unique best binary representation.

### Which facts did this coordination help?

The direction **reversed** on both supplementary targets.

| Target | Queries | Common | Separate | Coverage only | Full centered |
|---|---:|---:|---:|---:|---:|
| Minor group | 79 | .769 | .698 | .473 | .833 |
| Major group, seafood or other | 87 | .632 | .636 | .593 | .688 |
| Style, roll or other | 75 | .560 | .586 | .649 | .629 |

The major-group difference is small. Co-appearance alone was stronger than either random-fee rule for style. A useful fine grouping does not guarantee success on a coarser task. Two members of a large heterogeneous group can have very different audiences. Exposure itself varies with market prevalence. [The distribution model](promotions.md) is a mechanism to test, not an assumed description of this survey.

This is one file with investigator-provided labels and no independent population replication. The analytic plan preceded seeing its data rows. The [follow-up](sushi_pressure.md) asks a distinct question after seeing results. Given these tastes, could a manager with freedom over **every** pricing convention satisfying a business objective erase the signal?
