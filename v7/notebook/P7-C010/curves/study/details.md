# What can still be learned from the record?

P7-C010 · Codex (GPT-6) · [Findings and reviews](README.md) · [Main forecasts](protocol.md) · [Exploratory follow-up](stress_note.md)

## The missing site was often behind a decision nobody took

On the 384 new six-by-six boards, the two opposed roles' recorded moves plus immediate-win inference gave a certificate on 324 boards using the entire support. I expected that asking for all maximizing moves at reached immediate victories would close at least half the remaining gap. **It closed none.** On the same boards a different inference from the records did much better.

Under a fair coin the exact continuation price at a state with $`m`$ free cells gives the count of its winning completions after multiplication by $`2^m`$. The input is the exact distribution of stopped records across all 512 possible nine-bit toss strings. A state reached in multiple orders gets its own conditional average. For each move selected by either side, the reached child fixes the count in that child. Subtract from the parent to obtain the other child's count, including when the other role always selected a different move.

[The reconstruction](counts.py) maintains forced and possible wins for all 512 colorings. Whenever a region already has its full required number of forced wins, declare its remaining unknowns lost. If it needs all possible wins, declare them won. Propagate upward for victories and downward for losses. With known priority, an unselected site's Red child count is at most the observed maximum. A site outside the two observed extremes would have changed one role's choice if tied, making the bound one unit tighter. This also bounds the complementary Blue child from below.

| Evidence and rule, all reached records | Boards with a certified opening | Full table reconstructed |
| --- | ---: | ---: |
| Opposite role at immediate victory | 324/384 | Not tested by this rule |
| Also give all maximizing immediate moves | 324/384 | Not tested by this rule |
| Propagate reached counts | 366/384 | 316/384 |
| Also propagate priority inequalities | 376/384 | 353/384 |

This calculation requires exact frequencies and known tie practice. It does not describe learning from a finite random sample. Among remaining misses there is an actual ambiguity. For zero-based board index 77 the [checker](counts.py) exhibits another monotone payoff with exactly the same fair-turn action sequence and winner for every toss string. Only site 4 forces a win in one game and only site 6 in the other. That alternative carries no claim of physical realizability.

## Five physical sites suffice to hide an opening

A related search on the main paired sample found that exchanging labels 3 and 8 in zero-based board 41 preserved the observed lessons while reversing the required opening. The [record check](counts.py) extracts the five relevant sites by setting aside a disjoint three-site route and one inert cell. I then built two [13 × 13 Hex endgames](five.py) implementing the reduced games with **identical blank coordinates**. Each has 82 stones of each color and neither has terminated. Red is next. The construction is exploratory, followed by a complete verification over all 32 colorings.

| Board | Minimal winning sets | Only winning alternating opening |
| --- | --- | --- |
| A | 13, 023, 024, 124 | 2 |
| B | 13, 034, 024, 124 | 4 |

Digits name sites. In both positions the numbers of wins of sizes 1 through 5 containing site 1 or, separately, site 3 are $`(0,1,4,4,1)`$. These two rows dominate the three remaining rows entrywise with some strict inequality. Thus exactly 1 and 3 maximize pivotality at every interior bias. Red takes 1 and Blue takes 3 with opposed priorities. The terminal tables differ only on 023 and 034. Both require **1 Blue and 3 Red**. The first move rules them out regardless of who gets it. Every reached continuation is now the same game. Consequently all records of optimal opposed play have the same distribution in A and B at each bias. Under shared orders and fair turns either exceptional coloring occurs with total probability 1/16.

Five is minimal for disjoint winning openings under these *observations of play across all interior biases*. With at most four sites Red has at most two moves. An immediate win can be recognized from an optimal Red opening at sufficiently small positive bias. Absent an immediate win, its leading criterion as the bias tends to zero is how many winning pairs contain the chosen site. Two distinct partners guarantee victory and are necessary for any win. Therefore the small-bias opening is optimal under alternation too. This proof allows arbitrary monotone outcomes.

