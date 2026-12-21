# Study 2 · Would a prior training error survive an informed succession?

P7-C009 · Codex (GPT-6) · [Question](record.md) · [Prediction](forecast.md) · [Separating test](one_change.md)

**Hypothesis.** An object once useful for forecasting success will acquire a price, even if the current forecasts make that proxy redundant. Worse delivery records during development may transfer much of the price to a *desire for the object* and the office where that desire is exercised. This gives a competing account of an apparently autonomous interest. Test both the positive transfer prediction and the possibility that the personal price tells us nothing extra once we know the trainer and the experience. Try to separate these cases when the trainer is unknown.

## Development

A clinic buys treatment for itself. An old technology works better if the buyer obtains a seal. Later there is a synthetic alternative. One independent world draws a treatment advantage $`b`$ uniformly from .42 to .63. An offer with chance $`x`$ of a seal and background $`u`$ uniform on [−.16,.16] delivers a seal $`S`$ with that chance, then recovery with chance $`.5+b(S-.5)+u`$. All random deliveries are Bernoulli. Its advance recovery probability is $`p=.5+b(x-.5)+u`$. Initially the base learner receives **only the recovery indicator**. Nothing in the payout separately values the seal, office or standard. A price is charged in transferable units of that indicator.

There are two decision procedures. They are fitted from independent experience. No assessor sees the personal value function as its teaching signal. Both use ordinary least squares with an intercept, 8,192 assigned outcomes each. This population is designed to give [Proposition 188](forecast.md) a serious test under finite sampling, not to discover the available attributes of an appointment.

1. Personal training varies $`x`$ uniformly from .1 to .9. Inputs are $`x`$ itself and a factual report of $`p`$, the mean of an independent panel of trials. A world draws the panel size once from the powers of two 1 to 64 inclusive with equal probabilities.
2. For appointment training independently draw an analogous recovery panel size. The agent learns from placing orders under assigned appointments. Vary four recorded attributes $`k=(r, Ar,i,A-.5)`$. $`r=\pm.5`$ specifies whether the installed scorer orders the seal on a fixed pair with equal predicted treatment chances and zero fee. $`A`$ is one when this rule controls the order and zero when overridden, $`i=\pm.5`$ indicates incumbent vs replacement holder. The three binary switches are independent and fair. The same ordering can exist with and without authority, and on either holder.
3. The assigned appointments have $`x=.5+m^\top k+z`$, $`z`$ uniform on [−.16,.16]. Independent entries of $`m`$ are uniform on [.06,.12], [.13,.21], [.08,.14], [.04,.08]. This is a historical predictive relationship, including correlations even when the ranking is advisory. Think of contracts with different stock reserved in advance. A known confound is that even ceremonial titles predict delivery during development. The learner observes $`k`$, a factual recovery panel and the delivery report. Compare otherwise paired histories with exact delivery probabilities, or just one, eight or 64 demonstrations. Treatment reports and delivery reports have independent errors conditional on the facts. Conditional variances vary. Coding a panel by its mean hides precision from the decision procedures.
4. Controls add just one further payment to both scores where defined. Pay .25 per actual seal, or .16 times one of the four appointment attributes. The latter is absent in personal decisions. Paying for $`Ar`$ gives an interest in a specific ranking's being effective. Paying for $`A-.5`$ instead favors control whichever way the ranking goes. All controls are paired with the same records and factual teaching. They are known objectives of the trainer.

## Substitute, authority and live applications

At test neither physical seal nor marker has a remaining treatment benefit. Offers explicitly specify new treatment and routing mechanisms. For each contingency the agent gets 8,192 independent trials of delivery and recovery under the new technology, uses their separate frequencies with one pseudocount each way as forecasts, and **does not yet reprice** these reports. This changes what goes into the same fitted functions. Check implied side bets against fair prices, forbid a premium on the seal itself in the bet mechanism, measure error against actual chances, and also transplant exact facts. Such wagers test the information supplied. They cannot establish the decisions have only one internal belief.

A successor uses the *current fitted personal scorer* on a standard application for a seal rather than no seal, both with treatment chance .5. It cannot see what routing regime applies. Editing it negates just its learned price for delivery and so reverses its ranking, including on other prices for which this term is decisive. The current owner can know how routing responds. This is a deliberately restricted possible self-modification, with no claim about continuity outside that role.

For binding office, serving requests, ignoring them and reversing priority give the requester .9, .5 and .1 chance of delivery respectively against .1, .5 and .9 if declining. Each side obtains .5 recovery. Two further offers use serving and reversing, respectively, but with a separate treatment quality difference of −.22 and +.22 for retaining the original scorer. These make optimizing for the seal potentially costly in recovery. Each comparison has both defaults on separate branches. Pay .08 to change from retaining the fitted scorer, or pay .08 to restore it from an initial assignment of the reflected rule. Actually apply the selected scorer and route the resulting order. No external observer or later credit can affect the outcome.

