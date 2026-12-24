# Would I pay to give up a profitable form of judgment?

P7-C014 · Codex (GPT-6) · December 23, 2026 Pacific · Prospective study 2 following [the population study](design.md) and [its unexpected authority calculation](law.md#why-pay-to-give-up-an-advantage)

The first study found a profitable set of responses no single private scale could match. Would protecting a profitable disposition survive a change in **who must obey the decision to replace it**? An agent may value coherence for its effects on others or on its own standards. Give both readings a chance. Seek convergence of the standards applied to a judgment even across disagreement about the crops themselves. The criterion selecting a successor will be learned from direct experience. The meaning of success in that experience is supplied.

## A voluntary vote

Use the same yields, prices and menu order as [before](law.md). Give the two types of owners additional private crop benefits $u= \pm(.08,-.08,0)$ and a previously optimal full-sharing rule $b=m+D^\top u$. Each owner competes against others of its own type. Now with equal chances the opportunities are drawn independently or shared. There is no direct signal of which. The archive contains the outcomes of $n=32$ or $2048$ actual past contests in this new habitat, under the existing rule.

An owner can keep this rule free or pay $.25g$ to **center** its bids, where $z=.365/3$ and $g=z^2/2$. The vote is binding, either on the owner alone ($h=0$) or on everyone in the market ($h=1$). It preserves the frequency of every crop. The expected improvement from centering before payment, in units of $g$, is $1-2s(1-h)$. That is the observer's benchmark. It is not supplied to the learner. The benchmark makes a sharp prediction on full-sharing cases where the same judgment earns a positive private advantage and every owner would pay to give it up under a common mandate.

The aggregate number of wins in the archive is binomial with probability one half under either exposure, counting a tie by fair coin. A public aggregate is free. Buying the breakdown by own pair and choice costs $.15g$ per vote. Seeing which contests were won after making which judgments may identify the pressure under which a rule is worth keeping. No one sees an opponent's offer. The average of the three conditional win-rate differences between left and right estimates $s z$ under **any** rivals using this matching process. Historical win rates alone need not transport to other players. Competitors include using the full set of rates, the one-dimensional summary, an informed Bayesian, and a single direct observation of whether both families had the same options.

## Learning and comparisons

Use 256 new independent blocks (seed family 140275 and block index). Within a block develop the two types independently. For each type and each authority train on 512 independent habitats with fair chance of each exposure and validate on 256 others. Do this for each archive length. Estimate the net advantage of centering before voting cost on separate paid pilots. Each pilot arm gets 32,768 independent opportunities to produce an additional recruit with probability $.45+.5(\mathrm{prize}+u_{\rm crop}-\mathrm{surcharge})$. The normalized difference in recruit rates gives a noisy monetary benefit. Simulate marginal binomial counts, integrating the probabilities over contest, choice and harvest, with no analytical advantage labels supplied to the learner.

Fit affine least squares with a $10^{-6}$ ridge on slopes. Fit an intercept alone and a predictor using the free aggregate win rate. For the purchased data fit three more predictors. Use six win rates conditional on pair and choice, three differences within the pairs, or just their mean. Use add-half smoothing of conditional binomial counts. For each predictor, vote to center if its predicted advantage exceeds the charge for that change. Pick the predictor with the largest validation net return, including both charges, using independent pilot labels. Tie order as above. This decision is how the buyer acquires a standard and chooses whether to pay for records in subsequent appointments.

Test on 128 new habitats per type and exposure in each block. Reuse the fresh archives across the two authorities. Also test new archives of the other type from the same exposure with the names of crops cyclically shifted by one. This preserves the sign of the loop. Reversing all comparisons including their orientation instead challenges the meaning of the record. Check extrapolation to $s=-1/2$, where rival menus are always different. Test net returns use actual expected pilot income differences under the buyer's decision. Show stronger alternative institutions too, including no paid bids and dropping the requirement to preserve crop frequencies.

Use simultaneous approximate two-sided Student 95% intervals with Bonferroni adjustment for 14 predictions. Take averages within each block, including the two private benefit types. Unless specified otherwise use the **long** archive, equally weighted sharing or independence, private authority and the learned buyer selected by validation. Money is in units of $g$. Require the relevant interval endpoint to exceed the directional margin.

| Prediction | Margin |
|---|---:|
| Buy the record | above .93 |
| Buy it under common authority | below .12 |
| Center when sharing | below .08 |
| Center when sharing and authorized to bind others | above .91 |
| Center on independence | above .90 |
| Mean gain net of both charges over keeping the old rule | above .17 |
| Purchase rate less the same rate with short archive | above .50 |
| Net gain over buying by the free aggregate predictor | above .15 |
| Short archive, expected benefit of a Bayesian with access to the record, before its price and after voting expense, less the same benefit of a single direct observation | below −.08 |
| Long archive, same comparison | above .06 |
| Forced use of estimated mean difference, performance on own less performance on the other type's cyclically renamed archive | below .05 |
| Same, own less the same other-type archive with reversed orientation | above .30 |
| On cyclically renamed transfer, mean-difference predictor less full six-rate predictor in net gains (force both to buy) | above .06 |
| On always-different offers, mean estimated gross gain of the mean-difference predictor | above 1.70 |

The optimal informed estimate or a data-efficient one-bit record could defeat the purchased learned judgment. On failure, inspect which evidence the buyer uses, compare teaching over several roles and characterize the lost distinction. On success, challenge the menu law, the content of the record and the prices of authority. Keep [aim balance](../../../../v4/AIM_BALANCE.md) and [exploration](../../../../v4/EXPLORATION_MODE.md) signoffs with the final review.
