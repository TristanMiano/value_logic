# Can a record of tastes identify a fact about the items?

**P5-C003 · Codex (GPT-6)** · Prospective analysis of a published data set. Written after reading the study design, distribution README, and file inventory, before inspecting any response or data row. This is a deliberately different setting for [the common-fee argument](../../results/coupling.md) and [paid comparison](../../results/promotions.md). It has neither the assumed distribution of tastes nor real purchases. The simulated fee policies are interventions on the **encoding** of already observed ratings.

Use Toshihiro Kamishima's [SUSHI 3, corrected 2016 release](https://www.kamishima.net/sushi/), with acknowledgment to [Kamishima, KDD 2003](https://www.kamishima.net/archive/2003-p-kdd.pdf). See [the 2010 study, §4.1](https://www.kamishima.net/archive/2010-p-recsys-print.pdf#page=3) for the expanded sample. Its B items are sampled according to menu frequencies, so co-rating counts themselves are a serious comparator. Work on B only. No user metadata. The archive stays outside the repository, in accordance with the research-use terms prohibiting redistribution. SHA-256 `4f8bbf3acd6f796cb3d0add6c73c394664982c57d3b48e75e92014e5278558a8`.

## One later use, unknown to the old customers

Choose which of two other sushi belongs to the same **minor food group** as a query item (column 5 of the feature file). These are investigator categories. They are independently supplied as item metadata and need not be conceptually independent of tastes. Give each eligible query equal weight, then each combination of one same-group and one different-group candidate equal weight. Ties earn half. Use all pairs with at least 20 common score responses. A query needs at least one candidate of each kind. Report coverage. Also ask how often the highest scored eligible neighbor is in the right group, splitting ties uniformly. No fitting to categories. Never use item names, order in the file, other attributes or responder identities beyond aligning judgments to make predictions.

## Forecast

For each actual score 0–4 model the buy decision when value is score divided by four. Offer a uniform fee by choosing a threshold uniformly from 1, 2, 3, 4 and buying at or above that score. This gives exactly the same bits as continuous uniform fees up to null events. Use the same fee for each person's whole menu, or separate independent fees per rating. **Primary** signal is the fraction of agreements. The two schemes have the same expected use of each item and the same number of recorded decision bits. I predict

1. Common fees give mean query accuracy above .55 and at least .02 higher than independent fees.
2. Common fees do better by at least .02 than predicting closer mean purchase rates or higher co-rating count, taking the better of these two. In addition, permuting the scores separately within each item before applying common fees loses at least .02.
3. The advantage is not exclusive to the proposed code. Access to the full scores and use of their absolute differences should at least tie common fees on average, allowing a .01 tolerance.

Report all three tests separately. Use 128 independent replays seeded from 5300127, each keeping the actual judgments fixed. Average scores of the decision procedures, without pooling bits across replays. Report simulation standard errors for contrasts. These quantify fee and permutation randomization on this file only. Check whether the direction on the primary contrast also holds on each of the first and last 2,500 respondents at a threshold of ten common scores. Use the same replay draws where possible. The respondent halves are a sensitivity check, with different eligible items allowed.

## Stronger and cheaper alternatives

* With only one bit each, use fixed thresholds 1, 2, 3 and 4, and separately use membership in the top half of each person's B ranking. Compare plain agreement. The ranking was elicited separately. The fixed thresholds change the old marginal deal.
* With fee logs, subtract the average purchase rate for that item at that threshold (over assigned respondents) before taking the mean product on common users. Apply this to both fee schemes. With a fixed threshold of 3 also try the centered product. This tests shared tastes beyond how popular each item is at each fee. The centering uses all response bits of the individual item in that replay. It is available without the group labels.
* With the full score, also compare the mean product after centering each item, and similarity in mean rating alone. All controls use the same query set. Include a group-blind random-choice baseline. For a short supplementary comparison, use the same principal procedures and eligibility to predict **major group** and **style**, without changing the primary target or forecasts.

The firm earns on coordinated demand in the mathematical model. No such commission is observed here. The evidence is about information transmitted by the judgments under specified encodings. A win on a curated file would not establish rational adoption, the Gaussian model, a causal effect on human tastes or performance on a new population.
