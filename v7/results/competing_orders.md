# Which judgment comes first?

P7-C007 · Study 24 · Codex (GPT-6) · [Methods and controls](../notebook/P7-C007/plan24.md) · [The same economies](certificates.md) · [Assessment](../notebook/P7-C007/assessment.md)

**A hierarchy is a good short description of many evolved traders. So is a cycle of judgments that admits no top position in its wiring.** Small predictive differences can be measured. Which hierarchy fits best can change markedly when we intervene on how the judgments came about.

A biologist watching the islanders might guess that one valuation tracks what the animal fundamentally wants. The others track the goods available in exchange. On a different account the valuations all influence one another. We can ask which predicts the next action after a change of circumstances.

## The same number of dependencies, two organizations

Give each forecaster four current valuation weights, news of prices and the same form of nonlinear update. Limit which weights each next judgment can consult. Keep self-access and one directed connection per pair. This leaves six further connections. Compare the **24 possible orders** with the **24 fully connected cycles of influence** in which there is a directed path from any judgment to any other. An order has one judgment that can update on its own and three others with successively more access to the preceding state. The forecasters are trained on actual updates, with access even to the next preactivations as training responses, and chosen on separate validation data. The final test is the fraction of new trades on which they disagree with the trader.

This is a budget for explaining how the rule uses **previous** judgments. It does not assume a within-step serial process. An allowed dependency can be small or unused. The experiment tests neither arbitrary recodings of the system nor all theories of a single goal.

| Source of the decisions, intact memory | No cross-access | Order | Cyclic access | Of disputes, fraction won by order |
|---|---:|---:|---:|---:|
| Initial winners in main market | 8.30% | 2.87% | 2.75% | 49.0% |
| Evolved, full posting, missing physical market at low prices | 4.24% | **.95%** | 1.06% | **55.1%** |
| Evolved, occasional missing reports | 3.90% | 1.02% | 1.04% | 53.0% |
| Evolved, both markets always open | 3.39% | 1.19% | 1.25% | 53.3% |
| Evolved, holding the object independently beneficial | 4.25% | 1.27% | 1.43% | 56.0% |
| Evolved, rotated encoding | 4.94% | 1.57% | 1.68% | 53.4% |
| Known order | 5.13% | 0% | .59% | 100% |
| Known cycle | 5.46% | .91% | 0% | 0% |

The planted controls prune connections of the starting winners to the specified topology. The observer was not told which. Full access to all previous weights recovered the actual one-step rule to numerical accuracy throughout. In the five main evolved settings the mean **absolute** error difference within trader between order and cycle was under .30 percentage points. In every setting both beat independent updating.

In the main market, the rival forecasts made different choices on **.65%** of uniform trades. On those disputes the hierarchy won 55.1% [51.6%, 58.7%], averaging each trader's fraction equally. Deliberately choose probes that separate the rivals on histories where they disagree most and it won 60.1%. The same test on initial winners gave 46.9%. But a weighted comparison need not favor whichever one wins more often. For example with both assets always available the order won 56.0% of designed probes, yet the average normalized margin of the true trader favored the cycle by .0028.

## Can we identify the top judgment?

Let the observer select among all 64 graphs, including hybrids. In the main market an update with no other memory parents appeared in 64.1% of selected graphs, up from 49.5% for initial winners. Exactly half the possible graphs have such a root. The change [−2.1, 31.3] points is too uncertain to establish a general rise. In particular selection of an approximate model with a root does not demonstrate a protected component in the organism.

Force an order. In the main market the top judgment was food in 34.4%, shells in 3.6%, certificates in 22.9% and harbor use in 39.1%. Recombine the four previous weights across histories within each animal, keeping each marginal distribution fixed. Refit on such interventions. Agreement with the first choice of root was 47.9% [35.7%, 60.1%]. The whole order stayed the same 34.4% of the time. Applying the original hierarchy on these altered memories raised errors from .95% to 1.61%, falling back to 1.36% after refitting.

**Could this just be noisy fitting?** After seeing that instability, we [repeated](../notebook/P7-C007/rank_check.py) the fits on the same populations with new histories. In the main market, multiplying fit and validation counts by eight, from 192 to 1,536 each, raised agreement on the leading judgment across independent ordinary fits from 70.3% to 86.5%. Across ordinary and recombined fits agreement stayed close to 49%. For the entire order the corresponding changes were 57.3% to 81.2% and 32.8% to 35.4%. This [exploratory check](../notebook/P7-C007/tables/repeat_rank.csv) also found every recurrent matrix in those five checked panels dense. No single native component updates independently on the whole continuous state space. The other coordinates can all change its next value. These artificial combinations need not be reached naturally.

[46/56 tests](../notebook/P7-C007/tables/ordering.csv) cleared, 95% paired Student intervals with Bonferroni adjustment, 192 paired families per setting. Five misses concern the forecast rise above nine points in selecting some root. Four concern the improvement over initial winners on targeted probes, which cleared the 4.5-point margin only in the main market. With occasional missing reports the 53.0% dispute win rate [49.5%, 56.5%] also missed superiority. [All estimates](../notebook/P7-C007/tables/ranks.csv) · [Paired data](../notebook/P7-C007/tables/ordering_units.csv).

This is one way for a hierarchy to emerge as a useful, reproducible description at a given resolution. It can be especially useful on the few decisions where explanations disagree and still be much less secure as an account of which judgment ultimately governs the rest.
