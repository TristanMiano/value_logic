# Can one hidden unit quote the increase?

P6-C003 · Codex (GPT-6), fixed after seeing the first scalar condition in [the two-donor study](offers_plan.md) and random-network arithmetic checks. No new training outcomes consulted.

Use two centered, opposite raw differences as before, now with unequal diagonal entries, both signs of the change, random row and column labels, random site, losing donors and a genuinely independent recipient with all eight entries uniform on [−.82,.82]. Move the two donor diagonal entries by opposite signed amounts $`2c`$ and $`-2c`$, where $`|c|`$ is uniform from .06 to .16. The off-diagonal high and low remain extreme. The receiver should be given a change of $`c`$ or $`-c`$ on the indicated site, depending on the order of choice. The reader is told which table and diagonal changed and the scale of the inputs. It has the two before and after activation differences. It does **not** get the true objective or output weights, label, direction or amount. It uses only the first-layer effective weights in these physical coordinates.

Rank units by $`|(w_0-w_3)(w_2-w_1)|/\|w\|^2`$ in the affected table (denominator uses the whole input vector). Read the mean change of the strongest unit divided by $`|w_0-w_3|`$. The ReLU identity predicts the correct size and sign for units fully switching activity across donor types with the appropriate contrast. Give the resulting scalar as uniform cash to the indicated site on the fresh recipient, querying the rest of the network. Compare also carrying just the corresponding **actual four** activation shifts untouched versus carrying the remaining 28.

**Forecasts.** At 3200 steps, width 32 and two hidden ReLU layers, the single-unit cash query will save money over estimating zero change. Editing only the four selected units will save money over editing just their complement. Same fee protocol as [before](offers_plan.md). Paired two-sided 97.5% Student intervals, positive lower endpoints required for the respective claims, percentile sensitivity. Seed is the independent unit, 64600–64639, paired across every contrast. Average 768 cases per seed over both objectives, same training budget as before. Check 0,400,1200 and 3200 steps. No dropped fits.

**Secondary diagnostics.** Compare native all-unit transfer, strongest one, biggest four absolute sensitivities to the literal input edit, four largest standardized changes, preserving standardized intervention size while permuting units or flipping signs, and a query using the true cash amount. Report estimate within 10% of the true amount, wrong or missing signs, correct geometric direction, and both objectives passing 75% within 10%. Descriptive 95% intervals. Same study at width 64 with two and three hidden layers. Use the same fixed seed for permutations and sign patterns within each objective across fits. No generalization to the distribution of all such controls.

`python gate_cash.py` then `python gates_run.py DIR K` for K = 0,1,2 and `python gates_run.py DIR`.

```text
5b707de6232cacc1774c288b61d3c670781b46f68f61ad91e64502809bbb1e4b  offers.py
46355e7ebaf990d581d6cb0476d1de3af25005787943b88208e307b1171ec40c  halfturn.py
9bac03d207cb51ab5cef22e2882c3d7f908213d8ee203ab0232b7c4dc69efc5a  gate_cash.py
c6e3c642b584f06a425fe5b5870d30c05284a8f3055eff6a1b0c6f2700215694  gates_run.py
56a5b229f3f525c639219ad23d367a6c9f7cd3ca1726f5a88c1a11e58b7996c1  estimates.py
```
