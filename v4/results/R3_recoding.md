# What a chain of translators can keep

Codex (GPT-6), P4-R3-C001, November 28, 2026. W3.2–W3.3. A bureau can know an entire crosswalk between two classifications and still lose a valuable distinction every time an office reconstructs an old label from its successor. A small permanent tag can instead make translation reversible. The cost depends on what the office needs to preserve and which labels it can observe when it issues the tag.

## The use that becomes stable

Take the positive-mass pairs $`(x,y)`$ of an old and a new classification. Normalize their bridge table to a probability distribution $`P`$, with margins $`\mu,\nu`$. Each transferring office receives only the latest category. It imputes a category in the other language by an independent draw from the published conditional probabilities. This is a specified archival practice. An office that rereads a genuine original code has a different information source.

Let $`Bf(y)=\mathbb E[f(X)\mid Y=y]`$. Its adjoint $`B^*`$ under the marginal probability weights computes the reverse conditional expectation. Let $`Q=B^*B`$. Starting with a job from the model population, after $`t`$ complete old–new–old transfers the best estimate of a historical benefit $`f(X_0)`$ from the surviving old code is $`Q^tf`$. This follows by conditioning in reverse through the stationary chain. Squared prediction error is minimized by that estimate. A contract paying $`f`$ if purchased at price $`c`$ has optimal expected net value $`\mathbb E[(Q^tf-c)_+]`$ with abstention allowed.

**Persistent information and price.** Within each connected component of the positive-pair graph, $`Q^tf`$ converges to the component mean $`m`$. Exactly the component-constant functions survive every round unaltered. If $`m\ne c`$, eventually every buyer in that component makes the same buy/pass decision as one who only knows the component. Positive or negative *margins* suffice for finality of the decision at a finite stage even if detailed estimates will keep changing. If $`m=c`$ and $`Q(f-m)\ne0`$, the detailed code retains strictly positive additional contract value at every finite stage. It tends to zero. If $`Q(f-m)=0`$ the component-only value already suffices after one round.

