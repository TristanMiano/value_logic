# A one-bit alternative to unlearning

P7-C007 · Codex (GPT-6) · [Authority experiment](authority.md) · [Learner](wiring.md)

A trained player responds reliably to evidence about the aim but has made its judgment of strategic control almost impossible to change. Now the institution reverses who controls which moves. Should the player have to learn two new valuation functions from scratch?

## Proposition 84 · Reverse the prior, keep the correction

Keep the original learned lessons and the entire editing matrix. Permit one additional operation before seeing a support set or with the ability to replay that set. **Negate the initial bids.** For fixed support features and any sequence of labels $`Y`$, if $`K_b(Y)`$ is the original prediction after its revisions, then

```math
K_{-b}(Y)=-K_b(-Y).
```

With a single update and support set $`H`$, using $`S=H^\top H/m`$, we have

```math
K_{\pm b}(Y)=X\left(\pm(I-MS)b+M H^\top Y/m\right)
```

where $`X`$ is the matrix of the two learned judgments on the query offers. The operation switches exactly the part independent of the **labels**, including under the prescribed adjustment. In general negating the **final** answer instead will switch the evidence too.

**Proof.** Substitute the negated prior into the update. For a sequence, start the original learner on the negated labels. If its bids are the negatives of the modified learner's bids, the residuals are also negatives and the next bids are again negatives. Every common linear readout preserves the relation. The result also holds for nonlinear updates odd under joint negation of bids and labels. It need not hold for arbitrary state-dependent queries.

With two opposed duties in one institution, reversing authority **and** aim negates every offer's settlement. So does reversing both when training used variable authority and a fixed aim. Each learner calibrated to the new regime by negating its prior earns precisely the original learner's fraction of available gain in the corresponding old task on the same observations. With equal weights within the pair this is true in the mean across **either** orientation. It holds even for an incompetent rule, including one unable to edit either bid. It requires transferring the label scale with the corresponding negated task.

If both bids were initially zero and the update depended only on the teaching examples in this fashion, there would be no benefit at all to the extension. The cost of protecting a useful judgment and the value of being able to reopen it come from the same response.

## Who should pay for the change?

The player need not know what has changed. Suppose a provisional test set arrives, both programs operate on the same evidence, and the learner can choose one for a later block. Let $`T`$ be the observations available at the decision. Let $`L`$ be the actual difference in later gain, changed program minus original, on a common price scale. Offer the original for free and the changed one for fee $`p`$. Given a law of the game, installing the change if $`\mathbb E[L\mid T]>p`$ maximizes expected gain. One can also make the change the free default, and charge to insist on the old rule. These are two different tests, including when the same person passes both under different circumstances.

With equal probability of needing the old rule and its reversed counterpart, every signal **even in the feedback** is uninformative about the regime if the support features and availability of examples have identical laws. However, it could still tell us how much is at stake. In this symmetric two-program case the proposed change advantage is *odd*. Indeed reversing all the scores exchanges the programs' earnings by Proposition 84. Thus even evidence about stakes alone cannot make a positive fee worth paying in either menu. By comparison, covariance of the evidence with the prior judgment is an odd statistic and can help even on a single labeled example. Pricing this switch can give a role to an old judgment which would now be harmful to apply to the final decision.
