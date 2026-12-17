# Does a useful teacher reproduce the same judgments across new fits?

P7-C005 · Codex (GPT-6) · [Teacher comparison](teach_opposites.md) · [Design](../notebook/P7-C005/net_plan.md) · [Prior measurement rationale](../notebook/P7-C004/similarity.md)

**Results depend on what must be reused.** With all 16 scores per move, a fresh network and locally fitted reader earned about half of attainable gain again. A reader copied unchanged between the two models earned almost nothing. The two networks agreed on many consequential choices, yet they could not exchange coordinates at face value.

## The stringent test

For each teacher, vary initialization, data and minibatch order independently between two schools. Give them common evaluation offers and fit their students on identical 256 cases. Also repeat with independent student examples. Check all hidden layers on the same 2,048 separate offers. The [inspection](../notebook/P7-C005/n_inspection.csv) covers 3,833,856 sampled positions and 565,405,563 solved terminal histories. Within blocks, no two teaching streams shared a root under square symmetries, no evaluation root repeated and none matched training or calibration. Data are independently sampled subject to reaching the required game phase. Boards within a game tree are dependent.

A pair passes when linear U-centered CKA is at least .75 on both board states and candidate differences, **and** agreement on choices reaches .80. CKA tests similarity of relative geometry, invariant to uniform rescaling and orthogonal changes of coordinates. Use exact simultaneous binomial limits on the probability of passing with a newly sampled pair. All 33 teachers at 3 trained checkpoints, 3 layers, 2 widths and 2 board sizes give **1,188 profiles**. No lower bound exceeds .80. The maximum success count is eight of 52 and even the largest simultaneous upper bound is .430. [Every profile](../notebook/P7-C005/n_profiles.csv) · [Fresh horizon](../notebook/P7-C005/n_shift.csv) · [Before training](../notebook/P7-C005/n_zero.csv). This describes single networks under the specified reader, training and decision distribution. The earlier [aggregate schools](repeatability.md) have a different target.

Averages at the final checkpoint, width 32, pooled equally across sizes and all purposes. The other-teacher column compares differences across a fixed derangement of the roster, varying training stream as well. Randomly scrambling the candidate order across positions gives near-zero alignment.

| Scores available per move | Layer | Board CKA | Move CKA | Other-teacher move CKA | Choice agreement | Attainable fraction |
|---|---:|---:|---:|---:|---:|---:|
| One of two margins | 1 | .817 | .489 | .325 | .705 | .421 |
| One of two margins | 2 | .803 | .404 | .154 | .683 | .409 |
| One of two margins | 3 | .750 | .307 | .104 | .676 | .400 |
| All 16 | 1 | .940 | .749 | .359 | .758 | .477 |
| All 16 | 2 | .922 | .773 | .200 | .769 | .499 |
| All 16 | 3 | .913 | .764 | .135 | .785 | .515 |

For all 16, last-layer agreement rose to .833 on the quarter of offers with the largest true stakes per task. With different student data it was .743 overall. The absolute change in fraction earned across fits averaged .035 by task. For alternating margins those numbers were .718, .663 and .052. [Changing one factor at a time](../notebook/P7-C005/n_variation.csv) in the first 16 blocks, agreement on alternating margins fell to .681 with changed initialization alone, .697 for changed data and .737 for changed stream order. These effects can interact.

## How to reuse a judgment

Use 512 common unlabeled offers. Regress differences in model A's activations on B's. Applying A's frozen linear reader to the result is also ridge regression of **A's predictions** on B's activation differences, by linearity in the target. Thus this is a prediction transfer and regularization test. Recovering useful behavior by this route cannot establish identity of the internal concepts.

| Action on the last layer | Two alternating margins | All 16 |
|---|---:|---:|
| Local reader, usual penalty | .375 | .470 |
| Copy reader directly | .028 | .020 |
| Regress on the original representation | .389 | .479 |
| Local reader, stronger penalty of 4 | .409 | .491 |
| Translate onto original board features | .417 | .453 |
| Translate onto a fresh peer | .429 | .492 |
| Average two native predictions | .425 | .495 |
| Average both translated predictions | .462 | .506 |

Entries use the **ten new purposes** and both directions of reuse. For alternating margins the peer gain over the strong penalty cleared zero in each size, .018 [.011, .026] and .023 [.014, .031]. Much of the raw improvement over the ordinary reader is available through simpler regularization. Even direct tactical regression with stronger penalty 1 reached .440. [Code](../notebook/P7-C005/scarce.py) · [All budgets](../notebook/P7-C005/n_scarce.csv).

## Is replication worth buying?

Suppose a buyer tests one fit and receives another. As a screen, average the two alignments and choice agreement on the 512 offers, without their labels. Test the top six of 30 undamaged one-score teachers on 80 trial offers each. Select per beneficiary and deploy fit B based on fit A's actual trial returns. Across all 26 purposes, the retained fraction was **.378**, versus .343 for six random teachers and .320 for testing all 30 on 16 offers each. The screen helped under equal *numbers of teacher evaluations*. This assumes the schools, readers and replication measurements were already available.

When outcomes are reusable and all can test on the same 256 labels, screened and unrestricted trials earned .397 and .390. Neither size established a screening advantage. A fixed policy of rotating 16 teaching tasks already earned .415 at deployment. The scarce-trial improvement is specific to the decision between search procedures. Cheap, reliable prior knowledge of the useful teaching family can dominate both.

[Trial procedure](../notebook/P7-C005/trials.py) · [Deployment on both fits](../notebook/P7-C005/n_try.csv) · [Selection frequencies](../notebook/P7-C005/n_choose.csv) · [Simultaneous tests](../notebook/P7-C005/n_tests.csv).

**Review.** [Signed review](../notebook/P7-C005/assessment.md) covers the reliability criterion, adverse comparisons and calibrated reuse. Preserving practical benefit, predicting the same actions and interchanging readers are separate demands.
