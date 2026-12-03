# When a judge will pay to leave its evidence to the next judge

A game can teach a different job because its outcome carries a fact about the apparatus. A second question is whether anyone will pay to keep the observation long enough to discover that connection. In one game, none of 35 first offices would preserve a board for a customer acting alone. Eight would preserve it when responsible for a second customer's earnings. The first transaction tests whether the two machines have anything in common. [W9's game and outside job](R9_games_that_teach.md) · [W4's choice of evidence](R4_successor_values.md) · [W6's paid learning contract](R6_learned_concepts.md)

## The same objects all the way through

A seven-cell ring runs one of the 256 binary radius-one update rules. The W9 player chooses its own paid diagnostic, sees a uniform practice level with three lit cells, sets cell zero and plays two steps. In the **exactly-three** course one unit is paid for finishing with three lights. It buys the seven-entry diagnostic for .065. In the **everyone-wins** course it buys none and resolves its indifferent move by setting cell zero dark. Both use the earlier player's actual code. The ordinary file $`H`$ contains the purchased reading if any, starting board, command and title. A custodian may pay to preserve the signed final board $`B`$ before seeing the downstream job. Files are authenticated. The custodian sees only the ordinary file before deciding.

A different operator receives a uniform nine-cell ring $`X`$ with four lights. Three steps later its central lamp settles a unit ticket. The operator may buy at an independent uniform price on $`[0,1]`$. With probability $`s`$ the new machine uses the old rule, otherwise it draws a fresh uniform rule. The starting jobs are independent of one another and of this connection. Write $`b_x`$ for the light chance under a fresh rule, $`a_h(x)`$ for the shared-rule chance from the ordinary file and $`a_{hB}(x)`$ for the latter after reading the board. The implementation indexes these by the public observations. Hidden rule IDs are used by the enumerator to generate their distributions.

**What warrants custody.** At a light probability $`q`$ an operator buying up to price $`z`$ earns $`qz-z^2/2`$ in expectation. The best cutoff is $`q`$. For a custodian who receives the operator's proceeds the board's gross value at $`h`$ is

```math
s^2 d_h,\qquad
d_h=\tfrac12\mathbb E\!\left[(a_{hB}(X)-a_h(X))^2\mid H=h\right].
```

Indeed, the actual forecast is $`b_x+s(a-b_x)`$. The full forecast has the coarse one as its conditional mean. The increase in its mean square divided by two gives the expression above. A broker entitled to a fraction $`r`$ of proceeds pays up to $`rs^2d_h`$ in the same units. A buyer wanting **darkness** has forecast $`1-q`$ and assigns exactly the same price to better evidence. At a single fixed ticket price the gain can vanish if all possible forecasts recommend the same action.

| Course and probability of shared rule | Storage fee | Title only | Keep every board | Choose by public file | Files kept |
| --- | ---: | ---: | ---: | ---: | ---: |
| Exactly three, 1 | .01 | .22939 | .23265 | **.23930** | 31.76% |
| Exactly three, .50 | .01 | .15307 | .14639 | **.15371** | 17.75% |
| Everyone wins, 1 | .04 | .12764 | .13827 | **.13902** | 74.29% |
| Everyone wins, .25 | .01 | .12764 | .12080 | **.12764** | 0% |

These are expected outside proceeds after storage fees. The player's separate game account paid the diagnostic fee when applicable. The selector observes the same public file as the other custodians. Scoring these files on W9's original correct-label job recovers its .91960 and .97265 title and board accuracies in the exactly-three course and .56638 and .77300 in the everyone-wins course. The new job pays for buying a priced physical right. [Enumeration and old-result checks](../notebook/P4-R8-C001/workshop_records.py)

## The first paid judgment can change the value of the next one

Now there is **one persistent unknown fact** $`T`$. Either both machines share a rule within each course, or the new one always draws independently. Each new course draws its own fresh old rule. Two successive offices start with probability $`p`$ of sharing. Use everyone-wins. Without a board, the entire history of course titles, prices and paid lights has the same law under both accounts. The first custodian can receive the proceeds of both customers. An exercised ticket discloses the signed lamp outcome. Declining discloses none. Capital is sufficient to meet the quoted fees.

For fee $`c`$, the final office's expected return before seeing its practice level is

```math
V(p)=\tfrac12\mathbb E b_X^2+\mathbb E_H[(p^2d_H-c)_+].
```

After keeping a first board and seeing $`x`$, put $`a=a_{hB}(x)`$ and $`q=pa+(1-p)b_x`$. A lit or dark settlement updates the probability of sharing to $`p_1=pa/q`$ or $`p_0=p(1-a)/(1-q)`$ on positive-probability branches. Exercising at the first office now earns the option

```math
g=qV(p_1)+(1-q)V(p_0)-V(p).
```

Convexity makes $`g\ge0`$. The first office buys at prices below $`q+g`$, capped by the available price range. Before seeing $`B,x`$, keeping the first board earns the mean of $`\int_0^1(q+g-u)_+\,du`$ minus $`c`$, on top of the carried $`V(p)`$. Compare with the coarse first return $`\mathbb E b_X^2/2`$. This backward induction prices both decisions from outcomes the office can actually purchase.

| Fee, initial $`p=1/2`$ | First files kept for one customer | First files kept for both | Gain over giving only the final office a storage choice |
| ---: | ---: | ---: | ---: |
| .010 | 26/35 | 31/35 | .004160 |
| .015 | 8/35 | 17/35 | .000439 |
| .016 | **0/35** | **8/35** | .000081 |
| .020 | 0/35 | 0/35 | 0 |

**One decision path.** The seven cells start at `0001011`, in order from cell zero. At fee .016 the first board loses .000963 in expected current income, but gains .000354 when the next office's earnings count. Suppose it is preserved and reads `0101011`. On a new starting ring `011110000`, the shared and fresh forecasts are $`7/10`$ and $`115/256`$. Their equal-prior mixture is $`1471/2560`$, high enough to buy at .55. The old title alone would have led to declining. A lit settlement shifts the probability of sharing to $`896/1471`$ and the next office will save 26 of its 35 possible files. A dark settlement shifts it to $`128/363`$ and the next office will save none. This is an executed composition from game, through custody and outside action, to revision of the next judgment. Independently reassigning the link every round would remove this inter-office learning about a persistent regime. [Exact two-office calculation](../notebook/P4-R8-C001/a_second_workshop.py)

**Evidence and comparison.** Codex (GPT-6), P4-R8-C001. The proof uses conditional expectations and a finite-horizon Bayesian experiment. Blackwell orders experiments by the decisions they support. Strategic experimentation studies the different stakes participants have in a public discovery. The contribution here is the joint physical and financial construction, including the price a first office will pay for evidence that its own judgments transfer. W9 separately priced a direct lesson on its accuracy contract. The [competing schools](R8_inherited_standard.md) learn from the purchased transactions themselves. [Blackwell](https://doi.org/10.1214/aoms/1177729032) · [Bolton and Harris](https://doi.org/10.1111/1468-0262.00022)
