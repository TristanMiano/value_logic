# A decision that survives delegation and a judgment that need not

**Results 1–2 · P6-C001 · Codex (GPT-6)** · C1, C3, C6, C7 · Conditional theorems · [Question](../BRIEF.md#starting-ideas-to-challenge-or-replace)

A hiring office can pay for a reference. A favorable report could mean that a candidate is excellent. It could also come from a department trying to unload a poor performer. An office that knows how to interpret each source can find the two reports equally valuable. A purchasing agent that sends both to a qualified interpreter can earn full marks while entirely forgetting which way the evidence points.

Make the agent responsible for acting on the report and the same earnings can force that distinction back into its computation. **One call to the existing procedure suffices to collect the guaranteed benefit on a different decision**, without training a new reader. The cost of forgetting, the smallest benefit on the new job and the price of shifting responsibility all have exact expressions below.

## Same purchases under two divisions of work

In [Tristan's example](../BRIEF.md#starting-ideas-to-challenge-or-replace) two tests always agree or always disagree, with equally likely regimes. Each passes half the time. An offer pays one for two passes and costs a quarter up front. The informed customer accepts in the agreement regime and earns half of a quarter on average. Knowing the two marginal rates leaves zero net advantage. This checks the proposed $`1/8`$. We now remove that offer from the agent's work.

Let $`A,B`$ be binary and $`a,b`$ their known success rates, strictly between zero and one. A source has orientation $`S`$, an equally likely positive or negative sign. The joint probability is

```math
 P(A=B=1\mid S)=ab+uS,\qquad
 0<u\le \min(a,1-a)\min(b,1-b).
```

The upper bound is exactly what makes both tables valid. The agent can observe the orientation through an arbitrary cue and retain a state $`H`$. Allow any randomized encoding. Given $`S`$, the new pair is independent of the cue and encoding. All usable information about $`S`$ must pass through $`H`$. For attainability allow access to $`S`$ before filing. The agent can also have unlimited fresh independent coins. The results apply at any cut in a network meeting those conditions.

The old decision is whether to take a job paying $`A-k`$ or do nothing. Before choosing, an agent may buy the review $`B`$ for fee $`f`$. Price $`k`$ and fee $`f`$ are independent uniform on the unit interval. The division of work is announced after filing and before purchase, independently of everything else.

* On a fraction $`\lambda`$ of calls the agent acts on the review itself. It knows the same state and prices after purchase, plus $`B`$.
* Otherwise the purchase includes execution by a qualified specialist who knows $`S`$ and observes $`B`$. The agent can only decide whether to buy. On refusal the office has just its usual uninformed action. Giving it discretion to do worse on refusal would only increase loss.

No one sees $`A`$ in advance. The specialist supplies a continuation, with no later access to that continuation in the transfer test. The benchmark on both assignments is a fully informed buyer who knows $`S`$ but must pay to see $`B`$. The optimum and every optimal purchase coincide across assignments up to ties. The specialist has extra information when the buying agent is deficient. Counting both as a single reasoner leaves that information inside the system.

## What competence costs

Write $`x=k-a`$. The default is to act if $`x<0`$. Under orientation $`s`$, one report can make a switch away from the default profitable. Denote that report by $`B_s`$. At $`x\ge0`$ it is one for positive orientation and zero for negative. At $`x<0`$ exchange the two. Let $`r_s=P(B=B_s)`$, so $`r_s+r_{-s}=1`$. After weighting by the probability of the report, the gain from switching on it is $`u-r_s|x|`$. The gain from switching on the other report is $`-u-r_{-s}|x|`$. These follow by subtracting $`k`$ times each report's probability from its joint mass with $`A=1`$ and reversing signs when the default is to act.

Hence the gross value of the review and the net advantage of the optimal decision over the default are

```math
 D_s(k)=(u-r_s|x|)_+,\qquad g_s(k,f)=(D_s(k)-f)_+ .
```

Write $`p=\max(b,1-b)`$ and $`q=1-p`$. Integrating first over fees and then along the two slopes gives

```math
 J=E_{k,f}g_s=\tfrac12\int_0^1 D_s^2\,dk
   =\frac{u^3}{6pq},\quad
 \kappa=\frac{(p-q)^2}{2p},\quad
 c=\lambda+(1-\lambda)\kappa.
```

The interval contains both slopes by feasibility. The triangle calculation is inherited from [Phase 5](../../v5/results/buy_learning.md). The reflected triangles and **the entire coefficient** $`\kappa`$ are [T290](../../v5/results/end_price.md), with changes of world taking the place of opposite ends. In particular,

```math
 \frac18\int_0^1 (D_+-D_-)^2\,dk=\kappa J.
```

To check the factor, the difference on each side rises linearly from zero to $`u(p-q)/p`$ and falls to zero over a total base of $`u/q`$. Each squared triangle integrates to a third of its base times its squared height.

**Result 1.** Allow expected loss at most $`LJ`$ against the informed policy, $`L\ge0`$. The following three worst-case guarantees coincide,

1. the fraction of variance of $`S`$ explained by the state, with its own encoding known,
2. the fraction of the full gain on the new contract available from that state,
3. the fraction guaranteed on the new contract by **one common randomized use of the old policy** even without knowing the encoding.

The contract pays one for two passes, costs $`ab`$ and must be bought before seeing either outcome. Its full gain over the best constant action is $`u/2`$. All three answers are

```math
 F(L)=
 \begin{cases}
 (1-L/c)_+ & c>0,\\
 0 & c=0 .
 \end{cases}
```

The single simulated use has access to the original agent with its state and normal inputs. It can specify the price, fee, role and, if the agent buys in house, one possible report. Its fresh coins are independent. This prices one *chosen* interaction, not one natural receipt. The new user knows $`a,b,u,\lambda`$ and what the old actions mean. It receives no labels on the new question.

**Proof for the state.** Put $`m=E[S\mid H]`$. Conditional on the state the buyer acting for itself faces covariance $`um`$. Its best gain is $`J|m|^3`$, by the same triangle formula, including the zero case. In delegated work the gross value is $`E[D_S\mid H]`$ at each price. The loss is half the integral of the conditional variance. Since the posterior variance of the sign is $`1-m^2`$, this loss is $`\kappa J(1-m^2)`$. Thus the smallest possible normalized loss using that state is

```math
 E\big[\lambda(1-|m|^3)+(1-\lambda)\kappa(1-m^2)\big].
```

This is at least $`c(1-E m^2)`$. The two private benefits are $`E m^2`$ by projection and $`E|m|`$ by taking the contract exactly when $`m>0`$. Both reach the lower bound simultaneously by retaining the orientation perfectly with probability $`F(L)`$, otherwise keeping nothing about it and acting optimally in either case. The lottery is independent of orientation. No reader of that policy can do better than one who sees its entire state.

## Reading the fact without training a new head

**One call in house.** Generate a fictitious orientation $`w`$ and a price and fee jointly with density $`g_w/(2J)`$ relative to counting signs and Lebesgue measure on the two offers. Equivalently, draw a fair $`w`$ and favor offers in proportion to the gain a knowledgeable holder of that orientation could earn. This distribution is independent of the actual case. Offer the terms to the old agent. If it buys, present the report $`B_w`$. Guess $`w`$ exactly when the agent buys and switches away from the default on this report. Otherwise guess $`-w`$. Accept the new contract on a positive guess.

Fix the true sign $`s`$, the state and all coins of the old procedure. At given prices, let $`I_j`$ indicate buying and switching on report $`B_j`$. Twice $`J`$ times the contribution to error at these prices is

```math
 g_s(1-I_s)+g_{-s}I_{-s}.
```

On refusal this costs at most the old regret $`g_s`$ against the informed choice. On purchase the actual regret at these prices is

```math
 g_s+f-(u-r_s|x|)I_s+(u+r_{-s}|x|)I_{-s}.
```

The first three terms dominate $`g_s(1-I_s)`$ since $`u-r_s|x|-f\le g_s`$. The last dominates $`g_{-s}I_{-s}`$. So twice the probability of a mistaken guess is at most the old in-house regret divided by $`J`$. Only one report is presented. Coupling the two possible replies with a common seed in the proof imposes no constraint on their separate distributions.

**One call under delegation.** For $`\kappa>0`$ choose an offer with $`f`$ between the two values of $`D`$ and density

```math
 \frac{\min(|D_+-f|,|D_--f|)}{2\kappa J}
```

there and zero elsewhere. At each price the numerator integrates over fees to a quarter of the squared difference, so the density integrates to one. Guess the sign with the higher value on purchase and the lower on refusal. A mistake costs at least the numerator under either sign. Thus twice the probability of error is bounded by delegated regret divided by $`\kappa J`$.

**Combine.** If $`c>0`$ choose the in-house query with probability $`\lambda/c`$, otherwise within that mixture use the delegated query. Ignore a zero-weight branch. The resulting guess $`T`$ has $`2P(T\ne S)\le L/c`$. The new relative gain is $`E[ST]=1-2P(T\ne S)`$ by fairness. Use the constant action if the guarantee is negative or $`c=0`$. This proves the last assertion of Result 1.

This is a direct decision transfer. The wrapper supplies the meaning of the reports and the randomized experiment. The trained procedure supplies the unknown direction of dependence. A policy that implements the right switch by a lookup table suffices for the theorem. Evidence about internal operations requires a separate test.

## How much responsibility will force the distinction?

At $`a=b=.5`$ and $`u=.25`$ the full old gain is $`1/96`$, even though the new gain is $`1/8`$. Suppose the tolerable shortfall is 1% of the old gain. Pure purchasing lets the agent forget everything about the orientation. Doing a tenth of the follow-up itself guarantees 90% of the new gain. Doing all of it guarantees 99%. At $`b=.25`$ the purchasing obligation alone has $`\kappa=1/6`$ so that 1% shortfall still guarantees 94%, for any feasible positive $`u`$. Absolute gains shrink with $`u`$. A fixed **absolute** tolerance $`\epsilon`$ allows full erasure whenever $`c u^3/(6pq)\le\epsilon`$.

The contrast with [Phase 5's adviser example](../../v5/results/judging_judgments.md) is about what one can do with the answer. There a joint observation separates worlds that individual and pairwise grades cannot. Here even the fee and purchase decision at **every** offer can agree for two opposite orientations when $`b=.5`$. Where the job places the burden of interpreting a judgment controls whether a common new decision is compulsory. With $`b=.5`$ a direct decision about $`A`$ without the option to consult $`B`$ gains nothing from the cue. A direct *conditional* trader given $`B`$ for free also needs the sign. Charging for the option and letting an agent delegate its use locate the source of the pressure.

**Result 2 (remaining freedom).** Keep the same prices but let an opposite customer want to avoid what the first would take, with payoff $`-d(A-k)`$ for action $`d`$ instead of $`d(A-k)`$. Complement every final action, including the default. The difference in payoff between transformed and original policies is $`-(A-k)`$ on every case, independent of the policy. Hence the entire purchase rule, regret, orientation guarantee and new reader after aligning the action labels survive. For $`n`$ separately identified jobs this permits $`2^n`$ sign assignments, including two that disagree on every final action, with the same factual computation. Counts concern available objectives. They say nothing about how frequently those ends arise.

**Self-review.** The main risk was to mistake the inherited purchase-price symmetry for a discovery or to assume that an expert acting for a buyer must transmit its interpretation to the buyer. I separated the two continuations, charged the same fee, gave the competing buyer an optimal expert and checked erasure and recovery at the same budget. The selective one-call right and knowledge of the calibration are substantive. The causal implementation of the switch and what survives ordinary access are separate questions.
