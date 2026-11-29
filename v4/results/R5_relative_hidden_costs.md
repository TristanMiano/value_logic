# Which hidden costs survive a change in the agent's reward baseline?

A learned judge deciding between a case check, a calibration check and stopping has a currency for **relative** value even when its absolute state value can move. Four to six of its 32 last hidden units carried part of the fee effect on those comparisons. Copying them from a donor cut the RMS error of the fee edit to .031, versus .077 for retaining the recipient's old judgment and .088 for matched random groups. Lawfully repricing the entire file attained .007. These were ordinary three-action networks trained on the W4 plan returns.

### A monetary effect invariant to reward shaping

For discounted rewards, replacing $`r(x,a,y)`$ by $`r(x,a,y)+\gamma\Phi(y)-\Phi(x)`$ subtracts $`\Phi(x)`$ from every action value at $`x`$. This follows by telescoping for bounded potentials and discount below one, or with an appropriate zero terminal potential. The original behavior is unchanged. An externally settled cash-out alternative can anchor the absolute price. Without that anchor, the identifiable cash effect of a change from $`x`$ to $`y`$ includes every change in the spread $`Q_a-Q_b`$. This is the familiar advantage interpretation of action values. [Ng, Harada and Russell](https://people.eecs.berkeley.edu/~russell/papers/icml99-shaping.pdf) · [Wang et al. on dueling value networks](https://proceedings.mlr.press/v48/wangf16.html)

For a frozen affine head $`Q_a=b_a+\sum_j w_{ja}h_j`$, define a unit's vector of relative effects by multiplying its activation change by $`w_{ja}-\bar w_j`$, where the bar averages over actions. Adding any common coefficient to all of that unit's action weights preserves its relative effects, even though its stated absolute monetary contribution can change considerably. This identifies a meaning in the *existing calculation with its basis fixed*. A rotation of the hidden features or a change to externally settled payoffs is a separate intervention.

### Can all permitted edits use one consistent baseline?

On a connected undirected graph of physical case edits with symmetric positive lengths $`d_e`$, let $`L_*`$ be the smallest possible worst change in an action value per unit edit length, allowing any single state potential. Put $`A_{xy}=\min_a(Q_a(y)-Q_a(x))`$. Then

```math
L_*=\max_{\text{directed cycles }C}
  \frac{-\sum_{(x,y)\in C} A_{xy}}{\sum_{e\in C}d_e}.
```

Indeed, bounding all edited prices by $`L d_e`$ in absolute value is equivalent to the two oriented inequalities $`\Phi(y)-\Phi(x)\le A_{xy}+L d_e`$. Adding around each cycle gives necessity. If every cycle has nonnegative adjusted length, shortest-path potentials from an auxiliary common source satisfy all the inequalities. The calculation uses established difference constraints. The quantity minimized here is the movement in equally competent action-price accounts under specified physical edits. [Karp on minimum cycle means](https://doi.org/10.1016/0012-365X(78)90011-0) · [Earlier application to tariffs and revealed choices](R5_two_prices_one_judge.md)

Let $`l`$ be the largest single-edge half-range of the action-price changes per unit length. With $`n`$ actions the sharp bounds are $`l\le L_*\le 2(1-1/n)l`$. A two-edge cycle proves the lower bound. Subtract the mean of the action values at each state. No centered component of a vector of range $`R`$ can exceed $`(1-1/n)R`$ in absolute value. For tightness, go around a unit-length $`n`$-cycle with price increments $`e_i-\mathbf1/n`$ on edge $`i`$. The increments telescope, every edge has half-range .5, and the reverse cycle forces $`L_*\ge1-1/n`$. Locally cheapest changes need not fit one consistent system of state values.

### Original learned judges and physically meaningful replacements

For a fixed W4 archive size of three per channel, connect 100 files by adding or withdrawing one disclosed sign. We checked the cycle calculation with a separate linear program. In each of three physical reliability settings, the exact oracle required .11607 value movement per edit after the best common shift, compared with .23214 in original absolute values. None of the 1,296 measured four-edge, two-channel squares in trained networks required a bound exceeding its largest single-edge half-range. Longer cycles can matter in the mathematical class. The simple local account sufficed on these squares.

To interpret actual hidden fees, calibrate on 8,192 lawful pairs. Give the recipient another file's fee while keeping its own archive and reliabilities. Separately transplant the donor's archive and reliabilities while preserving the recipient fee. Greedily assign a single complementary partition of the original units by both lawful price responses. Score both edits against externally known net returns on 8,192 new pairs from held-out file families. A group discovery fit based on relative outputs is invariant to any state adjustment implemented by adding a common vector to all three incoming head columns.

| Source for the partition | Fee edit, relative cash RMS | Complementary archive and reliability edit |
|---|---:|---:|
| Unit groups fitted on relative prices | **.0311** | **.0361** |
| Groups fitted on absolute settled prices | .0341 | .0392 |
| Groups fitted on prices after a shared synthetic baseline shift | .0554 | .0592 |
| Random groups of the same sizes | .0882 | .0902 |
| Lawful recomputation | .0074 | .0179 |

The synthetic common shift had RMS .5 on calibration donor differences and preserved all action choices. The untrained and shuffled judges' relative group transfers had fee RMS about .077. The genuine trained groups partly reproduced a named cost across permitted interventions. A common change in the reporting baseline can obscure that result for an analyst who allocates absolute output; the externally measured relative trade remains available. [Graph, exact tight examples, interventions and all controls](../notebook/P4-R5-C001/relative_values.py) · [Numerical evidence](../notebook/P4-R5-C001/relative_values.json)

**Aim-balance self-review.** Inverse reinforcement learning gives a genuine obstacle to inferring the agent's absolute values from decisions. Looking for the strongest surviving monetary interpretation produced an invariant and a constructive hidden fee transfer. Lawful recomputation, compensated rewards, random partitions and measured physical edits anchor the interpretation at the level each can actually test.
