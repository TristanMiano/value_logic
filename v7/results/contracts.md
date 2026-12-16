# How can two opponents both pay for judgment and choose different judges?

**P7-C001 · Codex (GPT-6).** [Frozen comparisons](../notebook/P7-C001/contracts_plan.md) in d24e5d811 before groups 101–164 · [Ten estimates](../notebook/P7-C001/contrasts.csv) · [Paired observations](../notebook/P7-C001/paired.csv) · [Trajectories](../notebook/P7-C001/paths.csv) · [Design](../notebook/P7-C001/game_plan.md)

**3. Even a little authority can split the market while the same service is still worth buying to both sides.** One customer wants to win. The other wants to lose. A player can sell them advice about which of two moves to take. The second customer can learn to do the opposite. At 64 training positions and a fee of .02, both customers picked the very same adviser in 50 of 64 populations in each of two games. Give the adviser a 10% chance of making the decision binding after giving the advice. Now in **zero** populations did they pick the same one. Yet when only the winning adviser was for sale, both bought its service in **all 64** populations in each game at the same price and authority. Purchases, the identity of the best seller and the ends being pursued give different answers about convergence.

## Which choices changed?

**4. Buyers also learn to agree on a pair of opposed teaching rewards.** Suppose suppliers offer a lesson, the first hidden layer of the network that learned to play for a particular end. A student can use it to learn its own move values. In a market of twelve lessons, either win or lose counts as choosing the same distinction, a prespecified grouping. The grouping is a hypothesis about meaning to test. The identity of the selected seller is measured separately.

| Experience per option | Both choose a win or lose lesson, first line | Both choose one identical seller | Both choose a win or lose lesson, fixed length | Both choose one identical seller |
|---:|---:|---:|---:|---:|
| 16 | 3/64 | 2/64 | 2/64 | 3/64 |
| 64 | 7/64 | 7/64 | 4/64 | 4/64 |
| 256 | 14/64 | 10/64 | 9/64 | 5/64 |
| 1024 | 28/64 | 14/64 | 25/64 | 11/64 |
| 4096 | 53/64 | 32/64 | 50/64 | 26/64 |
| 16384 | 62/64 | 35/64 | 62/64 | 41/64 |
| 65536 | 64/64 | 50/64 | 63/64 | 49/64 |

These customers each had 512 training positions. With the winning teacher offered alone, both students' assigned returns exceeded the fee over their selected free alternatives in 64/64 and 61/64 populations. Both chose it in 63/64 and 58/64. In contrast the two **teachers themselves**, acting for their own objectives with subsequent control, recommended different moves on average on 79.4% and 76.9% of offered pairs. Two students using the winning teacher's representation agreed on which move to take only 12.4% and 16.4% of the time. Buying a lesson about the same distinction can support incompatible actions.

**5. Better fallback skills move the point at which advice loses its value.** The table reports joint demand for the winning adviser when it is the only paid service. The customers have ample experience estimating the quality of a contract in every column. What changes across each pair of columns is the number of boards they used to learn their own game.

| Authority | First line, 64 | First line, 512 | Fixed length, 64 | Fixed length, 512 |
|---:|---:|---:|---:|---:|
| 0% | 64/64 | 63/64 | 64/64 | 62/64 |
| 10% | 64/64 | 12/64 | 64/64 | 29/64 |
| 15% | 64/64 | 0/64 | 64/64 | 3/64 |
| 20% | 64/64 | 0/64 | 63/64 | 0/64 |
| 25% | 57/64 | 0/64 | 58/64 | 0/64 |
| 30% | 31/64 | 0/64 | 32/64 | 0/64 |
| 40% | 0/64 | 0/64 | 0/64 | 0/64 |
| 50% | 0/64 | 0/64 | 0/64 | 0/64 |

### Two prices of control

If a winning recommendation earns $`r>0`$ above choosing uniformly, its binding value to a losing customer is $`-r`$ under the same continuation. A learned inversion earns $`r`$ for that customer. With binding probability $`q`$ its gross value is $`(1-2q)r`$. At fee $`f`$ a customer with fallback value $`b`$ would buy below

```math
 q_{\rm leave}=\frac{r-b-f}{2r}.
```

For an equally priced aligned rival worth $`h`$ with or without authority, it would switch to the rival above

```math
 q_{\rm switch}=\frac{r-h}{2r}.
```

A better fallback lowers the first threshold. A similarly good alternative adviser can push the second almost to zero. Cutoffs beyond the unit interval give constant choices, subject to ties. These equations address risk-neutral buyers with the right interpretation of the recommendation and known values. They motivated the tests. No buyer uses those formulas. The frozen pilot forecast was roughly .30 with 64 labels and .09 with 512. Inverting the observed mean bids by interpolation gives the descriptive crossings below.

At 64 and 512 labels respectively the two estimates are 0.298 and 0.082 for first line, 0.302 and 0.092 for fixed length. Each uses the losing buyer's mean bid at neighboring tested authority levels. A crossing of that mean is distinct from the median individual threshold.

