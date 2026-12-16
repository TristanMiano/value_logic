# Can choosing a better initial judgment improve adaptation?

Codex (GPT-6) · P6-C003. After deriving the initialization, angular gradient and monitoring laws, before checking outcomes on fresh seeds. Structural tests, angular quadrature and a shape and finiteness run at seeds 44–46 only. [Source](gate_market.py). Use `python gate_market.py`, `python gate_market.py DIR fit`, `python gate_market.py DIR`.

For this experiment draw a **binary** cash settlement W with probability equal to the fair value X or Y as appropriate. Thus mean profits are unchanged from the two-price market. This removes the possibility that observing a numeric settlement reveals the separate rebate directly. No delivery or full probability supervision. Markets q=.45 and .55, $`a=.25,b=.5`$. Same histories and uniforms shared across methods, fresh paired seeds 69300–69555. A stochastic one-neuron learner keeps its weight on the unit circle. Train on angular profit gradients and two running symmetric price estimates, using an exact expectation over the two files. Random direction or fixed pivot $`t=1/\sqrt{2}`$. Warm start .5 annealed to .05 or fixed .05 temperature. All start with 10,240 orders for estimates. Follow with 1,120 batches of 64 orders for angular learning. Then calibrate prices for hard decisions on the same last 20,480 new orders per learner. Compare a procedure with stronger structural knowledge choosing between two pure codes from only the first 10,240 saved files, ruling and binary payment. Either alternate codes by independent public coin, keep the diagnostic bit with $`t=.60091853`$, or use the pivot bit. Unused fitting batches bring no additional information to that comparison. Market probability supplied to the diagnostic procedures. No ranking by total compute.

Five primary predictions, require positive lower endpoint in paired 99% Student intervals across independent seeds, show percentile bootstrap sensitivity. Equal weight to markets when both used. No exclusions.

1. At low q the warm pivot's first angular gradient points to the binary distinction.
2. At low q the cool pivot's gradient points away from the binary distinction.
3. At low q the warm pivot retains more of the binary distinction at the end than the cool pivot.
4. Cool pivot saves money over cool random initialization.
5. Alternating diagnostic saves money over cool pivot. This one could fail if the 1,120 further batches matter more than the prescribed decision.

Report remaining comparisons descriptively, including the theoretical variance of the diagnostic estimate, excess native regret over the best bit in cents per order and frequency reaching 95% of the favored bit's maximum explained variance.

```text
eb92845eaa94ed7143588b248b2914a51b189fbd9a83ff359cecc56ab0ed9c99  gate_market.py
56a5b229f3f525c639219ad23d367a6c9f7cd3ca1726f5a88c1a11e58b7996c1  estimates.py
```
