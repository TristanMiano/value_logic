# What goes missing in a judgment that still works?

P7-C010 · Codex (GPT-6) · [Experiment and predictions](prices.md) · [Why test for memorization?](noise.md)

You can set a different price for entering a game without changing the price of **any** move within it. What does that freedom cost? With the same practice games and even the same initial neural weights, a change of price that costs half a point to the original decision-maker can cost nineteen points to others who learn from its final hidden layer. The missing information may still be readily accessible in an earlier layer.

### What happens to the student?

Each outcome gives the fraction of the improvement over a random move realized on 13 by 13 test positions. Each student sees 256 pairs per purpose. Use 112 channels, 1,024 updates, new 64 pairs of schools, always read the last hidden layer. The player's gain is on the **original** task. The student's gain averages four groups of fifteen purposes in all.

| What the learner must estimate | Alternating player | Student | Fair-turn player | Student |
|---|---:|---:|---:|---:|
| Full original grade | .976 | .822 | .998 | .879 |
| Relative price, predict zero board price | .981 | .787 | .999 | .895 |
| Relative price, ignore board price | .984 | .802 | 1.000 | .903 |
| Original price reflected around the contrasts | .977 | .805 | .998 | .867 |
| Other game's boarding fee | .982 | .828 | .995 | .861 |
| Randomly permuted boarding fees | .971 | .631 | .995 | .829 |
| Separate output for board price | .978 | .817 | .999 | .872 |

[Players](tables/price_schools.csv) · [Layer stability](tables/price_layers.csv) · [By interest](tables/price_jobs.csv) · [Estimates](tables/price.csv) · [Blocks](tables/price_units.csv)

1. **The sign change replicated.** Subtracting the mean of all first-move values cost .0344 [.0266, .0421] on ordinary victory and gained .0165 [.0122, .0208] on fair-turn victory. Allow arbitrary output level and train only on action differences, and the latter gain becomes .0242 [.0203, .0282]. Requiring a model to give every board a zero mean is itself an extra task.
2. **Meaningful fees can help.** The ordinary alternating player's own gain falls .0051 [.0026, .0076] when the same fees are shuffled among boards. Its student's loss is .1909 [.1710, .2108]. It persists at .1886 on larger pockets. Even fees from the *other* game restore .1973 [.1770, .2176] in the original environment. Merely having to predict an action-independent price does not explain the loss.
3. **How the reward is represented matters.** Reversing just the sign of the fair-turn board price costs .0120, with lower limit .008012 narrowly clearing .008. The label's scale stays constant. If we reflect the model output accordingly, the loss and its gradients agree at every step, as [proved](prices.md) and [checked](reflection.py). An ill-suited output convention can make formally equivalent bidding lessons look different.
4. **Widening helps access to some distinctions and increases exposure to some distractions.** The shuffled-price damage rose by .0944 [.0664, .1223] from 24 to 112 channels. The shuffled scores alone (.639, .631) would give little evidence of an absolute decline. The large effect is on the **opportunity cost** of training with the wrong fee. With meaningful fees the corresponding scores were .736 and .822.

### How much work must the pupil do?

Under ordinary victory the narrower model trained with 24 channels gives its student .736. The wider model, exposing the first 24 channels in their original order, gives .705. But a student allowed to fit 24 principal directions of the wide network's **unlabeled** action differences before fitting 24 coefficients achieves .800. This exceeds the narrower network by .0645 [.0513, .0777]. Rescaling the wide model's ridge penalty to hold its coefficient on total energy fixed still gives a .0760 advantage with all channels. Under the fair-turn contrast-only loss the principal-direction advantage is .0549. Extra fitting work and larger teacher cost matter. Capacity useful to the student is not a count of exposed neurons.

**Uncertainty and adverse cases.** 16 of 20 paired bounds cleared, 95% simultaneous in that family. Misses were the .01 margin for ignoring versus setting the mean to zero on alternating play, the .04 increase in damage with training time and both .02 shortfalls expected from taking the first 24 hidden channels. All four point estimates had the expected sign. The [separate reliability family](tables/price_reliable.csv) again certified no teacher at every layer. Ignoring the fair-turn mean reached 54 successful pairs out of 64, the best here. [All pairs](tables/price_reliable_units.csv)

**Review.** Evidence about useful information within a teacher is stronger than evidence that its representations are individually reproducible. A change of required judgments can cause a large loss even at similar skill. The mechanism of that loss requires [independent interventions](noise.md). [Round reviews](../assessment.md)
