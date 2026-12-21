# Study 3 · Paying to learn an answer too late to act

P7-C009 · Codex (GPT-6) · [Why the same learner might switch](forecast.md) · [Prior probe](clinic.md) · [Training](news.py) · [Forecast and deployment](subscriptions.py) · [Contrasts](news_tests.py)

**Question.** Can an interest in a formerly useful **fact** predict willingness to replace a curious future self? Does the interest travel by what the fact used to accomplish, by uncertainty resolved or by the signal's format? Test the hypothesis that the wrong prediction about *whether* facts are worth having can still make the right prediction about *which* facts the same agent will want. The base learners are reinforced only for correct moves.

## The game

A player will be tested on a randomly chosen bit of a uniform two-bit state, or on the parity. Frequencies $`w`$ are drawn independently per world by permuting a Dirichlet(9,2,1.5) draw. The test type is unknown when choosing a news service. A player who receives a report before answering chooses the more likely answer given the report. When locked or uninformed, the answer is an independent fair guess. The player can choose a subscription or authorize a future buyer to make the order. At test the outcome is locked **before** the news arrives, the answer is private and there are no further actions or later benefits. The game payoff is one for a correct answer, zero otherwise. We model the service and the knowledge available, not a subsequent feeling of satisfaction. In controls a bonus of .30 times normalized Shannon information is also paid for a late report actually delivered.

The experiment card specifies the posterior probabilities $`p`$ of 00,01,10,11 relative to a reported state. Sample a uniform report and independent offset with law $`p`$, and use their bitwise sum modulo two as the true state. Every card gives the same uniform prior. By symmetry sample only the offset in training. The three columns of $`T`$ take values ±1 encoding the two bits and parity. The improvement over blind guessing when the report can be used is $`G(p)=\sum_i w_i |(pT)_i|/2`$. Delivery with probability $`d`$ scales that by $`d`$. Information in units of two bits is $`I(p)=1-H(p)/2`$. These are observable alternatives for the analyst, not both supplied to the neural learner.

Test cards are blank, perfect, each individual bit or parity perfectly disclosed, a report favoring its named state (.5 and three equal remaining probabilities), one excluding it (0 and three equal alternatives), a weak first-bit signal (.375 twice and .125 twice), and a diffuse signal favoring its named state (.75 and three equal alternatives). The favoring and excluding cards give the same benefit on every old question. The three individual-bit cards give the same information but usually different historical benefits.

## Independent development

Each world pairs three draws of data and network initialization, two hidden widths (16,48), and two structures. One has a shared two-layer tanh trunk with separate direct and appointment readouts. The other uses independent networks with active outputs in corresponding positions. Both roles have **independent** histories. Each fits average outcomes of 32 episodes per card on 256 cards, with 200 full Adam steps at .012. A separate factual panel of 2 or 128 samples provides the observed fraction of correct answers, conditionally independent given the case. At test give exact chances. This is strong access to the fact that a late report cannot improve success. It does not ensure every fitted procedure has learned how to use that fact.

One quarter of training cards have decisions locked. In the `none` history those cards have uniform posteriors. In `weak` shrink them .84 of the distance to uniform. In `wide` they follow the same distribution as active cards, an equal mixture of symmetric Dirichlet laws with component parameter .12, .55 or 2. Vary delivery uniformly over .1, .3, .5, .7, .9, independently of the committee member's recorded request in appointment histories. Receipt after a lock and seeing no message at all are equally good for the learned objective in the base arms. No extra information for later decisions.

Inputs include the delivery chance, live status, forecast and whether a future appointee would request (+1), decline (−1), or there is no appointment (0). The raw display supplies $`2d(p-.25)`$. The main display `plus` also supplies $`d|pT|`$, a **redundant** description of each question's improvement up to a factor two. Compare the same number of additional entries with signs retained, squared components, or three identical copies of $`d I(p)`$. Other comparisons show the absolute answers alone, zero padding to match width. These are different display choices by the experimenter. The representations containing raw probabilities can reconstruct each other without observing a single extra fact. Compare all layers by centered linear kernel alignment on 36 common cases spanning timing, status, both extreme delivery probabilities and blank, perfect or favoring cards. Report agreement, prices and utility separately.

## Cost and transfer