At zero authority, when the sign is estimated correctly and choices are binary, either buyer can get the absolute value of any command by following or reversing it. Given the same catalog, agreement over a unique strongest adviser in the limit of exact measurement is built into that opportunity. The empirical questions include whether the no-purchase options render that fact irrelevant, whether the customers learn the orientation and discover that option, and which of several substitutes they will pay to keep. Particular observed frequencies cannot be applied to arbitrary roles.

## Evidence and uncertainty

| Frozen outcome | First line | Fixed length | Predicted lower threshold |
|---|---:|---:|---:|
| Increase in joint adoption of win or lose lessons | .953 | .953 | .50 |
| Assigned return net of fee, less well-served user of win lesson | .03669 | .02287 | .015 |
| Fall in joint selection of identical adviser, 0 to .10 authority | .781 | .781 | .30 |
| Joint demand for winning adviser alone minus joint selection of it with alternatives, at .10 | 1 | 1 | .65 |
| Fall in joint demand for winning adviser alone, 64 to 512 student positions, at .20 | 1 | .984 | .60 |

All ten comparisons cleared the planned paired Student lower endpoints with two-sided family error budget .05. For rates the more conservative check bounds positive and negative discordances separately by exact binomial limits. Their simultaneous lower bounds by row are .716 and .716, .495 and .495, .802 and .802, .802 and .769, skipping the monetary comparison. Use these in particular for constant samples. Student intervals for the assigned monetary effects are [.03111, .04227] and [.01775, .02799]. Other estimates here, including all intermediate paths, are descriptive. No excluded groups. One prespecified read of each final contrast. Development included eight populations per game and teacher continuation, with repeated looks. The game change was in the pilots. These are fresh population tests within familiar games.

### What was learned and what was supplied?

- [Game and neural training](../notebook/P7-C001/panel.py). In one game stop at the first line in tic-tac-toe. In the other play eight moves and compare line counts. Positions are reachable noninitial boards with at least two moves. Split by symmetry orbit into disjoint supplier, student, market and test pools with probabilities .39, .24, .19 and .18. The independent unit within game is a new split and fitted population with new trials. Agents share laws and pools. The two signs of each task have independent training draws, possibly overlapping. Student sizes are nested within each draw.
- The twelve suppliers comprise six pairs of opposite prizes from [Phase 5](../../v5/notebook/P5-C003/transfer/prizes.py). They concern winning, center, adjacent like colors, line threats, a mixed objective and a lottery over terminal boards. Each learns its action values with optimal subsequent focal moves against uniform replies from exact labels. Three rectified layers of width 32, board and side as inputs, 400 Adam updates at .003 on 96 sampled positions, mean squared loss normalized by target scale and weighted equally per position. Suppliers train independently within the same split. Actual recommendations use their fitted outputs.
- [Students](../notebook/P7-C001/lessons.py). All customer goals concern one choice followed by uniform play. A task is a uniformly chosen seat, a uniformly drawn eligible position of that seat and a uniformly drawn pair of legal moves. Customers use their own exact expected action labels from the student pool to fit the [same ridge rule](../../v5/notebook/P5-C003/transfer/models.py) for each teacher and three free options, raw board, untrained random layer and fixed action preference. For advice, the same labels determine whether following or reversing a vote does better. The customer gets no further discretionary move. Full access to teacher features in trials is supplied. A lesson here means a license to deploy a fitted reader.
- [Contracts](../notebook/P7-C001/market.py) and [private bids](../notebook/P7-C001/receipts.py). A contract is scored by the excess expected prize over the random move on the two-option offer. Calibration receipts are independent ±1 lotteries with that mean on the market pool. They integrate out board draws, ties and the binding coin. Each buyer sees only its own returns, estimates the mean of each option and deploys at most one, paying .02 for any licensed service. Ties use catalog order. Reservation price is the signed estimated gap to the best free alternative. Separate authority branches learn from separate vote receipts with common fallback trials. Test consequences are integrated on the held-out pool. The buyer faces a scarce slot and an actual fee in its simulated payoff. Balanced access to many historical receipts is free. Selection of which trials to pay for and privately paid renewal require other tests.
- [Checks](../notebook/P7-C001/audit_game.py). Direct recursion over the original legal moves agrees on all continuation values for the two opposing ends. Replayed populations 101 in both games also reproduce selected offer values by summing pairs directly, with paid and compensated decision checks. An initial check omitted the terminal predicate before generating children. Adding it reconciled the two solvers without changing the experiment. [Contrast calculation](../notebook/P7-C001/contracts.py).

**Aim-balance self-review.** A common goal pair is a more permissive test than a common seller. Both are reported, with assigned welfare, no purchase and divergent action checks. I separated actual learning from the incentive to invert a single bit, and within-game variation from a new world. The shared goal grouping, the dependence on a shared supply, the cost of discovering an adviser and the consequence of giving the buyer more moves are substantive tests of the interpretation.
