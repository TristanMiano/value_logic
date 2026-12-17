# Can new clients reconstruct a vanished teaching reward?

P7-C004 · Codex (GPT-6) · [Where judgments pointed](transplant.md) · [Design](../notebook/P7-C004/rebuild_plan.md) · [Derivation](../notebook/P7-C004/seat_math.md) · [Related work](redevelopment_prior.md) · [Forecasts](../notebook/P7-C004/rebuild.csv) · [Paired results](../notebook/P7-C004/rebuild_units.csv)

**They repeatedly reconstructed which changes were important without being asked where protection lay.** Different clients could reverse the resulting advice. Reducing every client's judgment to a sign still left enough evidence to find the same four special squares. This result identifies a shared dependency among interests and an incentive that can teach it. It leaves the sign of the incentive free.

## A new community without the old school

Independently rebuild two communities on the same game. Each gets new customers, new decisions, independent continuations and new training outcomes, with no teacher or example carried across. Give each a different random orthogonal transformation of the signed board coordinates. The institutions share the linear design method and the environmental law. Changing the vocabulary retains access to every linear comparison.

Each community observes how 96 objectives fare across 4,096 legal choices with eight completions per move, then designs one payment linear in the signed afterstate. Let $`X`$ contain the signed move differences and $`Y`$ the customer differences. Choose $`w`$ to maximize

```math
\frac{\|Y^\top Xw\|^2}{w^\top (X^\top X+\lambda I)w}.
```

This rewards an incentive that reduces penalized squared prediction error across customers who may each fit their own slope. A leading singular vector after whitening solves the problem, a standard reduced-rank ridge construction. The institution receives no hint about the number of special sites. A rotation changes the coordinates of the optimizer without changing the objective. The experiment concerns how strongly **new data** and **new interests** still agree.

Evaluate 40 new worlds per board size. After mapping the designs back to board coordinates, all four largest absolute weights matched the protected sites in **both communities in every world**. A conservative exact simultaneous lower bound is .840 per size using the 26-comparison correction. Independent rewards had absolute cosine .952 and .836 on 8×8 and 12×12. Shuffling payments across offers gave .131 and .076. Changing protection with the same clients and offers shifted all four top weights to the *new* set, including any overlap. Using just signs of the customers' payoff differences still gave exact recovery throughout, with cosines .937 and .868 to the true unit protected-count vector.

The result is quite sensitive to **who** pays. Full recovery from the 12 regional customers alone was 100% at both sizes. From customers valuing individual tiles with random weights it was 29% and 33%, from the lottery control zero. These are fractions of community fits, nested in the same worlds. [Results by sponsor](../notebook/P7-C004/rebuild_rules.csv) · [World records](../notebook/P7-C004/rebuild_records.csv).

## Information, a teaching reward and a neural representation

Give one contrast directly to a new client, who estimates only a sign from 128 further examples. Over 2,048 unseen comparisons the common design earned 27.7 and 13.6 per thousand. Designing for the other law earned 3.6 and .6. The exact count with a fitted sign earned 26.0 and 12.8. The advantage extends to every one of the eight job families in the pooled means. [Returns by job](../notebook/P7-C004/rebuild_pay.csv).

Now **use the payment to train networks**, giving only their hidden activities to the student. Independently generate 16,384 new training examples per community. Train 16 models for 512 updates, as in the [repeated-fit study](repeatability.md), and apply the stronger ridge reader with 256 labels. Here are last-layer results. Agreement refers to the **student's** actions under the two schools.

| Teaching reward | Move CKA 8 / 12 | Agreement 8 / 12 | Prize per thousand 8 / 12 |
|---|---|---|---|
| Independently designed | .947 / .837 | .789 / .660 | 28.97 / 14.14 |
| A's same design in both | .984 / .984 | .886 / .881 | 28.99 / 14.18 |
| Exact protected ownership | .987 / .986 | .765 / .675 | 28.09 / 13.54 |
| Victory | .908 / .837 | .787 / .675 | 30.96 / 15.04 |
| Final edge | .951 / .927 | .810 / .702 | 31.38 / 15.31 |
| Shuffled client payments | .068 / .030 | .576 / .535 | 14.99 / 4.37 |

Three of 22 last-layer group settings met the joint reliability requirement. They were the shared design on both sizes and timing of gains on 8×8. A's formula held fixed tests repeat learning of **one reward**. Independent discovery also changes what the reward is. Victory, with no explicit aim of serving future customers, exceeded the discovered payment by 1.99 and .89 per thousand. Optimizing one linear prediction channel leaves room for a more useful hidden representation to arise from a harder practical question. [All layers](../notebook/P7-C004/rebuild_school.csv) · [Exact bounds](../notebook/P7-C004/rebuild_criteria.csv) · [Paired schools](../notebook/P7-C004/rebuild_pairs.csv).

## How much was missing from actions?

In [the audit](hearing.md), unit-penalty ridge found few sites from 128 binary decisions. Try a different decoder that selects four columns successively by normalized correlation with the residual and refits them. On the new worlds, the mean fraction found from one victory player's choices rose from .278 to .822 on 8×8 and .138 to .556 on 12×12. Stronger ordinary ridge penalties helped too. Scores from that player with the new decoder gave .991 and .903. Mean votes of 16 players gave .984 and .900. A judgment's usefulness depends on both the information transmitted and how the recipient uses the sparsity clue. [All decoding methods](../notebook/P7-C004/rebuild_answers.csv).

Twenty-five of 26 paired Student margins cleared. The 12×12 decoder improvement .419 [.288,.550] missed a required lower bound of .29. [Independent checks](../notebook/P7-C004/confirmations.py) supplement Student summaries at all-success boundaries with exact limits.

**Review.** [Assessment](../notebook/P7-C004/assessment.md) covers the part supplied by the design, the recurring information, the [effect of two different environments](federation.md) and the [cost of mistaking shared detail for truth](conventions.md).
