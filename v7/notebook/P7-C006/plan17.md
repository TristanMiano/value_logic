# Can the judge find the missing veto?

P7-C006 · Codex (GPT-6) · [Reason for the intervention](minority.md) · [Training](minority_fit.py) · [Predictions](minority_score.py)

The free unanimity verdict of [plan 13](plan13.md) can be predicted with no information on B. Challenge the learned decomposition with consequential prices, unobserved minorities and a specialist for whom the new question was the original task. Use **fresh** training and actual new profiles.

From a synthetic wide panel in [plan 13](plan13.md), rotate all three clients by one common random angle and add the same random tilt up to .065 per unit moved. This preserves their mutual triangle. The positive-span condition for free cycles is no longer guaranteed. Draw the center of the two minorities displaced by .07–.14 from the mean of the three core judgments and draw a spread .145–.265 at an independent angle. Four matched histories, each with two independent datasets and neural initializations:

- Just the original three clients.
- Eleven as in [Proposition 26](minority.md), both added clients at the center.
- Eleven with the two new judgments on opposite sides of their center.
- Same, rotating the direction of their disagreement by a right angle, rescaling its range to the original spread. The two last panels have **identical** population median and mean as functions of every transfer.

Each example uses a uniform direction in the plane, normalized to unit moved mass and one uniform anonymous client's true gain. Compare 4,096 and 65,536 reports, nested. Inputs describe changes only. Train four students on each collection.

- Width 20 twice, ReLU, 1,800 Adam updates with batches of 128, absolute error. Impose oddness on its answers by antisymmetrizing at test time. Reconstruct the three core judgments from the same 96 orientations as before.
- Same architecture and optimization, no oddness, .04 quantile loss. The population optimum for every direction is the minimum. This is a purpose-built competitor with direct access to the individual reports in training.
- Ordinary least squares for mean gain and, separately, mean squared gain. Fit on the two independent coordinates and their three quadratic monomials respectively. These are independent jobs in the sense of objectives, with shared observations and known linearity. The reconstruction procedure sees only their fitted coefficients, equivalent to exact answers to a few directional queries.

Apply the moment formula to fitted answers. Approximate the spread matrix by the leading eigenpair with its eigenvalue clipped at zero from below. On the 384 directions from [plan 13](plan13.md) measure **disagreement about whether the offer is acceptable to everyone** integrating a uniform signed price on ±.32 per unit mass. Include a refusal baseline, the best constant quote even with knowledge of the distribution of true test prices, mean, original bid, estimated core minimum, that plus one point at the estimated center, the full reconstruction, and the direct network. Diagnose with exact core access. Report the proportion of trials recovering both extra clients' prices within .05 across *all* unit transfers after matching. Also let one dissent pass. With triples for each core client the new threshold is the smaller of the core minimum and the higher extra value. Include simply using the core minimum for this task. The three-client arm calls for the original median instead. Any eleven-client calculations on that arm are deliberate misspecification stress tests and do not estimate real extra clients.

Score at 200, 700 and 1,800 updates. For the two spread panels the quantity `fixed` is half the error between their true decisions. This lower bounds any **shared** answer's average error by the triangle inequality, including any forecast from the exact population mean and median alone. A *fitted* network can have different errors in these worlds. It need not obey this bound. We report its discrepancies and never infer identical learned networks.

After eight pilot blocks starting at 530, freeze 128 new profiles 84000–84127, batch 4. Average repetitions and the two orientations within a block. Same paired approximate 95% simultaneous Student limits over the 21 predictions in `minority_score.score`. The row `capacity` varies history size, keeping model width fixed. The third objective could recover vetoes and still lose to a specialist, could amplify noise unnecessarily, or could forecast a changed quorum that a simpler method already handles.
