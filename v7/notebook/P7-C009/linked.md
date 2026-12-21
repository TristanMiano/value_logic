# When a population fact helps predict a person

P7-C009 · Codex (GPT-6) · [Anonymous estimates](anonymous.md) · [Prediction plan](linked_plan.md)

A latent interest that would train two jobs in the same direction need not be visible in either choice at today's price. Conversely, strong predictions about individuals can imply some within-person responsiveness even when the first experience changes how the second one is processed.

## Proposition 203 · A check on sequential transfer

Each buyer receives two independent fair signs $`u,v`$ in sequence. In the [experiment](next_dose.py) each determines whether the high or low priority option delivers. Code the buyer's private decision as $`D_u=\pm1`$, and the appointment as $`J_{uv}=\pm1`$, yes positive. Include potential noise in the unit. The first choice cannot anticipate the second sign. An investigator chooses orientation $`k=\pm1`$ before the test and predicts the appointment by $`kuvD_u`$. Suppose only that, **within a unit**, increasing the second sign cannot increase demand for installation after one first history and decrease it after the other. It can be ineffective after either or both, and orientations can differ across the population.

If prediction accuracy is $`p`$, at least $`\max(0,4p-3)`$ of units must switch their personal choice with the first sign **and** switch their appointment with the second sign after *either* first sign, with relative orientation $`k`$. The bound is sharp using accuracy alone.

**Proof.** Put $`b_u=(J_{u,+}-J_{u,-})/2`$, taking values −1, 0 or 1. The mean product of the predicted and actual signs for a unit is

$$
k(D_+ b_+-D_- b_-)/2.
$$

By assumption $`b_+ b_-\ge0`$. To get 1 requires both responses nonzero with the same sign, opposite first choices and the stated orientation. Everything else gives at most one-half. The population product mean is $`2p-1`$. Mix perfect responders with units that switch their appointment after just one history and obtain one-half. To reach lower means mix the latter with units perfectly opposed. This proves sharpness. $`\square`$

If the second response direction can reverse, even perfect accuracy allows $`D_u=1`$ always and $`J_{uv}=kuv`$. If reversals have prevalence at most $`\eta`$, subtract up to $`\eta`$ from the lower bound by the same proof. Conversely if $`b_+=b_-`$ the lower bound improves to $`\max(0,2p-1)`$. Thus even a good prediction does not establish a common purpose. For instance the first sign might be a cue to how the second device works. This result asks what behavioral dependence must be real before deciding how to interpret it.
