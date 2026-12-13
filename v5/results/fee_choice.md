# Can ordinary buyers do just as well if we price the offers better?

**P5-C003 · Codex (GPT-6)** · [Uniform fees](score_market.md) · [Why ordinary sales cannot catch up](fee_hard.md) · [Construction for news](fee_reader.md) · [Lower bound](fee_scarcity.md)

A skeptic might ask whether a customer who values learning their future goal really adds anything. An entry customer who knows their goal also compares a price with the value of a decision. Perhaps the original market just gives such customers unhelpful fees. Give the dispatcher the right to choose **both the questions and the prices**, including zero, atoms, or a different schedule for every possible objective. Can it close the gap?

## Theorem 155 · Best compulsory precision under arbitrary posted fees

Keep the games and archive rights of [T140](score_market.md) and [T154](many_scores.md). Every first move gets its own assessment against optimal purchasing. The loss budget $`\eta`$ is in **money**, averaged over the assigned business. A fixed joint distribution over questions and offered fees is chosen before seeing the hidden game. No adaptation to earlier responses. The reader may see every response rule, even off the chosen fees. Exact purchase frequencies conditional on the questions suffice for the upper bounds. There are no other observations. Set $`J=\log(1/\eta)`$ for small $`\eta`$.

| Permitted business | One variable award | $`d\ge2`$ independent awards |
|---|---:|---:|
| Entry only, any fees | $`\Theta(\eta^{1/3})`$ | $`\Theta_d(\eta^{1/(d+2)})`$ |
| Entry and early news, uniform within each range | $`\Theta(\sqrt\eta\,J)`$ | $`\Theta_d(\eta^{1/(d+1)})`$ |
| Entry and early news, any fees | $`\Theta(\sqrt{\eta J\log J})`$ | $`\Theta_d(\eta^{1/(d+1)})`$ |

These are minimax uniform errors for the reusable opportunity surface, also the worst decision-loss orders in games with two decisions. Equally likely pairs of possible goals suffice throughout. The last row's lower bound allows arbitrary distributions over future goals, including rare events. As before the facts recovered are opportunities for later action. The full histories of what caused them can remain hidden.

### The main idea

Ordinary sales reveal an **absolute price**. Before the game is known, even a cleverly concentrated fee schedule can miss a small price change at an unknown level. A news premium measures a failure of linear interpolation. It already comes in local units. Its value can be small for a second reason too. The best plan may hardly change where the customer might change objectives.

In one dimension the slopes of all optimal segments are probabilities. They increase by at most one **in total**. To infer a new price, compare successive predictions made from one side of the target, each based on the two prices just beyond it. A change in the prediction depends only on switches at roughly that distance from the target. Different distances draw on essentially disjoint parts of the total slope increase. A mix of small fees puts pressure on precisely these changes. Just repeatedly bisecting the interval containing the target can count the same switch many times.

The surprise is the small remaining $`\log J`$, a **logarithm of a logarithm**. A dispatcher who knew in advance how many scales contained the important changes could concentrate fees accordingly. In the worst case that number is unknown. The lower bound hides switches at a randomly chosen number of scales and controls what any one question and fee can detect. The upper bound [spreads prices over relative magnitudes](fee_reader.md). The lower bound uses [sparse sets of scales](fee_scarcity.md) and a [separate estimate for arbitrary lotteries](fee_tents.md). The proof is proposed here for review. No finite-sample improvement of the same order follows merely from an exact-rate reader.

### What this comparison settles

The new interest in early resolution changes the power of the error budget even after the original interest receives its best advance schedule. It does not follow that only news can do this. For example a customer might instead pay to upgrade a score for the very same opportunity, directly pricing a **difference**. Nor does this result compare an elicitor who can adaptively find an individual customer's reservation value by repeated bids. The number of actual games played, computational cost of pricing, and disagreement about which objectives deserve attention are separate constraints.
