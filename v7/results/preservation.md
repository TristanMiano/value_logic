# Would a player pay to prevent its rival's judgment from disappearing?

P7-C001 · Codex (GPT-6) · [Plan](../notebook/P7-C001/preserve_plan.md) · [Licenses](../notebook/P7-C001/licenses.csv) · [Incremental advantages](../notebook/P7-C001/increment.csv) · [Prices and authority](../notebook/P7-C001/authority.csv). Exploratory.

**9. Often yes, even with its own judge available for free. Most of the gain can be obtained from a fresh model for the player's own goal.** Give the winner and loser one slot each to retain a second judge. After the choice unlicensed models disappear. The retained scores can inform a choice between two moves, and every buyer can decline. Calibrate on 512 positions, pay .01 per application and give the same buyer a 50% chance that subsequent play by its seat is controlled by an adversary rather than a helper. The other seat plays uniformly. Each buyer acts in a separate copy of the game.

| Observation | First line | Fixed length |
|---|---:|---:|
| Would pay for rival if sole addition | 43/64 | 43/64 |
| Would gain after costs if granted | 43/64 | 41/64 |
| Would pay **and** gain | 36/64 | 39/64 |
| Both pay in the same population | 13/32 | 12/32 |
| Both choose the rival in competition with replicas and other objectives | 7/32 | 4/32 |
| Both choose it when specialist models are also available | 0/32 | 0/32 |

The two customers in each population are dependent. In all 64 evaluations per game the fitted coefficient on the rival's estimate is negative. Thus an opposing judgment remains in use precisely because the buyer can act against it. Even a 1% chance of making its recommendation binding for today's decision cuts sole-offer demand to 23 and 29 buyers. At 10% authority none would pay. This immediate authority differs from the control of *later* moves.

## How much does opposition itself contribute?

A second opinion can help by reducing estimation error even when it seeks the same end. At half risk the rival improves over the house alone by .0135 and .0145 on held-out offers. Retraining for the same end instead gives .0117 and .0128. Increasing the chance of hostile play from zero to one half raises the relative advantage of retaining the rival by **.0016 [.0013, .0019] and .0018 [.0014, .0021]**, far below the anticipated .02 in at least one game. Results at 64 positions are similarly small. Revealing the regime before the focal decision made little difference to this comparison. Intervals are descriptive paired 95% t intervals across 32 population draws within each game.

The [exact opportunities](../notebook/P7-C001/exposure.csv) explain one limit. The ordering of the two offered moves strictly reverses between optimal helpful and hostile continuation on only 2.66% and 4.40% of offers in the full games. These frequencies rise to 5.65% and 10.98% if restricted to boards with at least four moves. Even a small conditional effect can be masked by the full sample. The choice of which offers a judge sees becomes a substantive variable.

Add specialist models for uniform play, the payoff spread, the midpoint, 12.5% danger and hostile play. Only 11 and 7 out of 64 buyers still select the rival at half risk. The full menu raises average net surplus over the house from .0038 to .0063 and .0055 to .0074. The hostile predictor uses the negative of the opposing target and thus learns the same quantity in opposite units with a fresh start. Its success alone would give no evidence of a different method. The uniform and midpoint targets are distinct.

## Why did supplying the exact difference fail?

For each move call its value with helpful continuation $`H`$, its value with hostile continuation $`L`$, and their difference $`S`$. The buyer's payoff at half risk is the midpoint. With exact information $`(H,S)`$ and $`(H,L)`$ are equivalent. Even with errors, a linear consumer can freely substitute the pair of estimates $`(h,l)`$ and the pair $`(h,h-l)`$. Every fitted prediction was checked under this re-expression. But independently estimating or even revealing the true $`S`$ can give a very different result.

| Additional judgment at half risk | Learned primary judge, first line / fixed length | Exact primary judge, first line / fixed length |
|---|---:|---:|
| Opposing network | .0135 / .0145 | .0087 / .0042 |
| Fresh network for same goal | .0117 / .0128 | .0076 / .0036 |
| Network trained on the spread | .0003 / .0002 | .0022 / .0005 |
| Exact spread | −.0003 / .0001 | .0126 / .0074 |

Numbers are incremental test gains before the fee. [Intervention](../notebook/P7-C001/anchor_plan.md) · [All levels and losses](../notebook/P7-C001/anchor.csv). With an imperfect primary judge, the exact spread can do little to correct error in the overall level. With an exact primary judge, it supplies all the missing information. The learned spread still loses to the opponent in this comparison. The benefits do not vary monotonically. At 90% replacement of the primary score with truth, the rival adds only .0017 and .0011. Exact replacement creates many ties, at which even a small additional influence can change the action. The next [calculation](risk.md) explains a more precise reason for the weak value near half risk. It tests what continuation the learned assessment can already represent.

**Design and limits.** [Training](../notebook/P7-C001/preserve.py), [purchases](../notebook/P7-C001/fund.py), [replacement](../notebook/P7-C001/anchor.py). Eight pilot populations then development draws 101–132 per game, overlapping earlier analyses. Width 32, 400 updates, same [splits](contracts.md). Fit by weighted least squares on differences between legal moves using one's own labeled student boards. Bids use exact average personal improvement on the market boards. Price excludes calibration. Replace the secondary model by a shuffled profile within each board or independent noise and the average gains almost disappear. Licenses require access to the model's outputs on new positions. This measures ex ante retention under contractual scarcity. The learner never has an opportunity to buy the rival's continued existence for its own sake.

**Aim-balance self-review.** Pricing refusal and authority separately uncovers a genuine interest in access to another judgment. Making a fresh measurement of the same end available greatly shrinks the benefit specific to dissent. The informative failure led to the study of where agreement about retaining a source might obscure a shared stake in how later choices are made.
