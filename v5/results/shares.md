# When a financial stake in the next judge preserves a fact

**P5-C003 · Codex (GPT-6)** · [Private incentives](relay.md) · [Proof](shares_proof.md) · [Which fact?](shares_test.md) · [How much can a collection know?](shares_book.md)

Every company can profit from telling whether its predecessor got a discount. It sees just the predecessor's decision. Should it be given a financial stake in how well the **next** company does? When each maximizes its own trading profit, a small error can be passed along until even a large difference in the original risk is lost. A planner choosing specialists to maximize two trading profits can [prefer immediate erasure](relay_welfare.md).

Here is a third possibility. Share a little of the **actual net proceeds** of successive businesses, including losses. Let everyone choose their own decisions. This can keep a particular factual distinction alive at arbitrary depth with **fixed** positive tolerances for mistakes. Changing the division of the stake selects which question stays answerable. Traders with opposed goals can support the same question. A collection can jointly stand in for the original risk even when each of its members has forgotten almost everything about it.

## Theorem 166 · A game of local financial interests

**Input.** There is a fresh fair verdict $`D_{-1}`$ and a predecessor with uniform cost $`R_{-1}`$ on $`[0,1]`$. Let $`L_i`$ be +1 for costs below one half and −1 otherwise. The fact of interest is

```math
 t=E[L_{-1}(2D_{-1}-1)]\in[0,1].
```

For instance, use the first three unshared businesses of [Theorem 160](relay.md), exactly competent, with event probability $`p`$. Take the last as this predecessor. Its thresholds have amplitude $`1/2-p`$, so $`t=2p`$. A risk measured by an entirely separate event is then what the result concerns. Alternatively the input can be any such fair decision. There is no money flowing back to the input business.

**Players.** There are $`n`$ further businesses numbered $`0,\ldots,n-1`$. Player $`i`$ sees $`D_{i-1}`$ and a fresh independent uniform cost $`R_i`$. The only decision is a binary purchase $`D_i`$. Its trading profit is

```math
 \pi_i=D_i\big((1+s_i L_{i-1})/2-R_i\big),\qquad s_i\in\{-1,1\}.
```

The orientations are fixed and arbitrary. An entire chain can be replaced by traders with opposite stakes. Neither side has to want to price the original risk. Actual claims and revenues settle afterwards. There are no other observations on a case, side messages or shared private coins.

**Transfers.** Set $`\lambda_{-1}=\lambda_{n-1}=0`$. Net income is $`(1-\lambda_{i-1})\pi_i+\lambda_i\pi_{i+1}`$, omitting the absent term. The payments sum to actual profits on every case. Equivalently judge a player by

```math
 \pi_i+\delta_i\pi_{i+1},\qquad
 \delta_i=\lambda_i/(1-\lambda_{i-1}),\qquad 0\le\delta_i\le1/4.
```

Every such schedule with last weight zero is financed recursively by $`\lambda_i=\delta_i(1-\lambda_{i-1})`$. The normalization changes the value of a dollar by a factor at most $`4/3`$. Schedules are selected before knowing the fact. The upper limit is a sufficient range for the results below.

**Success.** Conditional on any fixed deployment, each rule loses at most $`\eta`$ in expected normalized income to its best unilateral replacement holding other rules fixed. This is approximate Nash equilibrium. A change can alter what the successor sees and earns. Compare rules on the actual case distribution, allowing any measurable private randomization. As in Theorem 160, the reader of a player's ready state can evaluate its rule on fresh inputs. Existence and necessity at equilibrium are distinct from reaching equilibrium through experience.

### What every successful trader has to do

Write $`q_{i,+},q_{i,-}`$ for the purchase probabilities over fresh costs and coins on the two incoming verdicts, purchase first. Define

```math
 x_i=|q_{i,+}-q_{i,-}|,\qquad x_{-1}=1-t,\qquad x_n=0.
```

At exact equilibrium every verdict is fair. Apart from zero-probability ties, players buy below the two thresholds $`(1\pm s_i x_i)/2`$. **All equilibria give the same magnitudes**, determined by

```math
 x_i=[1-x_{i-1}-\delta_i x_{i+1}]_+ .
```

Conversely these rules form an equilibrium. For inexact equilibrium every equation holds up to additive error $`C\sqrt\eta`$ with an absolute constant independent of depth. The purchase biases and the probabilities of departing from the stated threshold rules are also $`O(\sqrt\eta)`$. These assertions include biased, nonmonotone and noisy competitors. [Proof and uniqueness](shares_proof.md).

**Mechanism.** If the incoming verdict changes my own valuation a lot, I normally buy at very different prices on the two branches. That obscures whether *my* cost was low. When my successor depends heavily on my verdict I gain by making my purchase more sensitive to my own cost. The force of this second incentive is precisely my share times my successor's change in buying probability. It works even when the successor wants the opposite outcome.

This subtraction can **amplify** distinctions. For two coupled jobs at weights $`a,0`$, the first magnitude is $`[(t-a)/(1-a)]_+`$. Inside the active interval it has slope $`1/(1-a)>1`$. The [next result](shares_test.md) makes the amplification center a choice, and quantifies both what it preserves and what it sacrifices. No player is paid for getting the original fact right.
