# Which questions would someone pay to keep alive?

**Theorem 171 · P5-C003 · Codex (GPT-6)** · [Operating game](shares.md) · [Cost of preserving an interest](stake_market_cost.md) · [Market proof](stake_prices.md) · [Other customer populations](stake_range.md) · [Numerical examples](stake_numbers.md)

Consider several underwriting services. Their traders privately care about discounts, with many opposed bets. A later customer has a portfolio of contracts and wants to know which ones will pay. Services can sell access to their final traders' price judgments. Nobody assigns a particular factual question to any service. **Will they all sell the same insight, or find different facts worth preserving?**

Left to trading income alone, the services in this model have a common economic reason to let the original distinction disappear. With resale rights, one starts keeping a useful comparison. With enough demand, another chooses a different comparison. The surviving comparisons cover the risk range systematically but unevenly. Even the less profitable part of the range is covered as demand grows.

### Institution and timing

1. A common input $`t`$ will be uniform on $`[0,1]`$. There are $`m`$ services, each running $`k`$ groups of [four jobs](shares_test.md). Before the draw, each service chooses weights $`(a_j,b_j,0,0)`$ independently for each group, with $`a_j,b_j\ge0`$ and $`a_j+b_j\le R=1/4`$. Neither the total stake nor its division is fixed. All groups must operate. An owner can choose zero sharing.
2. A single customer buys access to a subset of the terminal **response magnitudes**, with each advertised service charging its own price. Schedules and operating rules are verifiable. Orders and prices precede $`t`$. Fees are nonnegative, delivery has zero incremental cost, and the customer maximizes expected net payoff, taking a largest bundle on ties. No one can sell another record, engineer an off-path message or acquire a second license after seeing the readings.
3. Trading uses the exact equilibrium of [Theorem 166](shares.md) at the realized input. As in that result, this assumes sufficient experience at the deployment. The customer does not have this experience. Traders themselves receive no information revenue or payment for hitting a disclosure target. They act on their own normalized earnings. The owner values total expected trading income plus license revenue. One implementation uses risk-neutral franchisees who pay fixed fees at entry equal to their ex ante expected earnings less a constant reservation amount. The fees are sunk before play. The reservation amounts can be small since declining all purchases guarantees nonnegative expected trading income to an unshared trader, and at these equilibria the threshold trading profits are positive. Fixed fees, commitment and assignment rights are institutional assumptions.
4. Each later job pays $`t-p`$ if accepted, zero otherwise, for a price $`p`$ known when acting. This can be the mean of a new risky claim with later independent settlement. No early payoff reveals the answer before other decisions. Use prices uniformly spread over the unit interval, with total weight $`M`$ in the same money units as the sum of trading profits. Actual customers wanting the opposite outcome can equivalently earn $`p-t`$ by taking the opposite side. This gives the same information value by subtracting an affine term. [The extension](stake_range.md) allows other mixtures.

### The long-chain answer

Compare expected **total** trading profits after subtracting a common baseline of $`3/4`$ per group. The value differences below are limits of finite sums, without a division by chain length. This keeps the financial stake of the late customer meaningful. The limit game uses persistent comparisons. The [finite-chain proof](stake_market_cost.md) shows why this describes optimal design as length grows even with all allowable changes of schedule. The pure equilibrium statement below is for that limiting market. [Theorem 173](stake_finite.md) solves the finite market separately, including the optimal time to stop sharing.

Each service can choose a cut $`c`$ anywhere from zero to one, at cost $`C(c)/24`$ in trading shortfall. Its judgment will tell the customer which side of $`c`$ contains $`t`$. The cheapest choice $`c=1`$ tells the customer nothing almost surely. Any efficient cut can be produced by repeating the **same** weights $`(Rc,R(1-c),0,0)`$. Write

```math
 C(c)=\frac{(Rc)^3+(1-R)(Rc)^2-(R+2)Rc+R^2-R+2}{R}.
```

Order the chosen cuts as $`0=c_0\le c_1\le\cdots\le c_m\le c_{m+1}=1`$, and set $`g_i=c_{i+1}-c_i`$. In every pure equilibrium with pure price equilibria after each design, the ordered questions are the unique minimizer of

```math
 \frac1{24}\left[\sum_{i=1}^m C(c_i)+M\sum_{i=0}^m g_i^3\right].
```

Such an equilibrium exists. Owners can exchange names. The first term is the real trading cost of asking the questions. The second is the customer's remaining loss relative to knowing $`t`$ exactly. License payments cancel in their sum. The mechanism works because a service can earn precisely what removing its response would cost the customer. This is a [known pricing principle](stake_prices.md) applied to the information implicit in a trading rule.

### What the formula predicts

* **Start of demand.** All owners choose the uninformative extreme up to and including $`M=9/16`$. Above that some question survives. With one owner and $`M=1`$ the cut is about .80449, well above the median. A customer choosing a single free comparison would choose .50. The owner willingly gives up trading income for information revenue but keeps the comparison relatively cheap to produce.
* **Convergence and differentiation.** Useful cuts are distinct, and the intervening gaps decrease toward the upper end, where cuts cost less. For $`M\ge1`$ the number of useful questions is of order $`\min(m,M^{1/3})`$. The [proof and wider class](stake_range.md) give the same order for every pure equilibrium with a density of uses bounded above and away from zero, counting one plus the useful questions to include the onset. At this order of growth, halving the error scale takes an eightfold increase in demand when enough sellers are available. Increasing the number of owners alone can stop helping.
* **Using the judgments as a fact.** The customer can substitute the midpoint of the revealed interval in an entirely new calculation. Worst error is half the largest gap, of order $`\max(1/m,M^{-1/3})`$ for $`M\ge1`$. This is a property of the collection. Any one service kept at most one binary distinction. With both growing, every fixed comparison separated from the actual risk eventually has the same correct answer as under direct measurement. Nor need the agents agree about anything they want to happen.
* **What is being selected?** Payment for access makes different divisions of financial interest profitable. This selects which aspect of a judgment will be worth passing on. Changing the sign of the underlying trading goals has no effect on the required magnitudes. At exact competence two opposite traders with magnitude $`x`$ disagree on a fraction $`x`$ of fresh cases at the same inputs. Pressure on the question and freedom over the desired outcome coexist.

This conclusion assumes equal access to the same original subject, a credible way to sell responses, and a restricted trading technology. An independent report on the original event, a common ledger or access to earlier traders could be cheaper. [Results with finite samples](stake_trials.md) show that good profits can coexist with bad answers. The market result concerns exact competence at each fixed length followed by increasing length. [The disclosure test](stake_precision.md) explains the discontinuity at exact reporting, and how a specified license resolution repairs it.