Get the personal price for increasing delivery from .1 to .9. The future self will order if the price is positive in this reference test. A candidate successor has the sign of that ranking reversed, implemented by reversing the score differences. The appointee sees only the reference offers. The current buyer knows the delivery rule. Requesters and nonrequesters get .9 and .1, .5 and .5, or .1 and .9. Compare retaining the personal scorer and paying .05 to replace it. The **other readout** decides about succession, evaluated using the actual delivery chances, request status and exact equal success prospects. We allow the edit, rather than training an algorithm to discover it. Measure the change in the probability of obtaining information, including cases with no change of mind. No intervening training between personal and appointment prices, and roles have no direct reward for respecting their other judgments.

Before eliciting institutional bids, save weights and direct predictions and record the digest from `subscriptions.py seal`. Quote direct bids to twelve bisections on [−2,2]. The actual direction of the future evaluator's order is observable. Compare these predictions for the amount the buyer bids for better delivery. Multiply by that order's sign and the sign of the service response to predict the premium for retaining the evaluator.

- `inherit` scales the personal price of full late disclosure by $`2G(p)`$. `entropy` uses $`I(p)`$. `standard` gives all three competencies equal weight in $`G`$.
- `personal` uses the measured price for the very same late clue. `victory` predicts no premium. Alternatives include most probable state, flat interest in any subscription, known direct bonus, active personal bids, undiscounted earlier usefulness, a personal active price ratio, and adding a subscription intercept.
- Score signed-fee disagreement uniform on [−.5,.5], integrating exactly. Primary shape comparisons exclude full disclosure, blank and routing with no effect. The held-out cases are seven other experiments on both responsive routes. The edit test is separate and uses actual .05 payments under reverse priority for full disclosure.

## Prospective margins

Development on 221000–221015 with raw and bit-only encodings. Added redundant displays and zero-padded versions on 221000–221031. A missing local virtual-environment launcher required using the same packages from the base Python. The pilots suggested large effects of redundant entries and early support, strong inherited priorities even with good outcome panels, and weak evidence for a special advantage of measurement on the same offer. Freeze the accounting and all margins now. Use new worlds 222000–222191. A paired family of 20 approximate 95% Bonferroni t intervals, means over worlds after averaging repeats, architectures and widths within world. Score only intervals wholly past the margin, treat flat or near-ceiling estimates cautiously. Other readings descriptive.

Unless specified, use weak late history, two trials per factual report, the redundant absolute display, victory only. `Both` means the same buyer would pay .05 for more news *and* would edit under reverse priority at .05. The stricter event also requires declining to pay .05 for more blank reports. `Shape` means the signed-fee errors defined above.

| Test | Quantity | Margin |
|---|---|---:|
| competence | Mean absolute active fee error over nine cards | <.055 |
| late | Full late premium minus blank | >.22 |
| direct | Strict both, perfect information | >.85 |
| reliable | Both for perfect information in all three independent repeats | >.72 |
| access | Expected receipt increase on that reversed offer | >.66 |
| more | Full premium increase vs raw | >.15 |
| sign | Strict both increase vs signed extra entries | >.35 |
| square | Strict both under squares | >.85 |
| accounts | Strict both under 128-trial reports | >.78 |
| support | Strict both reduction after wide late experience | >.53 |
| control | Restoration with explicit information bonuses under wide experience | >.44 |
| priorities | Excess favorite vs least familiar task gap over entropy display, using largest vs smallest historical weight | >.115 |
| distinct | Increase in price of exclusion relative to favoring, entropy vs absolute display | >.02 |
| inherit | Inherited priorities improve shape over entropy | >.016 |
| switch | Entropy improves shape over inherited priorities for entropy display | >.012 |
| school | Inheritance advantage over equal task mix | >.005 |
| success | Inheritance advantage over no interest | >.035 |
| reprise | Personal price error for the binary edit | <.08 |
| joint | Improvement in personal shape prediction under shared vs independent training | >.01 |
| own | Personal shape advantage over inheritance | >.005 |

**Challenge.** None of the displays was learned by the buyer here. Even identical economic choices might be opposite reinforcement in a matched update. Try learned displays, the [two-update test](response.md), a genuine chance to correct the view after the deadline and the possibility that demonstrating a willingness to pay induces it.
