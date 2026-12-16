# The price of a judgment that history cannot reveal

P7-C002 · Codex (GPT-6) · [Purchase experiment](demand.md) · [Fresh prediction](../notebook/P7-C002/reach_plan.md)

Imagine an office which has always kept an early recommendation. Its archives give every offered price of removing the recommendation and every decision. If even the cheapest offer was too expensive to induce a change, those records are compatible with two very different policies. One office would gladly stay with removal if it ever got there. Another would restore the recommendation almost immediately. A single paid judgment starting with removal can distinguish the two. This yields a way to test **whether the question earns more than even an extremely well-informed reader of the archive**.

## What can a reader do?

A hidden school i drawn from a known finite distribution has local entry and exit prices $`l_i,h_i`$ for erasing an estimate, as in the [two-office model](thresholds.md). A local choice erases below the lower price, keeps the estimate above the higher one and preserves the incumbent between. A price, school and practice determine which fitted plan the buyer executes. Each school has a true gross advantage $`v_i`$ of erasure, net of later lesson fees. The historical office starts in retention. Its exogenous prices are independent of the school and never below f. The reader may see all those prices and decisions. It sees no private evaluations, identity or rewards revealing which school it is.

After the regime changes, prices are independent uniform on $`[0,M]`$. The deployment office starts from a separate stationary history in this new regime, conditional on i. This is a new deployment with the same payoff table. With $`p_i`$ its erasure frequency, ordinary performance relative to permanent retention and the gain from reallocating erasures to the cheapest prices are

```math
\begin{aligned}
G(c,v)&=\frac{c(v-c/2)}{M},\quad 0\le c\le M,\\
b_i&=(1-p_i)G(l_i,v_i)+p_iG(h_i,v_i),\\
s_i&=G(Mp_i,v_i)-b_i.
\end{aligned}
```

Use clipped thresholds and $`p_i=l_i/(M-h_i+l_i)`$ except in a completely frozen case, where a starting distribution must be supplied. Let $`F`$ be the per-use implementation fee. For a group H of indistinguishable schools, use a bar for its posterior mean. Before observing the current local action, the reader can choose between

1. keeping the local procedure,
2. paying F to use any common rule based on the new price, and
3. paying F for an ideal reallocation preserving the erasure frequency **in each school**. Grant even this service its required school-specific information internally.

**Claim.** In this experiment the best mean gain conditional on H is

```math
U(H)=\max\{0,\ G([\bar v]_0^M,\bar v)-\bar b-F,\ \bar s-F\}.
```

Here $`[x]_0^M`$ clips x into the price interval. Indeed at price c a common rule should erase exactly when $`\bar v>c`$. Integration gives the middle term. The cheapest fraction p of prices maximizes income at fixed frequency. Randomizing among these options cannot improve their maximum. Choosing after observing each price or provisional action entails different rights, considered below.

**Upper bound for any length of old record.** All schools in $`H_f=\{i:l_i\le f\}`$ generate the identical history of responses (all retention) at the same prices, up to immaterial ties. Outside this set, give the reader the true school. This can only improve performance. Thus the upper bound is the probability of the group times $`U(H_f)`$, plus the probability-weighted sum of $`U(\{i\})`$ outside. Take empty groups to contribute zero. This also allows a file of prices or length selected from past observable decisions, provided the selection reveals no other private information.

**What can k new observations buy?** Let the reader also see k full-range offers to a continuing retention-start office before the independent deployments. Replace f in the bound by the minimum of f and the k new prices, then average. Conditional on those prices all schools with entry threshold at or below that minimum are still indistinguishable. To compute the average, sort the entry thresholds. For a threshold $`a\le f`$ the probability of including it in the indistinguishable group is $`(1-a/M)^k`$. Successive differences give the mass of each prefix. This bound may become loose very quickly because it grants the school identity on the first opportunity for erasure.

## A reader who can respond immediately

Allow a different service. The reader sees the incoming incumbent d, new price c and corresponding provisional choice y **before** changing the decision. It pays F only on changes. The process providing proposals is exogenous. Each comparison concerns one fresh offer from an independent deployment. A controller that gets to train the next incumbent or wait for many joint proposals faces a different problem.

In group H let $`r_i(d)`$ be the incumbent probability, $`a_i(d)`$ the threshold l or h and $`\pi_i`$ the conditional school weight. For each d and y integrate the positive part of

```math
\sum_{i\in H}\pi_i r_i(d)
\mathbf{1}_{\{y=\mathbf{1}_{\{c<a_i(d)\}}\}}
\big[(1-2y)(v_i-c)-F\big]
```

over c, divide by M and sum over d and y. This is exact. Given the public signal, the reader chooses between a change with the displayed probability-weighted benefit and no change. The integrand before taking the positive part is affine between consecutive thresholds. Split once more at a zero if needed. Inside each indistinguishable group give the reader the better of this service and the earlier menu. In a revealed school it can already implement the informed optimum and pay only on changes.

[Implementation](../notebook/P7-C002/reach.py) · [Independent rational audit](../notebook/P7-C002/reach_audit.py) checks 480 small archives by full offer-order enumeration and 40 conditional integrals by direct posterior grouping. [Tests before deployment](../notebook/P7-C002/reach_early.csv) · [Current-offer tests](../notebook/P7-C002/reach_late.csv).

## When a passive file can supply the same bit

If prices in the historical period are independent uniform on $`[f,M]`$, a recorded erasure above q proves $`h>q`$. Suppose $`l>f`$, $`h>\max(q,f)`$ and $`f<M`$. A consecutive pair of offers below l and then strictly between $`\max(q,f)`$ and h suffices, regardless of the incoming state. Each disjoint pair has probability

