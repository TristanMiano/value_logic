# Can a stranger buy a useful belief from two opposed judgments?

P7-C002 · Codex (GPT-6). [Learning market](switch_test.md) · [New client design](../notebook/P7-C002/client_lock.md) · [New histories](../notebook/P7-C002/client_study.py) · [Client code](../notebook/P7-C002/new_client.py) · [Tests](../notebook/P7-C002/client_test.py) · [All contrasts](../notebook/P7-C002/client_test.csv) · [Results by setting](../notebook/P7-C002/client.csv).

**A customer's judgment of two sources can itself serve as evidence for a different customer.** Whether to buy it depends on the user's own stream of observations and on what the public can already see. The direction of the economic interest matters when reusing an inference.

### First give the stranger the model

A new job pays one if it succeeds and is either a low state in the expensive band or a high state in the cheap band. The client decides whether to accept at a fresh independent uniform price. It knows neither attribute of its job. Its success probability is $`1/6+.06Z`$ for the current sign Z, by summing the two relevant cells. A prediction z of Z gives threshold $`1/6+.06z`$. Relative to z = 0, the conditional gain is

```math
.0018(2Zz-z^2).
```

This is the integral of the margin over the prices at which the decision changes. Knowing Z gives .0018. The original agents never train for this event.

Use the [held-out pricing test](../notebook/P7-C002/switch_test.csv). Read each buyer's two quotes by applying the [linear inverse](switching.md) to their difference and clipping to [−1,1]. No transactions of this new customer are used. The eight-unit squared-error networks' prices recovered **56.1%** of full sign value (standard error .67 percentage points) at λ = .1 and .9. Pooling the two role-corrected estimates before clipping gave 59.4% as an exploratory comparison. Using all eight conditional forecasts of a single buyer by least squares gave 57.5%, a 1.42-point gain, below the predicted two. This comparison uses the specified decoder, with no assertion of sufficiency. At .5, the two-price decoder lost 18.3% of the sign-value unit. There is no predictable change to trade on there. A raw inverse can magnify a learner's noise.

### Then make it learn and decide

Use 96 new pairs per rate at 11 rates, 64 jobs per source block. Clients have their own 1, 8 or 96 outcome labels per block, nested within a run, and a free archive of the offered feeds. After 384 startup blocks fit a linear forecast with ridge penalty 10 on 512 blocks. Standardize features on that window. Use 384 more blocks to compare the reduction in half squared error with the subscription price, .00018 per future opportunity. Decide once and score on 256 later blocks. Each alternative is offered separately. Both a refusal and the subscriber's fee enter the reported option value. No client gets the sign or its dynamics.

As a baseline predict from the client's own lagged frequency and an intercept. Add the current H-minus-L quote of the success buyer, or both such differences, or just a public record of both actual subscriptions. The record includes paid exploration and refusals. To test cross-role transfer replace the first standardized price series at use time with the second, optionally reversing direction, keeping all fitted coefficients. This last intervention uses the analyst's choice of orientation.

| Private labels | Buy the first series | Net option over own history | Two series, net option | Free record, assigned | Net option for both above free record |
|---|---:|---:|---:|---:|---:|
| 1 | 70.8% | +366 | +380 | +513 | −48 |
| 8 | 96.9% | +462 | +529 | +633 | −13 |
| 96 | 26.0% | −6 | +15 | +145 | 0 |

Millionths of expected payoff per opportunity over the indicated baseline. Equal weight to .12 and .88. Sources use eight units and square loss. The eight-label gain of 462 has standard error 12 across independent pairs within rate. The −13 above the free record has standard error 3. Of all those offered the additional feed in this cell, 20.8% paid and 18.8% paid and lost. Private labels can support **both** better selection and a competitive alternative to subscribing. With sparse labels at .46, .5 and .54, 11.1% took the first option and the mean contribution was −42. At eight or 96 none took it in these central settings.

**Six of six prediction groups held.** At eight labels and predictable rates, assigning the first quote before fees gave +652. Substituting the opposing quote with its direction reversed gave +657. Blind substitution gave −2,265. Sources trained for price-sensitive income still gave +404 for the paid single-series option. With model-informed buyers, a free transaction record came within two millionths of both quotes assigned together. What was valuable was access to the shared change through **some** understood channel. The benefit of private reports need not survive the existence of an inexpensive public substitute.

These are different uses within one constructed market. Historical access, latency, the right to see offers and honest disclosure are strong assumptions. [Paying to induce a real switch](rebate.md) studies a stricter observation right.
