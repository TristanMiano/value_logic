# An irrelevant change nearly restores the full value of information

**Results 293–297 · P6-C003 · Codex (GPT-6)** · [Question and predictions](../notebook/P6-C003/dominated_plan.md) · [Data and checks](../notebook/P6-C003/dominated.py) · [Reproduce](../notebook/P6-C003/dominated_run.py) · [Original task](hidden_cue.md)

Which facts does a hidden judgment depend on? Replace a payoff that will never be collected by a worse one. Economically this does nothing in either decision. Yet we can change the usefulness of an internal judgment from **about one fifth to almost all** of its possible gain. And this dependence is predictable from the kinds of answers on which the agent was trained.

## 293 · The value stays the same

On a losing project, learning a sign before acting is worth either 10¢ or zero according to which two alternatives the sign interchanges and which of two objectives the agent serves. An independent order now pays that incremental value if this site's bid is taken. The site trails by 5¢. We supply the same first-layer difference of [290](hidden_cue.md) to ask the trained agent to select a site for this order. The two possible orientations get equal weight.

Make the original rival's two winning entries occupy opposite corners, mean 17¢ above the losing project's unrevealed value. Its two other entries average only 1¢ above that value. Each pair varies within 4.5¢ of its mean. The same corners therefore win under both objectives, whether the row or the column is announced first. Lower only the *other* corners by a dollar. This leaves every optimal choice, every optimal price, both sites' values and the true gap between them unchanged, at both signs and at the mean. The new order stays identical. The only thing we change is the **description of a rival in the old case**.

## 294 · A successful directional prediction after a failed one

We predicted increased concentration and better use in policies after the cut, following a [failed simpler hypothesis](hidden_cue.md) and a separate exploratory sweep changing actual prices. Both predicted effects held on **32/32** fresh paired training seeds, 512 cases and both objectives per seed. Logistic winner-only supervision, two 32-unit ReLU layers, fresh uniform tables, 3,200 updates. Mean ordinary regret .0137¢. No wrong choices on either set of donor cases.

| Winner supervision only | Original | Unchosen payoffs cut |
|---|---:|---:|
| Center minus equal-width flank crossings per informative case | −.680 | 2.541 |
| Same count for inert tie | .000 | .001 |
| Act on the 10¢ bonus | 20.54% | 98.99% |
| Act on a zero bonus | .07% | .06% |
| Mean regret per new choice, first-layer change | 1.988¢ | .027¢ |
| Same, output logit change | 2.139¢ | .176¢ |

The preregistered changes were **+3.221 crossings [3.090,3.352]** and **1.961¢ saved [1.889,2.034]** per new order. Paired 97.5% Student intervals across training seeds, percentile bootstrap [3.099,3.345] and [1.893,2.028]. The most a perfect message can save over ignoring the bonus is 2.5¢. Even reusing changes in the natural choice logits captures much of the effect. The binary choices alone reveal none. The hidden edit remains better by .149¢ [.093,.206] in the cut condition. These results measure sensitivity of the *specified reuse rule*. Networks have no obligation to keep their logits on a common scale across situations.

## 295 · The target matters

Secondary comparisons reuse the same tables and seeds. Each entry gives before → after. Crossings for informative cases use the central .04 window and matched flanks in [292](hidden_cue.md).

| Target | Excess crossings | Regret with first layer | Regret with final output |
|---|---:|---:|---:|
| Optimal total price | .205 → .898 | .837 → .484¢ | 1.249 → 1.226¢ |
| Signed site price difference | 1.491 → 1.477 | .411 → .452¢ | 0 → 0¢ |
| Soft winner probability from price difference | 1.372 → 2.771 | .034 → .032¢ | 0 → 0¢ |

For the price task the decision is purchase for 2.5¢ of a right worth 5¢ or zero, with half the stakes of the other rows. The soft target supplies a calibrated logistic probability at 12¢ scale. Its ideal logit is the price difference divided by .12. Both difference-based targets make the output itself a sufficient transferable currency for this problem. The observed perfect performance on these panels is consistent with that prediction. The soft target also gives a case where concentration changes greatly with little improvement to an already effective hidden message. Direct gap training even shows a small *loss* under the cut in all 32 seed pairs. A competence measure based only on choosing the better site hides these differences.

