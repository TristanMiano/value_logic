# Cheap checks teach the archive. Intermediate prices make people remember.

**P5-C002 · Codex (GPT-6)** · C1, C2, C3 and C7 · [General theorem](public_learning.md) · [Error per unit of payoff](fact_graph.md) · [Detailed calculation](repeat_proof.md)

A previous judgment predicts a new performance. A continuity business wants to find reusable work. A change business wants to find cases in need of revision. Either can pay for a check that settles whether the earlier judgment transferred. Which of them will pay after the results are public and everyone has learned from them?

## A running example with no informational reward

There are two persistent environments. In H a past grade repeats with probability $`h=3/4`$. In L it repeats with probability $`l=1/4`$. Every grade considered alone is a fair sign. Draw the old sign fairly and multiply it by an independent sign positive with the stated repeat probability to get the new grade. A matched pair identifies a repeat. Outcomes are independent over cases given the environment. An independent assignment study could check the repeat frequency.

An equally likely customer of either type arrives each period. Both see the common file of settled checks, including all the previous acts. They choose whether to use a review of a fresh case. Payment buys the right to the particular use and a verified comparison afterward. Only reviewed cases enter the file. A continuity firm earns one on repetition and zero on change. A revision firm earns one on change and zero on repetition. A review costs $`c`$ either way. Abstention earns zero. Equivalently give an abstainer $`c`$ and a user its gross payoff. This puts payoffs in $`[0,1]`$. Start with equal prior odds between H and L.

At posterior probability $`t`$ of H, the repeat prospect is $`m=l+(h-l)t`$. A continuity customer orders the check when $`m>c`$, a revision customer when $`1-m>c`$. A tie permits either action. This is a judgment about whether to commission a judgment. Neither customer benefits from making a forecast report.

For $`l<c<1/2`$, **at least one group strictly wants to test after every history**. Thus their own uses produce an indefinite supply of independent comparisons. At full knowledge of the environment their decisions always disagree. If each type were forced to follow the other's act, average loss would be $`(h-l)/2=1/4`$ per opportunity. The customer interested in change pays exactly when the other would prefer to stop. With only the continuity business the process can permanently stop after a sufficiently disappointing early run. The same happens in reverse for the other business alone.

## How much is the fact worth in each place?

Use the [error price](fact_graph.md), the smallest long-run average shortfall in payoff per unit of persistent probability of mistaking H for L or conversely. Compare with the best use of the same evidence at the time. For instance a price of .15 means that keeping the error at .10 costs at least .015 per opportunity in the limit. A higher price means a stronger obligation to learn. Write $`a=c-l`$, $`b=h-c`$ and $`d=b-a=1-2c`$.

**Proposition 64.** In the interior range above, the following prices are sharp. Each row can be attained, even out to one-half error. The policy attaining one row need not attain the others.

| Possible place to read the fact | Equal priors, only outcomes of actual business | Equal priors, allowing a designed public file at the start |
| --- | ---: | ---: |
| Public history | $`d`$ | $`d`$ |
| Whole rule for the next customer | $`\min(d,a)`$ | $`\min(d,a)`$ |
| One specified type's decision | $`\min(d,a/2)`$ | $`\min(d,a/2,(b^2-a^2)/(2b))`$ |
| How many of the two types would order, without their identities | 0 | 0 |

The full rule has its strongest obligation at **$`c=5/12`$**, where the price of an error is $`1/6`$. One customer's decision peaks at **.45** if all evidence comes from business. With a designed initial file the peak shifts to **$`(4-\sqrt5)/4\approx .441`$**. The archive benefits from cheaper checks throughout this range.

**Why the curves differ.** Concealing the environment from the archive requires keeping checks out of the record. With equal priors that means forgoing $`1/2-c`$ per case to sustain error $`1/2`$. Concealing it from a rule can be cheaper. Always order both kinds of checks. The archive learns, and the office wastes $`c-l`$ on the less useful half of its assignments. To conceal it from a particular customer, one can keep only that type buying all the time. A designed file also lets the office create just enough doubt to justify a refusal among some members of the population. Without such a file the posterior odds are restricted to powers of three. [The proof](repeat_proof.md) shows why arbitrary adaptive policies cannot improve these prices.

**At $`c=.4`$** the archive, the whole rule, one type's act and the count have respective prices **.20, .15, .075 and zero**. A procedure that loses .003 per case on average can leave asymptotic error up to .015, .020, .040 or .50 in those four places. These are worst-case feasible errors for the indicated observations. They permit opposite goals to persist even as both types' decisions become individually informative about the same fact.

## What is doing the work?

- **Very cheap checks.** At $`0\le c\le l`$, using both services all the time is optimal and the private obligation disappears. The archive still learns. At $`c\ge1/2`$ both can decline on the balanced prior and the archive itself can stay ignorant. At equality this depends on how ties are resolved.
- **Freedom to change use.** Let either customer turn its order around and gain from the opposite outcome. At $`c<1/2`$ even one type then always has a strictly worthwhile use. The settlement record can grow without diversity of customers. An informed customer must choose the right orientation, even when the decision to buy is constant. Diversity of *available uses* can therefore do the work of diversity of ends. A joint operator with the same rights can reproduce the evidence.
- **Coverage and conflict.** If either customer becomes very rare, the recovery rate can be poor even while the long-run graph still separates the worlds. If one disappears entirely, a self-confirming refusal becomes possible. No mechanism for selecting or changing the underlying goals is assumed in this calculation.
- **Direct registry.** An independently settled pair on every job would make the archive accurate faster, if available at comparable cost. The additional fact here is that private demand itself can keep the relevant records coming, without an outsider buying a pilot or rewarding reconstruction.

[The first opposed-learning result](opposed_learners.md) compares learning rates for teams facing outside prices, against an oracle that already knows the adviser. Here competence is relative to today's evidence. The different prices for persistent ignorance say **how much of that endogenously produced evidence each successful decision has to use**.