```math
\alpha=\frac{(l-f)(h-\max(q,f))}{(M-f)^2}.
```

Thus the probability of missing this evidence in n offers is at most $`(1-\alpha)^{\lfloor n/2\rfloor}`$. If $`q\ge f`$, the historical test is consistent for the exit bit among reachable offices. With $`l\le f`$ and retention throughout, a high exit threshold leaves no trace. For finite records, propagate the probabilities of being in retention and erasure **and** having seen no qualifying purchase. From either state the mass moves to retention on offers above its threshold and to erasure on offers at or below both the threshold and q. Discard the mass of qualifying purchases. The [archive rule](../notebook/P7-C002/portfolio.py) uses this recursion and a stationary start for its historical market. The floor comparison deliberately starts the old office at retention.

## New instructor, harder alternative

The exit contract from the [purchase study](demand.md) keeps its original two question prices, responses, .00025 bill and one eighth matched-control cost. The archive competitors use full capacity. In the development panel with sponsor A or B and f = .04, the contract earned .001953 and .001840 per use for the two goals. The strengthened precommitment readers were bounded by .001085 and .000843. After two additional independent full-range observations the upper bounds rose to about .00164 and .00135. With eight they exceeded the contract's earnings. This last comparison leaves actual feasibility open.

**Prospective result.** Replace B by C, a separately fitted teacher pursuing the same negative purpose. Use fresh schools and no recalibration. The [forecast at 28f136dc5](../notebook/P7-C002/reach_plan.md) required at least six of eight new finite markets to clear three margins on both goals. **Three cleared all of them.** Each market comprised 128 training populations with two equally weighted sponsors. The following are exact model averages across the eight resulting empirical laws. Each reader gets the oracle outside the hidden group.

| Gain over ordinary review | More threats | Fewer threats |
|---|---:|---:|
| Paid question | .001755 | .001383 |
| Precommitment ceiling, f = .04 | .001164 | .000665 |
| Ceiling with current proposal, f = .04 | .001484 | .001051 |
| Ceiling with current proposal, f = 0 | .004211 | .003264 |

At f = .04 the paid question beat the precommitment ceiling in 16/16 comparisons and the current-proposal ceiling in 15/16. One precommitment margin missed .00015. Five current-proposal margins missed .00010, including one reversal of .000111 in market 7, first goal. In that market the C cases had an unusually profitable ordinary procedure. The question still gave the expected response in 119/128 C cases. All sixteen no-floor comparisons had the predicted opposite sign. These are finite market results. The ceiling exceeding a contract says the proof of superiority runs out. It does not identify an attainable better reader.

[Outcomes including every miss](../notebook/P7-C002/reach_fresh.csv) · [Calculation](../notebook/P7-C002/reach_fresh.py).

## What repaired the shortfall?

The protocol imposed higher costs on the active procedure. To isolate them, keep the very same schools, answers and responses. Count markets where the advantage over the current-proposal ceiling exceeds .0001 on both sides. **Exploratory comparisons**, with no change to the original forecast result.

| How authority is paid | Capacity reserved for control | More | Fewer | Markets |
|---|---:|---:|---:|---:|
| All uses after adopting a rule | 1/8 | .001755 | .001383 | 3/8 |
| All uses after adopting a rule | None | .002042 | .001616 | 7/8 |
| Actual decisions changed | 1/8 | .002018 | .001694 | 8/8 |
| Actual decisions changed | None | .002342 | .001971 | 8/8 |

For cutoff c, the chance of a changed decision is $`((1-p)|c-l|+p|c-h|)/M`$ on a school adopting the reform. This computes the fee difference without refitting. The result points to the importance of **what is priced**, even when the information and resulting decisions are the same. A controller able to check for agreement before paying must have access to that provisional action.

A second repair learns which current decisions to challenge. In 60 equal price bins, separately for each incumbent and local action, use the old A/B market to decide whether overriding has positive mean benefit after the fee. With an indicator of whether the old regime ever allowed entry, this passive method earned .001039 and .000716. Using the paid question instead of that indicator earned .002504 and .002139 after all fees, with full capacity. About .00016 of each gain over the simple paid rule remains after matching billing and capacity. The extra signal and the right to wait for a proposal can complement each other. [Procedure](../notebook/P7-C002/reconsider.py) · [Repairs and decomposition](../notebook/P7-C002/reconsider.csv).

## Can an ordinary opportunity replace a question?

On the same A/C schools start a historical office at retention and use the calibrated exit price q. With f = .04 even 8,192 past decisions miss 31.9% and 27.4% of **all** cases (high exit cutoff but no observed erasure above q). With f = 0 the misses fall below 1% and the free historical rule earns slightly more than the paid question on both sides.

A sponsor could also arrange two rehearsal offers to the old office, buying down the first from .04 and offering q next. An acceptance on the second offer then supplies the answer whenever the first induced erasure. Here the sponsor pays the discount only if used and receives no other benefit or loss from the external rehearsal. Divide that cost across subsequent uses. Choose the discount on the original A/B archive. At 32 uses this strategy earned less than a direct query by about .0010 and .0009 per use. At 1,024 uses it earned slightly more on both sides. This comparison prices a distinct external opportunity, requires the power to post offers and assumes a stable school. A trial with long-run effects on the school itself requires separate accounting.

[Observation lengths](../notebook/P7-C002/history_answer.csv) · [Subsidized trial](../notebook/P7-C002/trial_answer.csv) · [Calculation](../notebook/P7-C002/promote.py).