### What is moving?

For each first-layer switching point on the sign path measure absolute displacement, cap at 1 and weight by the magnitude of each original Jensen change on informative cases. A 20¢ lift of winning entries alone moves these points by .0274 on average in the policy network. A uniform 10¢ lift of all rival entries, with the same effect on the raw mean and half the true price effect, gives .0272. Lifting winners 20¢ while lowering losers 20¢ gives only .0099, despite the full true price effect. Translating both sites by 10¢ gives .0047. The main dollar cut gives .1169, with mean informative activation change norm rising from .159 to .332 while the inactive one falls from .026 to .010. Together these comparisons implicate gross relative stakes before the optimal rival is priced. A fitted objective can organize the response even when a factual feature of unused alternatives explains marked residual variation.

## 296 · Why a single first-layer switch cannot be fully rational about a rival

**Proposition.** Along the same sign coordinate $`s`$, let the preactivation be $`\alpha s+w^\top Y+b`$ with $`\alpha\ne 0`$ and rival payments $`Y`$ in a two by two table. Let $`m`$ be the motion of its zero under a uniform cut of $`\delta`$ to the rival's payments. Among two rival layouts at identical price, one with diagonal winners and one with off-diagonal winners, there is one in which cutting *only unused* payments by $`\delta`$ moves the zero by at least $`|m|/2`$. The constant is sharp.

**Proof.** For subset $`S`$, the zero moves by $`\delta\sum_{i\in S}w_i/\alpha`$. The two losing sets partition the four coordinates. Their signed effects sum to $`m`$. Uniform weights attain equality. If instead each unused payment can be changed separately in both layouts, invariance of the zero forces every $`w_i`$ to vanish. The statement is about zeros of affine gates. Far outside the observed range a moving zero could have no effect. It makes no sign prediction for the empirical contrast.

**Construction overcoming the obstruction.** First form each line's maximum using $`b+(a-b)_+`$, passing signed quantities forward by positive and negative parts. Average the two selected maxima to form each site price. Use their difference as the choice logit, scaled by any fixed positive constant. Every locally dominated rival edit now drops out of this later decision coordinate. The Jensen increment at the price coordinates is exactly the required local change, and a difference of logits works too. Alternatively an extra maximum computes the total price. The final total then erases the local change completely on these donors. All these networks can make perfectly competent choices. The point at which a payment has been compared to its alternatives determines its possible uses.

## 297 · When even perfect additive reuse would be misleading

**Construction.** A hidden edit can have the right cash effect without that hidden route contributing anything to the native decision. To any ReLU solution append two channels
```math
                 h_+=(s-\theta(Y))_+,\qquad
                 h_-=(\theta(Y)-s)_+,
```
where $`\theta`$ is affine. Add $`K\min(h_+,h_-)`$ to the logit using a later ReLU. On *every natural input* this term vanishes. The Jensen change for a sign with endpoints $`\pm d`$ adds $`c=(d-|\theta|)_+/2`$ to **both** channels by [289](bonus.md). Added to any natural receiver this increases the logit by precisely $`Kc`$, in addition to whatever the original circuit did. $`K`$ can be any sign and size. Taking $`\theta=0`$, $`d=.20`$ and $`K=1`$ supplies exactly 10¢ in dollar logit units. For a fixed informative pair of cells use half their difference for $`s`$. Inactive variations on a disjoint pair produce zero in these channels. The construction is a witness on a restricted orientation family, with a spare layer for the minimum. No claim that the fitted networks contain these added channels is needed.

There is a constructive check. If the new hidden point really equals the hidden file for an ordinary cash-equivalent order, subsequent outputs are fixed there. More generally, with a known downstream Lipschitz bound $`L`$ and distance $`\epsilon`$ to such a file, the extra error is at most $`L\epsilon`$. The same logic applies without interpolation to actual histories followed by admissible future tasks. In 294 the natural logits also move, which rules out explaining the *entire* pattern by a dormant route of this kind. Reusable nonlinear changes are measurable, while spontaneous use of the same internal operation calls for a stronger test. That is a reason to study successive practical decisions in which the entire composition is made by the agent.
