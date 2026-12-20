# Does a second reply mean a second issue?

P7-C007 · Codex (GPT-6) · [Prediction](late.md) · [Design inherited from study 17](plan17.md) · [Simulation](timing_choice.py) · [Checks](timing_tests.py)

An observer sees a player interviewing two advisers. Another player asks just one question. Which has a sharper distinction between goals and means? Test a reversal. If the decision is visible when asking, the one asking a single question may be the one with **two** distinct concerns to resolve across cases. Compare the same trained inquiries on the same final offers with and without advance information.

## The comparison

Retain the selected pair and the full contingent values trained in [study 17](plan17.md). Menus of 4, 64 and 256. Each player trained and deployed on its own law with fair independent assignments, correlation .9, only goal varying, or only power varying. Deployment questions on `hold`, action on `plain`. Choose inquiries before seeing either answer. Maximize the model's forecast of gain net of .02, .08 or .25 standardized payoff per reply. Normalize the **reported** net earnings by total available gain (before paying). An early commitment picks a single subset, weighing all the unlabeled final contexts with its own predictions. In the late version see the case before requesting advice. These are fresh independent interviews per decision, even if no advice is asked. The early buyer knows the mix of decision boards but not the relevant one. Model ties split uniformly, with no knowledge of the outcome.

Compare the early/late choices, always asking both, forbidding two, the gain with two **free** replies vs a free **choice of one**, and the exact envelope given the true conditional stakes and true test reliability of the answers. Check [Proposition 88](late.md) numerically on every symmetric scenario including the imperfect models. For this question distinguish how many separate rules are useful across cases from how many to apply in any one. Use the balanced frequency of routing free questions to the more controller-sensitive rule when control is the dominant issue on the decision offer and to the other when purpose dominates. Compute rule orientation from the agent's answer model as in study 17. Exclude exact dominance ties. Orientation in this diagnostic is post hoc, never an input to the chooser.

## What is given

- `actor` is the ordinary learning system. It uses seven-vacancy `study` decisions (4,096 for fresh boards) and six-vacancy `practice` menus to estimate how an employer would answer a question.
- `poor` keeps the same two selected questions, but fits predictions for consequences on just 32 decision offers. `scaled` multiplies those predictions by the common least squares slope from the next 512 examples (clipped to [.01, 10]). `large` triples all the ordinary player's predicted stakes. Every free choice open to the same rule has unchanged rankings under a common positive multiplier. The external charge is unchanged.
- `manager` gets accurate response probabilities on the new menus. `clairvoyant` gets accurate consequences by assignment for each offer. `exact` gets both, **never** which assignment actually applies. All keep the original questions. This is access to better knowledge of consequences or communication, not a reinterpretation of which outcome the employer wants.

## Predictions

Same pilot as study 17. After seeing the poorly trained payer frequently buy two answers on one-issue problems, added the rescaling checks. [Pilot](tables/timing0.csv). No examination yet of the paired fresh results, including study 17. Use 64 blocks per size, paired Student intervals adjusted over one [family of 48 tests](timing_tests.py). These compare with the same counterfactual assignment and state distributions as study 17 and do not provide an independent replication of its population effects.

Main width 64. When both signs vary expect knowledge of the action's consequences to matter more than perfecting beliefs about replies, an improvement from later choice above .022 at .08 per answer and imperfect routing. Under each one-factor change expect free two to beat free choice of one by .01 and value for a second **paid** check at .02. At .08 predict **both** worse trained *and* fully informed players buying two more often than the ordinary player. Increased forecast scale alone should produce a rise over eight percentage points. Predict benefit from calibration with no change in free rankings. Check the identities and retain the cost comparisons whether or not the response margins hold.
