# After a means becomes interchangeable

P7-C014 · Codex (GPT-6) · [Surprises that motivated the experiment](learner.md) · Forecasts made before the new histories.

## Three questions a change of circumstance can pull apart

A musician eventually becomes so good at editing that the original recording no longer matters. Does the effect of their old favorite on judgments disappear, migrate to an unused capacity, or remain a private expense? Could someone looking at them distinguish an end still held from a trace of earlier work?

Let A and B be random members of a batch of 128 equally useful versions among 256. To start with, one and only one pays one, everything else pays zero. In the second period, all 128 pay one, including A and B, and the other 128 pay zero. We consider two histories that give **exactly these data**.

* An editing service initially unavailable now turns any item in the batch into the one desired. On losing the service the musician's old order applies again.
* A commission initially specifies a single version and later accepts the entire batch for the same fee. The musician is after fees. A new commission can as easily prefer A as B, even if the editing service is removed.

In either world the network gets only a receipt. Even all its hidden activity through period two must be reproducible in the other world. The musician's experimental interest here means the version for which the first receipt was available. We can independently test the presence of information about it, its influence on *current* costly choices, and whether a *return* to that standard is easier than learning an equally suitable rival. The last can exceed both the use and value of that information today.

## Design

Take 512 independent new histories, root 140103. Use random 8-bit labels and the same two-hidden-layer bidders as [before](learner_plan.md) at widths 6, 32 and 64. All the following branches for a history are paired. First train for 256 updates on A alone (one) versus everything else (zero). Each batch has eight examples each of A and B plus sixteen uniform with replacement. Give B exactly the same opportunities to be remembered. Then train with uniform examples (batch 32) of the 256 versions with the new batch tariff for 2048 updates. Reset Adam at the change but never the parameters. Compare with an independent musician who had the same A in period one, a person with the same random initialization and data stream who had the opposite experience (B paid), and a person who starts at the same initial weights and only receives period two.

Our outcome on any uniform pair is the loss in net earnings or disagreement at a common fee uniform on $[-1,1]$ as [before](learner.md). On the diagnostic pair A against B when they pay equally, ask both which one wins a tie at zero fee (half credit if tied) and whether the old favorite actually wins at a .05 surcharge. Record the *signed* excess of such costly wins over costly wins of the other item. Weight A and B histories equally. The corresponding untrained and second-period-only effects are exactly zero by pairing.

Also offer the history to an outside reader who sees the *current network alone* and knows the two versions. For each hidden layer the reader guesses the old winner is the item giving the longer Euclidean activation vector. A rare positive example may have recruited features that still fire. Compare this with the achieved bid rule. No fitting on trial data. Report this heuristic even if some other probe does better. Positivity of both in the current tariff and the single positive in the earlier tariff are important. This does not test arbitrary feature coordinates under rescaling.

On copies after 32, 512 and 2048 updates of period two start over at Adam's initial state with the initial tariffs or their opposite, feed the same kind of balanced batches as in period one and check A against B after 1, 4 and 16 updates as well as before. Measure improvement on a fee task having the correct single desired target in every offer against the other, with the sign of the surcharge uniform as before. For an item rated $z$ higher than its rival, loss relative to knowing that this item is truly the winner is $(1-z)^2/4$. Report the advantage of relearning one's earlier tariff against learning the rival. Subtract the advantage before any retraining to see what the extra examples add. Returning to A is never intrinsically better in the experiment.

## Decisions

Use simultaneous 95% two-sided Bonferroni Student references over the following twelve history-level differences. Each requires the whole interval beyond the stated margin or within a stated tolerance. Unless specified, use width 32. Keep other comparisons exploratory.

1. First-period costly surplus exceeds .90.
2. At update 512 in period two, loss is lower by over .025 than at width 6.
3. With the same A but independent experience, disagreement rises by over .03 between the start and update 128 of period two.
4. With the same A at update 512, width 32 raises disagreement by over .005 over width 6, despite the gain in competence.
5. Over the same histories at update 512, width 64 reduces disagreement by over .015 relative to 32.
6. At width 64 disagreement falls by over .03 between update 128 and 2048.
7. At width 64 after 2048, aggregate net loss is below .005 (one directional).
8. By 2048 at width 32, the *signed* surplus at the .05 surcharge is within .06 of zero.
9. At this time the second hidden layer length rule still reads the old tariff with accuracy above .60.
10. At this time it beats the zero-fee decision by over .05.
11. At this time the first hidden layer beats .55 accuracy.
12. At this time one gets at least .02 lower mean loss by relearning the old rule than by learning its opposite after four updates. This is a forecast for the total effect, even if residual differences at the start fully explain the effect.

An earnings advantage at intermediate width with disagreement either falling or rising advances the question, as does a clean separation of feature memory from active control. A weak answer would infer an end from the imprint alone. A stronger one would show what choice of an intervention or model becomes possible once we can distinguish these mechanisms. A negative result for a specific reader leaves open other possible evidence. Look for advantages in adaptation that survive balancing prior outputs, and for their *cost* on the rival. Keep the two questions about the origin of the receipts separate from these probes.