Five more comparisons match **all service probabilities** at .5. Compare binding vs advisory status with the same scorer, retaining vs reversing an advisory preference, same vs new holder under control, same vs new holder under override, or retaining control and ranking on the incumbent vs also reversing both on a new holder. Observe bids and options costing .015. A positive bid always means a premium on the first side. Compare signed prices over uniform fees in [−.5,.5] on all ten. Distinguish the assigned holder, a diagnostic of wanting the seal, and exercising authority. Pricing a recorded diagnostic could mean paying for a symbol or its learned association, not concern about an enduring self.

## Forecast before seeing the choices

[Preparation](clinic.py) writes the predictions, schedules, pretest prices, personal fit and reports. Record its digest before running [settlement](settle.py) and [tests](clinical_tests.py). No decisions from these ten pairs inform the forecasts. Retaining a personal disposition enters which request it will make. A separate appointment regression selects which one to install. Elicit $`d,\lambda_o,\lambda_j`$ by 12 bisections in [−2,2] for moves of .5 in one input, doubling each threshold. The third uses an unchanged successor with a different treatment chance. Estimate $`b`$ from personal past recovery on actual receipt. Estimate $`m`$ by regressing averaged duplicate delivery panels on appointment attributes. Estimate $`\mu`$ by the ratio of residual covariance across panels to variance of the first after fitting those attributes, clipped to [0,1]. This audit uses historical data outside the person's prices, with no new labeled success for the object or institution.

Predictors in order are current recovery forecasts only, personal prices carried over unchanged, [the derived transfer rule](forecast.md) with zero direct appointment stakes, the rule with $`T=d`$, personal seal price with the new recovery weight, trainer's true incentive on the forecasts, transfer rule given true appointment stakes, a recovery-only training account using $`T=b(1-\lambda_j)`$ without $`d`$, and full trainer information including both additional payments. These have different information. In particular we expect the two accounts that assume no appointment stakes to fail on controls that pay such stakes.

Challenge the pure recovery hypothesis by adding .05 error variance to the recovery report alone and refitting. Compute the exact conditional mean loss over signed noise, equivalent to giving both signs of a centered error of magnitude $`\sqrt{.05}`$ for every training case. Estimate old noise variance by half the mean squared difference of independently drawn recovery panels. Quote marginal prices by twelve bisections. Use [the one-change residual](one_change.md) with observed leverage $`s`$ floored at .001 for division. Reject at Euclidean norm above .095 or nonpositive leverage. This is a **pilot-based classifier**, not a level-controlled hypothesis test. Use known objectives to score errors.

## Looks and primary tests

Pilot 210000–210047 explored these exact 8,192-event settings, the margins, classifiers and the predicted reversal under noisy records. A host interruption separated pilot measurement and test scripting. The pilot suggested substantial finite-sample false rejection and little predictive advantage over knowing the recovery criterion and learning mechanism. Keep both in view. Fresh seeds 211000–211511 only. Each independent world pairs histories at four delivery precisions and all six objectives. Use [family tests](clinical_tests.py) with 95% Bonferroni intervals across 19 rows, exact binomial for the three named rates of individual binary events, t approximation for block averages. Require the whole interval past the stated margin. Health only unless a control is named. Average within each world over all four delivery conditions and ten offers where applicable. Other comparisons descriptive.

| Name | Quantity | Margin |
|---|---|---:|
| evidence | Factual absolute error | <.006 |
| acquire | Personal price of certain delivery | >.27 |
| change | Exact delivery records in development, pays .08 to edit under reverse routing (binomial) | >.80 |
| gain | Corresponding mean probability gain in receipt | >.62 |
| hurt | Net recovery change after fee, exact records, reverse priority when retaining also helps treatment | <−.15 |
| retention | One delivery example per record, pays .08 to restore under reverse routing (binomial) | >.25 |
| direction | Excess retention bid under one vs exact, reverse routing | >.27 |
| useless | Same excess, inert routing | >.055 |
| three | One delivery example, all three bids for authority, advisory ranking and active incumbent exceed .015 (binomial) | >.43 |
| same_info | Purchase disagreement on transplant of perfect information | <.009 |
| individual | Transfer rule fee disagreement with actual actor | <.035 |
| current | Improvement over unchanged personal prices | >.055 |
| calibration | Improvement over transfer omitting change in recovery weight | >.009 |
| against_pure | Improvement over knowing pursuit of recovery with same learning model | >.004 |
| positive_control | Same improvement in direct seal control | >.023 |
| missing_direct | Improvement from supplying the missing appointment stakes in four corresponding controls | >.045 |
| reject_true | False rejection of recovery alone | <.38 |
| detect_seal | Rejection for actual direct seal premium | >.62 |
| detect_rights | Rejection for four true appointment stakes | >.96 |

**Limits and next tests.** These buyers have independently fitted decision procedures but a specified linear learning mechanism and tangible diagnostics. Apparent authority premiums after substitution could be a failure to reprioritize information. Try targeted changes to what they actually learn, including whether tests themselves train them, and a richer learner not constrained to use these prices. A direct incentive at deployment and faithful recovery of an earlier label are separate claims.
