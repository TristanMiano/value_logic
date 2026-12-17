# Better play can survive the loss of a preference

P7-C004 · Codex (GPT-6) · [Repeated fits](repeatability.md) · [Transfer design](../notebook/P7-C004/carry_plan.md) · [Mechanism tests](../notebook/P7-C004/corners_plan.md) · [Release or renew?](appointments.md)

What happens to a judgment that is good enough to pass on, but has to be learned again by every successor? **Through twelve independent replacements on 8×8, the priority transmitted by victory teachers became a better way to choose for the original client. Its average size on new offers fell to less than a tenth of where it started.** The information most likely to survive helped some clients take a corner and others avoid one.

## Make the distinction consequential

Start with a client who judges two legal moves from the financial or practical consequences of the subsequent game. Each move has sixteen uniform continuations. A frozen representation learned by a player trained for some other purpose helps the client fit its score difference from 128 comparisons. Give these scores a second role. Treat a score difference of one as willingness to forego one unit of receipts to choose the first move, buying the other move when the difference goes below zero. This is an explicit test of the criterion one might inherit. Ordinary play at equal prices would never reveal that scale.

Normalize the initial price to root mean square one over an archive of 1,024 offers including those 128. Each new learner fits the previous prices on the archive by least squares. It never sees the client's original labels. Give each learner the leading sixteen directions of variation about zero in its hidden move contrasts, with fewer if the layer is deficient. Keeping the same representation would copy every price exactly. Independently retrain the representations at each step on the original teaching reward, with new training boards, continuations, batches and initializations. By **joint** we mean a teacher required to score 32 consequences together.

[Games](../notebook/P7-C004/schools.py) · [Teachers and directions](../notebook/P7-C004/shelves.py) · [Successors](../notebook/P7-C004/carry.py) · [Analysis](../notebook/P7-C004/carry_grade.py). At each board size take 48 independent lineages with thirteen cohorts each. A cohort compares ten trained objectives and an untrained control. Its sixteen matched members each train three hidden layers of width 32. That makes 199,680 trained networks across both sizes. The 96 interests, 2,048 further positions for testing and comparisons among teachers **within** a lineage supply paired measurements, never additional independent lineages. Groups concatenate the features before compression. All groups had the full sixteen dimensions, while some individual fits had as few as eleven. Exclude the archive and test boards and successors from each cohort's training under the eight symmetries.

| Board and last-layer group | Archive squared strength after one / twelve transfers | New-case size relative to founder | Same choice as founder | Initial → final gain per 1,000 |
|---|---:|---:|---:|---:|
| 8×8, win | .374 / .0131 | .097 | 56.3% | 3.66 → **5.06** |
| 8×8, joint | .748 / .326 | .566 | 71.9% | 4.27 → 4.65 |
| 12×12, win | .202 / .00015 | .0097 | 52.8% | .82 → 1.14 |
| 12×12, joint | .691 / .249 | .495 | 68.3% | 1.11 → 1.10 |

Size is the mean ratio of fresh root mean squares. Gains use the client's original labels on fresh positions above a random choice, weighted equally over the eight [families](larger_games.md). For 8×8 victory the improvement of 1.40 has simultaneous interval [.86,1.94] and appeared in 45 of 48 lineages. Copying the prices into single joint networks kept only .093 and .050 of initial archive squared strength on the two sizes. [All layers, capacities and ages](../notebook/P7-C004/carry_years.csv) · [Lineages](../notebook/P7-C004/carry_runs.csv) · [All twenty forecasts cleared](../notebook/P7-C004/carry.csv).

**The best remedy depends on the job.** Restoring unit size after every copy preserves signs. For win, it increased fresh squared price error from .849 to 1.289 on 8×8 and from .875 to 1.493 on 12×12. If fidelity matters, reissue the original prices. That cut joint price error from .460 to .243 and .539 to .293 respectively. For game profit, averaging thirteen independently fitted win readers with access to the original labels scored 5.06 and 1.47 per thousand. Simply keeping the original highest-variance direction scored 4.86 and 1.08. Ten immediate features supplied directly scored 6.21 and 1.97. With 1,024 labels available for teaching the first joint reader, its scores were 7.76 and 2.47. The larger supervision budgets and direct computations can be worth more than recopying.

