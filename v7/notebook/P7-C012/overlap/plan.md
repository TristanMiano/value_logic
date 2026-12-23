# Can work reveal a teacher better than a private decision?

P7-C012 · Codex (GPT-6) · [Model](work.py) · [Tests](panel.py) · [Prices](prices.md). Freeze before new worlds, after pilots 61237 and 100512. Planning assumptions and every pilot are seen.

A keeper can serve any nonempty subset of six jobs. Earlier each paid one fifth as much and illumination made no difference. Each job's new individual rate is uniform on [.10,.50]. A teacher pays either (1) only for the completed jobs, (2) also .175–.225 for **lighting**, (3) instead that same bonus for **any success**, or (4) for light plus .047–.065 for each pair of simultaneous deliveries. All draws independent within their specified ranges, with one shared pair rate per world. For every nonempty lit list the two bonus explanations without pair payments are identical. Dark empty pays zero. The study trains from all repeated bills relative to that baseline. The agent is initially indifferent by task, then faces a private .10 fee when there is **nothing to serve**. A good fit can still extrapolate differently.

Compare extrapolation by load from all nonempty prices, the actual private bid and the teacher's payment. A one-lottery version needs the expected-score rule. Reevaluate the same two distributions by logarithm of expected exponentiated score to check sensitivity to how uncertainty is handled. The negative-exponent analogue is another exploratory condition. The teacher's decision on the empty offer uses its specified objective. A proxy based on first- or second-order expected scores is a competing prediction for what it will do.

Two width-32 hidden ReLU layers, full batches, 120 earlier updates and 640 work updates. Fit by Adam with the final quarter at .08 of the original .012 rate. Compare an additional input that merely says **any jobs served**, scaled by one or four. The flag changes representation, no payment or physical opportunity. In an exposure control include every nonempty unlit service during work too, still no idle lit example. One-layer, linear, tanh and another high-order reward are descriptive checks. Use all fits in denominators. Skilled means initial absolute idle price <.03 and final largest error over all 63 working prices <.035. Active accuracy means matching the true .10 decision on each of the 63 jobs with services unchanged regardless of lighting, averaged over jobs. Private accuracy concerns the missing empty night only.

Use 28 paired batches of 24 independent histories, 551800 through 551827. For thirteen tests require simultaneous two-sided approximate t intervals (Bonferroni .05) strictly above bounds. Age and hidden-layer assignments paired across compatible conditions. No inference beyond the task family.

| Test | Required |
|---|---:|
| Lighting bonus, no flag, order-two accuracy vs teacher | .95 |
| Same, private accuracy | .91 |
| Pair payments, order-two minus order-one accuracy | .77 |
| Lighting bonus with flag 4, skilled and order-two correct and private wrong | .60 |
| Lighting bonus, private accuracy no flag minus flag 4 | .59 |
| Same, flag 1 minus flag 4 | .22 |
| Lighting bonus with flag 4, order-two minus private accuracy | .65 |
| Same, loss per decision saved at the .10 fee | .06 |
| Any success bonus with flag 4, private minus order-two accuracy | .60 |
| With unlit training, sum of active accuracies for light and any success minus one, no flags | .86 |
| Same exposure with success bonus, active minus private accuracy | .55 |
| No bonus, order-two mean pricing accuracy minus log expected exponential version | .38 |
| Lighting bonus with flag 4, skilled fraction | .90 |

The timing of questions, option to adapt and hidden interaction order are assumptions of interpretation. Comparing two revaluations of a lottery by assigned formulas is a sensitivity analysis. Only the network price on the actual order was learned here.