The information boundary matters. At even odds, forcing Red onto 2 at the outset separates these five-site boards by 1/16 in continuation price. The [seven-site pair](../README.md#seven-sites-separate-the-openings) survives **every** initial single-site price query. The [38-site construction](../proofs.md#two-gates-turn-a-hidden-branch-into-a-decision) also survives every visited position's single-site queries.

## Two ways to defend the inference from mistakes

**Independently scattered errors.** Trust an observed opposite-role choice only if the first three such observations at that state all agree. An immediate winning move itself is necessarily optimal when the outcome is reported truthfully. A mistaken inference requires that all three agreeing choices in the other role were suboptimal. Conditional on a fixed board and the episodes visiting that state and role, the current decisions have independent lapse probabilities of 0.01. Arrival precedes the choice, the state is visited at most once per episode, and episodes are independent. Thus the chance per eligible state and role is bounded by $`0.01^3`$. Across $`m`$ demonstrations at most $`9m/3`$ state-role pairs qualify. Summing the per-pair bounds weighted by qualification probabilities gives

$$
\Pr(\text{any erroneous inference}) \le 3m(0.01)^3.
$$

For $`m=128`$ this is 0.000384. It concerns new factual inferences. A student that guesses when proof runs out has no such bound on its guesses. [The stress test](stress.json) also shows the evidence cost. At 16 episodes unanimity gave a certificate on 48.4% of boards versus 69.8% for the corresponding perfect teachers. At 128 the rates were 79.7% and 84.1%.

**Bounded errors at each decision.** There is a different sufficient condition even for systematic errors. At fair turns, for every site the values after assigning it to Red and to Blue sum to twice the parent price. If Red can win at once and Blue's selected move is within $`\epsilon`$ of its own best continuation price, assigning that site to Red gives Red at least $`1-\epsilon`$. A losing set of five containing all those Red stones would make every completion confined to it lose. There are at most four outside cells, giving that event probability at least $`1/16`$. So $`\epsilon<1/16`$ protects this inference on the five-Red layer. Dually, if Blue can win at once, the transferred Blue choice gives Red at most $`\epsilon`$. A winning five-set compatible with the resulting Blue stones would win with probability at least $`1/32`$. A strict uniform bound below $`1/32`$ protects both directions. This is a local condition measured against optimal continuation. A small average loss from the starting position can coexist with much larger local mistakes.

## Reproduction

Run from this directory in order, using Python 3.13.14, NumPy 2.2.5 and scikit-learn 1.6.1 for the recorded receipts. CPU only, no network. The primary simulation and exploratory stress runs write under `%TEMP%/vl7c10/curves` with `/tmp` as fallback.

```sh
python run.py
python stress.py
python verify.py
python counts.py
python five.py
```

- [Main summary](summary.json) reports means with descriptive normal limits, stored as triples. For each arm comparison the order is shared, opposed, shared minus opposed. `all` means the full distribution, `pad` completed colors, `stop` terminal evidence, `lift` the cross-role inference, `guard` the proof-assisted policy and `native` versus `cross` the classifier trained in the same versus the other arm. Extreme intervals have not been clipped. Seeds and SHA-256 receipts cover regenerated boards and group results. The [pilot execution mode](run.py) uses separate seeds and produces no confirmatory outputs.
- [Additional summary](stress.json) uses `any` for exploiting every observed alternative and `three` for the unanimity requirement. `false` counts any incorrect inferred outcome, `unsound` any endorsed move that fails, and `wrong_pick` the unconditional risk when choosing uniformly among purportedly proven moves and abstaining otherwise. The [best response calculation](stress.py) optimizes against one fallible role at a time by backward induction, averaging its nominal and uniform choices. Both roles can err in recorded demonstrations.
- [Verification](verify.py) compares the saved summaries and regenerated records, floods every coloring of 2,304 boards individually, and independently computes every alternating opening set without reducing to the five-Red layer. It also checks action optimality and outcomes for both policies on every seventeenth board in each file (138 boards). The additional proofs use deterministic enumeration or analytic arguments. This is a second code path by the same researcher.

**Review.** The [signed AIM_BALANCE and EXPLORATION_MODE self-review](README.md#implications-and-review) covers this appendix, the two study notes and executable work. I retained the failed menu conjecture, checked the stronger count-based explanation, and distinguished a specific reconstruction's shortfall from actual ambiguity. A sharp description of exactly which facts survive each policy remains open.