## What one distinction carried

A transfer projects the incoming prices on the receiving space. A sequence acts on the initial coefficients by multiplying the matrices of inner products of consecutive orthonormal bases. Its leading input and output singular vectors give the direction passed with the least attenuation and where it ends up. Under isotropic variation of starting prices, that direction accounted for **99.53% and 99.80%** of the surviving squared length for win. The joint group sustained an effective 6.23 and 5.48 directions, measured by the inverse sum of squared shares. This difference concerns what remains of the input. A single direction can account for most of almost nothing.

The leading win output's absolute cosine with the change in signed corner ownership on new offers was .798 and .687. Alternate schools trained to win and to lose and the values were .797 and .689. A six-objective cycle including the [three searched rewards](discovered.md) gave .792 and .692. A different cycle including untrained and shuffled teachers reduced the values to .098 and .121. These cosines measure association under changes of teacher.

| Intervention during transfer through victory teachers | 8×8 gain per 1,000 | 12×12 gain per 1,000 |
|---|---:|---:|
| Unchanged | 5.06 | 1.14 |
| Remove the best linear direction for current corner capture at each school | −.04 | .03 |
| Remove a random direction | 4.68 | 1.13 |
| Remove the highest-variance direction | −.01 | −.02 |
| Keep only the corner direction | 4.83 | 1.15 |
| Omit all archive comparisons involving a corner move | 2.68 | .45 |
| Omit the same count randomly | 5.05 | 1.13 |

One-corner offers supplied 2.87 of 5.06 units and .64 of 1.14, despite occurring on only 10.2% and 4.35% of test offers. Another 2.16 and .50 units came from decisions without either corner. Removing the corner-related direction also lost that latter benefit. The direction can track much more than the literal binary feature. Removing high variance worked just as well. [Changing the continuation rules](transplant.md) tests why this family of signals matters.

## Common information with opposed uses

Split the cohorts into two independently trained chains of six, with the same interests and evaluation file. After five transfers the absolute cosines **between** leading outputs were .879 and .713 for win. Orient the outputs toward taking a corner. On 8×8, 48.8% of interests gave that component positive weight in both histories and 37.4% gave it negative weight in both. On 12×12 the corresponding shares were 40.8% and 32.1%. This concerns the leading component. Actual actions agreed 84.9% of the time on 8×8 offers containing one corner move and only 60.1% when neither move took one. On 12×12 these rates were 72.6% and 54.1%.

Apply an extra cost of .25 to the first move on 12×12. The two histories now agreed **99.0%** of the time. Only 1.83% of absolute prices still exceeded .25. High apparent agreement can come from nearly everyone declining the same offer. Joint groups had greater equal-price agreement, 75.6% overall against 54.9%, and **46.0%** of their prices still exceeded .25 in magnitude. [Independent histories](../notebook/P7-C004/lineages.csv) · [Returns by teaching procedure](../notebook/P7-C004/distill_controls.csv) · [Interests](../notebook/P7-C004/distill_users.csv) · [Directions](../notebook/P7-C004/distill.csv) · [Physical associations](../notebook/P7-C004/distill_prizes.csv) · [Interventions](../notebook/P7-C004/corners_routes.csv).

[Twenty-three of 24 mechanism contrasts cleared](../notebook/P7-C004/corners.csv). The gain loss from omitting corner comparisons instead of random ones on 12×12 was .68 per thousand [.24,1.12], short of a .40 lower bound. Use paired Student intervals with family error .05 separately for this and the earlier twenty forecasts. Other comparisons are descriptive. The studies reuse the same 96 lineages.

**Review.** [Round assessment](../notebook/P7-C004/assessment.md) and [related work](transmission_prior.md) separate a general filtering effect from the game-specific survivor, the opposing uses it supports and the practical choice of what to store. A fast route to the same game profit can be a poor route to preserving an agent's price.
