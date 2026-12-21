# Which errors a teacher should learn to avoid

P7-C010 · Codex (GPT-6) · [First study](teachers.md) · [Matched fees](payment.md)

Consider two ways to assign another task to a good player. In the first, require it to estimate an arbitrary boarding fee alongside the merits of its moves. In the second, ask what would happen if one site were to change hands after the game. One hurts later students. The other can help even if it doesn't change what move the player is trying to make. We compared the costs of asking, combining, ignoring and separately evaluating these questions.

## Is a noisy target damaging because the player memorizes it?

[Predictions and design](noise.md). The affected players barely fit the scrambled amounts on their own practice sets. To make memorization of an irrelevant assignment impossible, reassign each fee at each encounter. Preserve the entire difference in value between any two moves. Larger values below are better. Each pupil sees 256 price comparisons per job, first fifteen jobs grouped as before, evaluated on 13 by 13 boards.

| Task given to alternating victory player | Own performance | Last layer pupil | Pupil 10th to 90th percentile |
|---|---:|---:|---:|
| Ordinary price | .977 | .823 | .802–.846 |
| Same amount distribution, fixed shuffle | .972 | .630 | .542–.729 |
| Fresh fee per visit | .973 | .633 | .533–.713 |
| Average of four fresh fees | .978 | .688 | .608–.758 |
| Average of sixteen | .980 | .733 | .673–.788 |
| Replace fee with expectation, zero | .980 | .781 | .740–.819 |
| Fixed shuffle, estimate in separate head | .980 | .650 | .553–.747 |
| Fixed shuffle, grade only within-board contrasts | .984 | .795 | .758–.826 |
| Leaky rectifiers, fixed shuffle | .976 | .762 | .722–.801 |
| Leaky rectifiers, ordinary price | .980 | .842 | .816–.861 |

**The loss persists without a stable fee to memorize.** On fresh draws it is .1907 [.1711, .2103]. Its difference from the fixed shuffle falls within the specified ±.035. Averaging sixteen unrelated charges recovers .1008 [.0808, .1208]. These changes directly manipulate noise at training time. Just separating the last output while continuing to train shared layers to predict the wrong fact gives an uncertain .0201 [−.0100, .0501]. Grading only the contrasts recovers .1655 [.1436, .1875]. Averaging sixteen fees costs more labels. Subtracting the board mean from prediction errors requires all the action labels already supplied.

Fixed shuffle reduced the proportion of middle units with any positive output by .269 [.244, .294]. Keeping a small negative slope improved last-layer transfer .132 [.110, .154] under the shuffle, of which .113 [.091, .135] was over and above its advantage with ordinary payment. A path for learning from negative activations can soften the cost. The comparison changes the represented functions as well. It establishes no unique cause in the dynamics.

**Twelve of twelve mean bounds** cleared on 64 independent pairs. [Estimates](tables/noise.csv) · [Blocks](tables/noise_units.csv) · [All arms and layers](tables/noise_layers.csv) · [Pair checks](tables/noise_stability.csv) · [Individual pass records](tables/noise_stability_units.csv). No arm passed the joint guarantee on internal geometry and choices. At the last layer teachers with independently shuffled fees still had **higher** contrast alignment than the conventional ones (.857 against .786), while their students agreed on the choice from two moves less often (.665 against .758).

## Are fragile victories a useful second concern?

Now use fair random turns. Predict signed victory and the probability that changing one site's ownership would reverse the outcome. Encourage the latter by paying for both in one grade, or have the teacher learn both predictions but still choose moves according to victory. The [matched formulations](joint.md) include payments where every realized win remains better than any loss, yet anticipated fragility can change the decision. [A quantitative bound](fragility.md) shows how small this new preference can be.

On 19 by 19 boards, at 112 channels, measure benefit to eight new clients who care about [control, backup options and information](rights.md). The final layer's score is .721 with a second prediction. It is .657 with victory alone and .647 with fragility alone. A fresh random grade earns .679. All ten blends lose to keeping the two judgments separate, even allowing for simultaneous uncertainty. The closest is +1.75, with a gap of .0419 [.0307, .0531]. At that fee every final win still beats a loss. The blended teacher earns .988 in its **own** job, but only .913 by the victory standard. The teacher reporting both judgments earns .993 by that standard, despite the auxiliary prediction.

The original beneficiaries also gain, .0078 [.0039, .0117] over victory alone, considerably less than the .0645 [.0529, .0761] of the new ones. At 24 channels the new beneficiaries gain .0820 [.0664, .0976]. The strongest scientific claim here concerns the benefit of **keeping different questions answerable**. It does not require the agent itself to seek fragile outcomes. The new clients were chosen because this distinction could affect their choices. Further work would have to justify a demand distribution beyond this market.

**Twenty-one of 22 bounds** cleared in this separate family of 64 fresh pairs. Blind minus victory was .0220 [.0036, .0403], insufficient for the .01 lower target. The two-question lesson's advantage also survives comparison to that blind draw. [Estimates](tables/joint.csv) · [Blocks](tables/joint_units.csv) · [Every payment and cost to play](tables/joint_jobs.csv) · [Layers](tables/joint_layers.csv) · [Joint reliability](tables/joint_stability.csv) · [Individual checks](tables/joint_stability_units.csv). Again no lesson met the full reliability standard.

**Review.** The two interventions distinguish incentives to predict an arbitrary level, to answer a second valuable question, and to act on it. The second head and extra label might still account for the gain. The [identical-record experiment](oneprice.md) confronts those alternatives. Each study uses separate 95% simultaneous families, with the paired school as the unit and no joint claim across all studies. [Signed round reviews](../assessment.md)
