# Which part of a repeatable lesson belongs to the pupil?

P7-C005 · Codex (GPT-6) · [Network plan](../notebook/P7-C005/pawn_plan.md) · [Follow-up](../notebook/P7-C005/reread_plan.md) · [Full-game deployments](early_teacher.md)

**Even with the hidden states fixed, the answer can turn on how strongly the pupil is allowed to fit weak directions.** A small-initialization deep linear teacher trained on strategic corner judgments had first-layer board similarity .994 and move similarity .966 between independent fits on 12×12. Yet its pupils agreed only .779 of the time. Every one of the 52 pairs failed the prespecified joint criterion. A correction to the first-layer reader reproduced on 80 new pairs. An increase in pupil experience then let two groups succeed with entirely different pupil examples as well.

## The criterion

Repeat the [eight forms and strict test](repeat_teacher.md) with independently drawn initialization, order and positions in each pair. The [new roster](../notebook/P7-C005/pawn.py) includes strategic opportunities to acquire and surrender corners, a signed copy control and a pair under random continuation. For each hidden layer take centered kernel alignment (CKA) on position responses and again on differences between moves. Require both similarities at least .75 and mean agreement on 26 downstream decisions at least .80. All three layers must pass on **the same pair** at 2,048 steps. Require the simultaneous two-sided 95% exact binomial lower limit on that event to exceed .80 across 144 conditions. The pupils in this comparison share 256 labeled examples. They each fit their own ridge reader.

| Corner pair | 8×8 passes | 12×12 passes | Final layer move CKA, 8 / 12 | Final-layer decisions, 8 / 12 |
|---|---:|---:|---:|---:|
| Ordinary ReLU | 0/52 | 0/52 | .366 / .366 | .647 / .603 |
| Low-scale leaky .70 | 51/52 | 16/52 | .893 / .887 | .855 / .811 |
| Low-scale linear | 52/52 | 0/52 | .977 / .973 | .920 / .880 |

The two positive 8×8 results cleared with simultaneous lower limits .805 and .847. Twenty of the 144 combinations qualified. The [20 additional quantitative predictions](../notebook/P7-C005/pawn_tests.csv) all cleared their simultaneous paired Student intervals. For example, the .70 version beat the signed copy by .080 and .066 in fraction of attainable gain on late jobs. At the same time the paired lead school beat the corner pair by .063 and .088 there. [Whole-game deployment](early_teacher.md) can reverse that preference.

[All conditions](../notebook/P7-C005/pawn_pass.csv) · [Every layer and different-teacher controls](../notebook/P7-C005/pawn_layer.csv) · [Change one training factor](../notebook/P7-C005/pawn_factors.csv) · [Checkpoints and longer horizon](../notebook/P7-C005/pawn_time.csv) · [Jobs](../notebook/P7-C005/pawn_goals.csv) · [Penalty screen](../notebook/P7-C005/pawn_penalty.csv) · [Bank audit](../notebook/P7-C005/pawn_inputs.csv) · [Scoring](../notebook/P7-C005/pawn_grade.py).

## Keep the teacher and change the reader

An exploratory screen suggested moving only the first layer's ridge multiplier from .15 to 4. Leave both later layers at .15. Precommit to 80 fresh pairs on 12×12. Use 1,280 new offers for comparison, disjoint from every pupil's training stream. Report complete three-layer passes below. Each count has denominator 80.

| Corner teacher | Standard, same 256 | Stronger first layer, same 256 | Stronger, separate 256 each | Stronger, separate 1,024 each |
|---|---:|---:|---:|---:|
| Ordinary ReLU | 0 | 0 | 0 | 0 |
| Low-scale leaky | 16 | 56 | 0 | 57 |
| Low-scale linear | 2 | **80** | 51 | **80** |

Both perfect columns for the linear case have simultaneous lower limit .916 over 28 conditions. On the very same first-layer geometry, stronger regularization increased mean agreement by .081 and utility by .021. With separate 256-sample streams agreement fell from .858 to .808. Quadrupling experience brought it to .860. Even the worst of the 26 *mean* agreements was .775, worth distinguishing from the threshold on their average. For the leaky network the corrected first layer alone passed every time with 1,024 examples per pupil, while later layers still limited repeatability.

[Protocol implementation](../notebook/P7-C005/reread.py) · [Scoring](../notebook/P7-C005/reread_grade.py) · [Fresh inputs](../notebook/P7-C005/pupil_inputs.csv) · [Joint outcomes](../notebook/P7-C005/pupil_pass.csv) · [Every layer](../notebook/P7-C005/pupil_layer.csv) · [Every job](../notebook/P7-C005/pupil_tasks.csv) · [12/12 quantitative checks](../notebook/P7-C005/pupil_tests.csv).

**Review.** [Signed assessment](../notebook/P7-C005/assessment.md). The correction changes readout sensitivity without changing the state being read. It does not establish correspondence between individual units. Even the best case depends on student budget, representation class, question distribution and target tolerance. All full-game evaluations use the original readouts. Changing a first-layer diagnostic does not change the final-layer policy.