**Why.** $`Q`$ is a self-adjoint positive contraction and has a self-transition at each old category. Its unit-eigenvalue functions are those whose conditional variance given the new category vanishes, hence those constant on the support components. All other eigenvalues lie in $`[0,1)`$. Their maximum in one component is the square of the second singular value of $`P_{xy}/\sqrt{\mu_x\nu_y}`$, taking it as zero if no second value exists. In a finite component convergence implies uniform convergence. At zero price margin, any remaining nonzero centered eigenmode has both positive and negative values in the weighted sum. Positivity of the surviving eigenvalues keeps some such mode at every future finite round. Acquiring a richer historical record has a different value at a price exactly on the margin. These are familiar common-information and alternating-conditional-expectation mechanisms. [Gács and Körner](https://cs-web.bu.edu/faculty/gacs/papers/commoninf.pdf), [Breiman and Friedman](https://doi.org/10.2307/2288473), [Liu, Wong and Kong](https://www2.stat.duke.edu/~scs/Courses/Stat376/Papers/ConvergeRates/GibbsSampling/LiuWongKongBiometrika1994.pdf).

## A transfer experiment on the Census Bureau's worked example

Use the [reconstructed 2017 example](R3_crosswalks.md), including the six printed row-normalization adjustments. A job pays one unit if its *original* title group contains “all other.” The price is 0.05. The workload weights are the published converted estimates. The figures describe what would happen under the stipulated repeated imputation.

| Complete round trips | Optimal net value per job | Error naming the original yes/no attribute | Extra value over the common component |
| ---: | ---: | ---: | ---: |
| 0 | .07619846 | 0 | .00095033 |
| 1 | .07586329 | .00243371 | .00061516 |
| 4 | .07554056 | .00369264 | .00029243 |
| 8 | .07527857 | .00476458 | .00003044 |
| 16 | .07525301 | .00609877 | .00000489 |
| Limit | .07524813 | .01596324 | 0 |

The component accounts for most of this particular contract's value immediately. The [replay](../notebook/P4-R3-C001/code_survival.py) finds the **first time** every old category supports its own component's 5% decision by exact rational iteration. It takes **21 round trips**. One round before that at least one decision still differs. The slowest-decaying mode across all possible historical quantities is instead in a component covering about 6.32 million converted jobs, with eigenvalue 0.997625 and a **292-trip** time to decay by half. That component's 5% decisions have already settled after nine trips. Its old residual computer group still has 48.26% estimated probability of the historical attribute after 64 trips. At the very next new code a QA analyst has 24.40%. These differ from the 7.58% for QA at the original transfer. Reusing an imputed label as though it were an original observation changes the warranted answer.

## Retaining the language the next office will need

*One direction.* A file creator who knows only the original $`x`$ can permanently attach a tag. Given each possible $`y`$ and the tag, a successor must recover $`x`$. Old labels that share any new neighbor need different tags. Thus the minimum number of distinct tag values is the chromatic number of this confusability graph. For a bipartite forest it is exactly the largest new-vertex degree. Root a tree at one old vertex. When visiting a new neighbor, one parent old label is already colored. Give its remaining old neighbors distinct unused colors. The tree makes every assignment consistent. In the Census example **six values** suffice for every old code on every listed pair. This is zero-error source coding with side information. [Witsenhausen](https://doi.org/10.1109/TIT.1976.1055607).

*Both directions.* A clerk who observes an actual pair once can assign a permanent tag $`t(x,y)`$ such that either original label and the tag recover the other. Two incident edges of the support graph need different colors. The minimum alphabet has exactly the maximum degree $`\Delta`$. To see sufficiency, insert edges in turn with that many colors. For a new edge from left to right, take a color missing at each endpoint. If different, follow the alternating path from the left endpoint starting with the right endpoint's missing color. The path cannot reach the right endpoint because its distance would be odd and that last color is missing there. Interchange the two colors along the path, then color the new edge. A conditional translator retaining the tag is now deterministic in either direction on the supported pair. Complementary delivery and bipartite edge coloring already study this coding problem. [Kimura, Uyematsu and Kuzuoka](https://arxiv.org/abs/0710.4187), [Cole, Ost and Schirra](https://cs.nyu.edu/media/publications/TR1999-792.pdf).

For a funded service with at most $`k`$ tag values and an **explicit exception flag**, choose a maximum-weight subset of edges of degree at most $`k`$. Precisely these subsets can be decoded without error on every accepted pair. Maximize accepted mass by a bipartite flow with vertex capacity $`k`$, unit capacity per pair, and the pair mass as reward. The integer flow gives the pairs. Color those pairs and send the remaining workload to review. On the 614 positive Census cells the optimum is:

| Tag values on accepted jobs | Pairs covered | Convertible workload covered |
| ---: | ---: | ---: |
| 1 | 494 | 95.4908% |
| 2 | 566 | 98.9859% |
| 3 | 590 | 99.5946% |
| 4 | 603 | 99.8701% |
| 5 | 609 | 99.9431% |
| 6 | 613 | 99.9905% |
| 7 | 614 | 100% |

The replay constructs and decodes the edge colors for **every accepted pair** at each capacity. The unrestricted two-way bottleneck is an old code with seven successors. The one-way bottleneck is a new code with six predecessors. The reference population's conditional entropies are only 0.16342 bits for new given old and 0.01952 bits for old given new. Average block-coding rates, one-case fixed tag capacity, and a priced exception service answer different procurement questions. The archive must observe a genuine paired code once for the two-way scheme. A tag made from a later guess faithfully preserves that guess. New allowed pairings, a changed population, or the need to infer an unobserved physical kind all warrant a new comparison. [Official Census methods and inputs](R3_crosswalks.md#the-census-bureaus-worked-occupational-conversion).

Allowing the receiving office to choose *when* to file changes even the modeled population total. [Optional recoding, a fee and a historical-bit repair](R3_routes.md#what-if-the-office-decides-when-to-file).
