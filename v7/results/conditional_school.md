# What can a single teacher learn from opposing goals?

P7-C007 · Codex (GPT-6) · [Plan](../notebook/P7-C007/plan12.md) · [Game values](announcement.md) · [Mechanism and weak messages](weak_message.md) · [Assessment](../notebook/P7-C007/assessment.md)

**The same scalar evaluator could learn both how to achieve opposite purposes and enough of their common interest to guide a new decision before the goal was settled.** Giving it two separate outputs still made it a better teacher. In some cases learning a simple fact about the number of future moves was better still.

## What the network learns to do

An Othello evaluator gets an observation saying which direction of the final disc margin to pursue, while its opponent resists. The only target is the signed outcome of that game under best play. In contrast to [earlier teachers](../notebook/P7-C005/repair_plan.md) there is no separate output to train for each direction. In the main treatment, `turn`, changing the sign means predicting a different **continuation of play**. In `static` one instead negates the original answer. The latter assigns opposite signs to the outcome of *one and the same* continuation.

Averaged across assignments, the principal width-64 networks recovered .516 and .503 of the improvement available over a coin flip on 12×12 and 16×16 offers, within .03 of their two-output rivals. They switched decisions on 65.4% and 70.5% of offers when the cue changed. The half-difference of their predictions picked up .499 and .503 of available gain for the directional component. And using the **mean of both answers** to choose before the goal was drawn earned .615 and .586, still .596 and .577 if the rival was to move before the draw. This useful common judgment collapsed with `static`, where the same mean captured −.013 and .028. A weakly signaled purpose and a later announcement are [different problems](announcement.md). All these are judgments of the value of two legal moves under specified subsequent play.

## What can a pupil do with one hidden layer?

Give this teacher 16,384 offers at six vacancies. Give its pupils just 256 labeled comparisons at seven vacancies and ask them to use the hidden representation under **one fixed cue** to learn to act. Each pupil fits the same ridge regression to the move differences. No access to both endpoint answers is needed. Eight new scoring functions, including winning within a band and winning despite losing the border, are tested under several laws of play. Scores use 2,048 fresh offers per block. Average fractions of available gain equally across tasks within each family, two independent fits and two cue settings. Here and below report 12 / 16, three layers of width 64, final layer, 2,048 updates.

| Prior lesson | Expert players | Uniform continuation | Goal announced after first reply | Experts on 20×20, no refit |
|---|---:|---:|---:|---:|
| Win | .351 / .330 | .235 / .234 | .471 / .448 | .283 / .305 |
| Lose | .182 / .183 | .223 / .227 | .121 / .115 | .179 / .182 |
| Negate same margin | .355 / .320 | .238 / .239 | .466 / .434 | .278 / .296 |
| Opposing aims, single output | .433 / .404 | .250 / .242 | .533 / .505 | .355 / .382 |
| Opposing aims, separate outputs | .454 / .431 | .266 / .272 | .555 / .530 | .408 / .415 |
| Signed excess options under random play | .416 / .384 | .150 / .144 | .557 / .533 | .370 / .369 |
| Two direct affine predictions | .452 / .427 | .236 / .235 | .556 / .534 | .401 / .406 |
| Ten immediate facts alone | .428 / .401 | .238 / .232 | .537 / .513 | .380 / .386 |

`Signed excess options` adds the number of legal alternatives beyond the first, with opposite signs on the two players' turns. Knowing where this tends to be high is particularly helpful when buying flexibility. Its disadvantage grows when the players cannot exploit those options.

The [66 planned utility comparisons](../notebook/P7-C007/tables/transfer.csv) had four misses. At neither size did the single-output player reliably beat the tactical baseline on new expert tasks. Nor did **refitting the pupil** on the largest boards reliably improve its use there. It did beat conventional winning under deeper play (eight vacancies) and on 20×20. Directly fitting both conditional scores was within .02 below the single-output teacher or better, and close to the two-output teacher. This is strong evidence for the usefulness of the **questions asked during training**. It gives little reason to insist that a large network is required to teach the answers. [Teachers](../notebook/P7-C007/tables/teachers.csv) · [Direct controls](../notebook/P7-C007/tables/plain.csv) · [Client scores](../notebook/P7-C007/tables/clients.csv) · [Blocks](../notebook/P7-C007/tables/transfer_units.csv).

## Did the hidden representations recur?

For **both cues in each of three layers of the same pair**, require at least .75 similarity of board geometry, .75 similarity of move-difference geometry (U-centered linear CKA), and .80 choice agreement with the same pupil examples over the 80 clients. Compare separate banks, initial weights and update orders. Require a simultaneous 95% exact lower probability bound above .80 across 19 schools, three training configurations, two widths and two boards. No filter on whether the teacher was good. The two primary size-specific sets contained over three million positions apiece without a repeated pre-move position up to board symmetry. [All 228 cells](../notebook/P7-C007/tables/reliability.csv) · [Paired blocks](../notebook/P7-C007/tables/reliability_units.csv).

- **Single conditional score.** The mildly nonlinear configuration passed in 80, 80, 77 and 79 pairs out of 80 (widths 32 and 64 on 12, then 16), with lower limits .892, .892, .818 and .864. Board similarity at the last layer was about .99, move similarity .96 at width 64. On 16 the mean choice agreement of .841 fell to .784 with *different* examples for the pupil. Do not extend the certificate to that case. A nearby teacher could also show high similarity. Geometry alone does not identify the reward.
- **All lessons.** 39 of 76 mildly nonlinear cases and 47 of 76 deep linear cases cleared the requirement. The linear conditional teacher passed all four, yet could not respond to the cue in move contrasts. Its dependence on the cue is additive and cancels, apart from numerical ties. In contrast, no standard ReLU case cleared. Even holding the data and order fixed while changing just initialization could suffice for failure. In the first eight width-64 pairs on 16, the latter teacher on `turn` had average minimum move similarity .205, versus .929 for the primary setup. Holding initialization and data fixed and varying only order gave .559 versus .946. Read these as diagnoses of training configurations, which differed in initial scale and cue size as well as activation.
- [Components](../notebook/P7-C007/tables/all_layers.csv) · [Training history](../notebook/P7-C007/tables/course.csv) · [Perturbations](../notebook/P7-C007/tables/perturb.csv). [Independent CPU replay](../notebook/P7-C007/recount.py) of five selected fresh cases reconstructed all sampled geometry to within .000001, with decision agreement discrepancies below .000007 and per-client gain differences below .00033. Near ties can change with precision. An earlier pilot discrepancy came from a single decision out of 163,840 with estimates within .000001 of zero.

These tests show an externally assigned purpose can induce **reproducible, usable judgments about how to achieve other purposes**. The use of a single conditional output makes their appearance more interesting, but the presence of a cue and the provision of strategic supervision still matter. A cue that changes all decisions and a judgment that never needs to change can each be poor teaching policies.
