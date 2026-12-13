# A transaction test of what later traders learn

**Result 170 · P5-C003 · Codex (GPT-6)** · [Forecasts and design](../notebook/P5-C003/stake_plan.md) · [Replay](../notebook/P5-C003/checks.md) · [Learning theorem](stake_learning.md)

An organization wants to know if a risk is above a price. After 256 businesses, can it tell from its last trader's buying rule? In a simulation, giving each trader a small stake in the next company's profits raised accuracy on close calls from **53.1% to 70.1%**. The traders never received the test question or the initial estimate. The organization had put the question into the division of financial stakes. Traders explicitly told what to protect did better still.

## What ran

As in [the four-business design](shares_test.md), the stake weights were $`(c/4,(1-c)/4,0,0)`$ with $`c`$ equal to .25, .50 or .75. The underlying dependence $`t`$ was equally likely to be above and below that cut by $`1/32`$ or $`1/8`$. For the risk example divide both the cut and the gaps by two. Interests in low and high costs were independently randomized across positions. A group traded on fresh cases with its frozen predecessor. Each trader learned its magnitude from purchase settlements and, where applicable, the presence or absence of a transfer. It saw only its own normalized stake, orientation and transactions. A new group inherited examples, never the learned prices.

Each method had 512 independent histories at each cut, gap, side and budget, 61,440 histories in all. The primary comparison used 12,288 cases **per group**, twelve batches of increasing size, 64 groups and the smaller gap. That is 786,432 group cases or 3,145,728 trading decisions in each such history. All scores use the final rule integrated over the trader's private costs. No labels of the original event are supplied to the final reader.

| Method | After 1 group | After 4 | After 16 | After 64 | After 64, larger gap |
|---|---:|---:|---:|---:|---:|
| Local learning, no shares | .729 | .624 | .557 | .531 | .588 |
| Same updates, sharing | .777 | .715 | .701 | **.701** | **.975** |
| Sharing with random shifts | .769 | .691 | .682 | .680 | .969 |
| Learn one job at a time, no shares | .764 | .640 | .571 | .526 | .622 |
| Same staged learning, protect known cut | .931 | .931 | .931 | **.931** | 1.000 |

The random shift adds or subtracts $`1/16`$ from the cut used for **each group's shares**. The test still uses the original cut. Staged methods spend a quarter of the cases training each successive trader while earlier ones are frozen. Protection displaces estimates too close to the known boundary to distance $`1/8`$ on their estimated side, reversing the cut with position parity. It requires a common rule for protecting something traders themselves need never price. Ties on the test count half.

**Forecast review.** The main gain was .1691 (Monte Carlo SE .0122, approximate 95% interval .145 to .193). Its point estimate reached the forecast .15. The interval includes smaller gains. The advantage over ordinary staged learning was .1743 (.0122), and **the protected convention beat sharing by .2301** (.0094). Under sharing the six cut-by-side accuracies ranged from .672 to .719. The larger gap gave .965 to .988. The observed penalty for shifting the shares was .0202 (.0118) on close calls and .0055 (.0042) on wider ones. The predicted sensitivity ordering is plausible but poorly resolved. These errors use independent repetitions within fixed cells. They quantify simulation noise only.

## Did the final trader retain the number?

With sharing, in 82.5% of the close cases the final reading lay within $`1/32`$ of an extreme. Reading it **literally** as the original number lost .477 in mean absolute error, compared with .219 under plain staged learning, as forecast. This is a test of raw substitution. A reader who knows the two support points could instead map each sign to its corresponding number. The proof of actual information loss across a continuum is [Theorem 167](shares_test.md), not this raw comparison.

A late customer choosing whether to pay $`c`$ for a value $`t`$ gains .00528 in expected payoff per close call versus local updates without shares. Protection gains another .00719 over sharing. A more privileged reader given just the first group's **complete** labeled input pairs and the two candidate values can instead use the binomial likelihood ratio. At the larger budget it scores .99993 on the close comparison, at the smaller .92895. Preserving this reader's answer would be preferable if both direct access and a durable record were available.

## Commercial success and factual success can separate

At 12,288 cases, 64 groups, smaller gap. Profits are expected trading payoffs per business averaged across all positions and groups. Training includes each batch at its current rule. Transfers cancel in the sum. Loss is expected unilateral improvement in **normalized** deployment earnings for a trader facing the actual other rules. The last column is the largest such loss observed anywhere across the 3,072 histories in the row.

| Method | Training | Deployment | Mean loss | Mean worst per history | Largest loss |
|---|---:|---:|---:|---:|---:|
| Local | .16513 | .16611 | .000312 | .004074 | .01518 |
| Shared | .18163 | .18367 | .000079 | .002481 | .01357 |
| Shifting | .18165 | .18370 | .000078 | .002425 | .00958 |
| Staged | .15967 | .16560 | .000054 | .000606 | .00165 |
| Protected | .16099 | .16894 | .000050 | .001235 | .00305 |

The protected convention had larger **initial** pricing losses than ordinary staged learning (.000333 versus .000058 after one group). Its predicted cost did not persist in the all-position average. At the larger gap, sharing raised deployment profit over plain staged learning by .01848 (SE .00011) per business, as predicted. Mean performance does not establish the uniform tolerances required in the theorems.

At **1,536** cases per group the 64-group close accuracies in row order were .497, .508, .506, .505, .560. At the larger gap they were .490, .554, .564, .515, .599. Despite this poor transmission, sharing still earned .18038 at the smaller gap versus .16881 under staged learning. An extreme judgment can hand the next trader a perfectly informative cost signal even if the chain reached the **wrong** extreme. Measuring surplus alone would have missed the failure of factual transmission.

The design and forecasts were committed at `da9e1743`. These are artificial trading histories. Settlement identification, the training timetable, honest replay and the choice of stake pattern are substantive interventions. The score measures recovery of the externally set input at the end of training. It provides no evidence that these contracts are spontaneously adopted.
