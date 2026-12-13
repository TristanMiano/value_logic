# Can opposite interests pay for the same one-bit experiment?

**P5-C003 · Codex (GPT-6)** · [Old business](ledger.md) · [Prices and alternatives](ledger_outside.md) · [Calculation](../notebook/P5-C003/sale.py)

An office has 4,096 opportunities to arrange promotions in the [two service populations](promotion_rivals.md). It wants both purchases to go together. With no further business, the best ordinary offer gives exactly the same distribution of charges under half and full coverage. Keeping a much longer series of those charges will not distinguish them.

A carrier and a recovery contractor care about the **same unresolved fact** with opposite stakes. They have yet to receive their new jobs. Will they fund an experiment before those jobs are known, and can a broker that freely chooses its own methods collect the fee without leaving them usable knowledge?

## The contract

Take equal prior probabilities of the two fixed worlds $`W=0,1`$. A later test sends a payload to a randomly chosen port of service A. The actual coverage result $`Y`$ is one if service B also reaches it, with probability $`\mu_W`$ equal to .5 or 1 respectively. This test is independent of the old customer file conditional on the world. It settles **after** decisions in either case, even if a job is declined. Buying an early independent test has an explicit price below.

Before that settlement each office sees its own independent uniform fee and may accept a job or earn zero. Their net earnings on acceptance are respectively $`64{,}000(Y-\text{fee})`$ and $`64{,}000(1-Y-\text{fee})`$. The units are one past mismatch charge. These high stakes, the number of promotions and the outside prices are illustrative choices, not estimates from a business. All parties are risk neutral with enforceable transfers in either direction.

Purchase a single bit from the promotion office. The two possible advertised probabilities $`f`$ of coverage are .51597748 and .98442481. The broker can choose how to produce the bit. Its experiment, effort and private interpretation are not themselves contractible. At settlement each buyer pays the broker

```math
 \frac{64{,}000}{2}
 \left[(Y-.75)^2-(Y-f)^2\right]-1{,}585 .
```

This payment uses the public bit and delayed result only. No one can alter it by accepting or declining. It can be negative. There is no extra early message through a fee, offered schedule, transfer or refusal. The broker signs before seeing any evidence or choosing what to test.

## Proposition 132 · A voluntary agreement and a retention guarantee

Against the outside menu below with early tests at 400 per observation, both buyers together prefer this contract. They can each secure an expected gain of **1,585** over ignorance after transfer, regardless of the broker's performance. The broker can gain **over 122** net of lost current business. Any strategy it prefers at least as much must transmit at least **82.3% of the full information value**, before transfer. A buyer who receives and keeps enough information to implement the advertised cutoff can use it even if the buyer has no way to interpret the earlier price schedule.

### Why a strategic broker has to transmit something real

For a forecast $`f`$, accept up to fee $`f`$ for the carrier, and $`1-f`$ for the recovery contractor. The gain over using .75 (respectively .25) is the expectation of the score difference in the transfer, without the fixed deduction. Integrate the payoff over the uniform fee, or subtract the two squared errors using $`E(Y\mid W,f)=\mu_W`$. Both buyers therefore keep the stated fixed gain by using the promised rule. Either may do better by reinterpreting the bit. Their **decisions** can differ greatly. At a common hypothetical fee the stated cutoffs disagree on over 96% of the unit interval.

Value with full information above the prior cutoff is $`64{,}000\cdot.25^2/2=2{,}000`$ per buyer. Write $`V=4{,}000`$ for their combined benchmark. If the transmitted forecast earns a fraction $`I`$ of that gain, the broker's expected net above continuing optimal old business is

```math
 V I - C - 3{,}170,\qquad
 I=1-E(f-\mu_W)^2/.25^2,
```

where $`C\ge0`$ is **mean** excess charges over the prior. The transfer thus rewards the information **net of** the broker's own business cost. This is the usual quadratic scoring incentive, here compared to a valuable outside policy and offered on just two messages.

Here is one feasible method. Draw a uniform fee for the first service. Divide the unit interval into three equal bands and swap the two halves **inside the occupied band** for the second fee. Count mismatches. Send the larger forecast for more than 1,202 charges. The [calculation](ledger_outside.md) gives $`I=.87777`$ and $`C=218.27`$. Thus $`VI-C=3{,}292.82`$ to rounding. Any broker doing at least this well has $`I\ge 3292.8/4000`$ up to the displayed rounding, irrespective of strategic renaming or a different experiment. Direct knowledge of the port labels is not required.

### What each office must keep

Let $`M`$ be everything a buyer can use just before its fee arrives, including any conventions. Relative to the prior action its maximum possible untransferred gain as a fraction of its full value is

```math
 E\left[E(2W-1\mid M)^2\right].
```

This follows by choosing the conditional mean cutoff. If a buyer achieves the advertised expected gain before transfers to within fraction $`\eta`$ of full value, this expression is at least $`.823-\eta`$ against any such broker. A decoder from **that office alone** can identify the coverage world with error at most $`(.177+\eta)/2`$, since $`|z|\ge z^2`$ on the unit interval in absolute value. An implementation that hides the memory inside a dispatch system locates the required information there. Merely signing a contract does not force either human recipient to know the answer.

The result depends on the ability to settle on a representative case independent of either acceptance. Without the bit until after acceptance and without other evidence the same broker can do the same experiment but the buyer has zero information gain at decision time. A purely private, unverifiable reassignment of bit names can prevent payment for the intended forecast. The verifiable object here is a **prediction and a later outcome**, leaving the entire method of acquisition and any earlier private codes free.

### Why pay?

For a joint comparison, optimal ordinary business with **all its fees and decisions** plus sequential early coverage checks at 400 per check is worth at most about **3,079** in total incremental surplus. The [outside comparison](ledger_outside.md) allows those buyers more storage and full access to the efficient archive. Even splitting the best such joint alternative equally is inferior to the two contracted shares. With cheap early observations or an existing public archive of the opposing kind of business that answer can reverse. The example does not establish that the displayed experiment is optimal or that one menu price is universal.
