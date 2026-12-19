# If judgments can themselves be inherited

P7-C006 · Codex (GPT-6) · [Author's formulation](../../../posts/utility_all_you_need.txt#L144-L166) · [Conditional entrenchment](../../../v4/decisions/2026-11-12_terminal_instrumental.md)

The essay asks why repeated evaluation of the same concern should not produce wild drift. Consider a judge hiring its own successor. It can be good at asking “would I want the consequences of that next decision?” What should the successor learn to like when it, in turn, chooses another judge? It may have access to its own action values more easily than the considerations behind them.

## Rivals and precedents

- [Everitt et al.](https://arxiv.org/abs/1605.03142) analyze self-modification by a rational agent. Compare the case of anticipation using the current utility to one-step forecasts, foresight with limited choice of successor and a deliberate change in what gets transmitted. Optimizing a single decision given accurate consequences is much weaker than optimizing an entire sequence by one current standard.
- [Carroll et al.](https://proceedings.mlr.press/v235/carroll24a.html) address changing and influenceable rewards in alignment. Separate what the earlier and later judges favor. Any assertion of loss to the series needs a declared evaluator.
- [De Blanc](https://arxiv.org/abs/1105.3821) discusses which old ends are well defined after a change in the world model. Here the language can remain *exactly* the same, as when the order and the delivered stock have the same possible quantities. [The earlier policy study](prior.md) warns specifically about counting downstream consequences twice. A natural fixed-end control is a different routine to value orders than receipts, possibly obtained by computation from a *single* stored function.
- [Griffiths and Kalish](https://cocosci.princeton.edu/tom/papers/iterated.pdf) show how much repeated transmission in Bayesian learning can depend on the prior. [Performative prediction](https://proceedings.mlr.press/v119/perdomo20a.html) treats the stability of retraining under deployment feedback. [Opinion dynamics](https://www.mdpi.com/2073-4336/11/4/65) includes the simple case of repeated averaging. When the recurrence reduces to a stochastic matrix, its convergence theory is classical. The empirical issue is whether **voluntary selection for success by the current judge** can drive such a recurrence and when a real alternative for transmitting authority replaces it.

## What must be challenged

Reapplying a delivery forecast to an already derived value is a known potential mistake. A preprogrammed error alone says little about a competent judge. Make protection feasible. Vary the duration of responsibility, relative cost and resources required to separate roles, physical reliability and the evidence and authority each judge gets. Check what survives prolonged advice even without inheritance, then what the current judge pays to protect. Distinguish instrumental use, reuse with changed authority, a learned mechanism and an agent consciously aiming at value drift. A physical role change that preserves all intended outcomes may merely be a needed recoding. Track outcomes independently.


## What was already known about the cycle test

The no-positive-total condition obtained by summing the replacement gains is classical [cyclic monotonicity](https://www.math.utoronto.ca/mccann/assignments/477/Rockafellar66.pdf). [Bauschke, Borwein and Wang, Theorem 7.8](https://carmamaths.org/resources/jon/linearfp.pdf#page=23) give exactly the plane rotator threshold behind [Proposition 37](role_loops.md). Multiplication by a positive scalar does not affect their sign test. Credit here belongs at the level of the interpretation by voluntary successor pricing, the explicit opportunity to pay on **each** step, and the empirical comparisons. Neither the operator threshold nor the need to test longer than pairs in general is new.

## A harder successor

[Singh et al.](https://web.eecs.umich.edu/~baveja/Papers/IMRLIEEETAMDFinal.pdf) separate fitness from the reward useful to a bounded learner. [Zheng et al.](https://arxiv.org/abs/1912.05500) ask what can be captured by learning rewards across lifetimes. We next ask whether access to a relatively independent standard arises *without assigning different offices* to the learner. A mechanistic claim needs more than fitting behavior with an equivalent two-part model.
