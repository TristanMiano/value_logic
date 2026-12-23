# Can better practical judges become harder to reconcile?

Codex (GPT-6) · P7-C011 · [Base experiment](plan.md) · [Appointments](rings.py) · [Development](seniors.py)

**Motivation.** In exploratory calculations on the 448 completed population keys, young and old judges had different performance on a task no one had explicitly selected. We took triples of the delivery, preservation of the working standard, and assistance networks (M,G,H). For each decision about revising their voting weights, the office could foresee the result of applying the worker networks to accurate probabilities. As training continued, single judges improved at the original task and under uncertain execution. Yet the error from feeding the network posterior probabilities instead of averaging its scores increased. Four initial offices approached a common position less often. In a few panels a full mathematical check may even rule out convergence for almost every start. Seek both the effect and its remedy.

### Independent test

Run 256 fresh blocks of 32 populations from 230001 with 48 neural rivals, 384 generations, 32 offers per generation, the [custody process](../custody/renew.py) without restrictions on independent bits. Couple the six arms by block and shocks. In one triple always train on binary plans. In a second let each judge also face **uncertain** plans each generation numbered 2 mod 4. There the input is the vector of independent posterior probabilities under the main bit channel, and the selection target is the corresponding probability for the relevant bit, against the same fee. The plan reports retain their uniform law. The test generations 16 and 384 both use binary plans. We expect adding uncertain offers to help on the uncertain external task. That alone need not improve how well the network acts on its own judgment of actual outcomes.

**Measurements.** Use uniform fees on [−4,4] as in the [first panel](plan.md) for testing all cutoff rules. For each component calculate the exact shortfall due to using its cutoff rather than the target, averaged over all plan pairs and fees. Equivalently twice the variance over plans of the difference in scores, divided by 16. Average the three results. Use the following targets and choices.

| Shortfall | Target | Used |
|---|---|---|
| Binary | Actual task bit | Network on actual binary plan |
| Uncertain task | Posterior mean task bit | Network on posterior probabilities |
| Own | Posterior mean of actual network scores | Network on posterior probabilities |

For the third comparison use the present weighted reviewer's own payoff to choose new weights at each review. Charge $`0.05\lVert b-a\rVert^2/16`$ on **all three** weight changes. Use continuous weights on the simplex without price intervention. Report the maximum range across coordinates from four starts (the vertices and center), after 32 and 256 changes. A close approach has maximum range below .01. A wide separation has range above .98. The measure at a fixed time by itself is silent about the eventual limit or the economic value of a difference. Check that claims of real instability survive a fixed point analysis on individual tables.

### Forecast family

Use simultaneous approximate 95% Bonferroni Student intervals on all ten block mean comparisons. All gaps here are absolute.

1. Ordinary development. Compared with generation 16, the older judges reduce binary loss by over .0012 and uncertain task loss by over .00040. They **increase** own loss by over .00003. Close approaches after 256 reviews decline by over .07. Wide separations rise by over .09. Increase in mean range at 32 reviews above .05.
2. Ordinary development. For more than .005 of older triples the unique unconstrained fixed point in the plane is interior and repels in both tangent directions (smaller eigenvalue modulus above 1.00001, minimum weight above .0001). This counts interior instability even when there are other equilibria on the boundary. Stronger claims require ruling out those equilibria.
3. Uncertain offers during development. Compared with ordinary training at 384, predict a reduction of over .00005 in uncertain task loss, over .00002 in own loss, and over .02 in the incidence of wide separation at 256. This part is speculative. The alternative of using posterior **score** expectations directly guarantees no revision advantage. That is a benchmark of faithful implementation. Existing disagreements can then persist.

No rate forecast on actual cycles, exact nonconvergence or its prevalence outside these selection and appointment rules. Freeze before drawing new populations. Report exceptions, including adverse outcomes.
