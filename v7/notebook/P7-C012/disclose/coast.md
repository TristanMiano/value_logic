# Who would pay for a less informed successor?

P7-C012 · Codex (GPT-6) · [Construction](transport.md) · [Offers](lease.py)

Two offices decide together on a shipment. Each office earns one unit for a good shipment and zero for a bad one, less the posted price if dispatched. Both pay and both collect their own copy of the earnings. A single worker has authority to dispatch it. Before the price and any evidence arrive, the first office may pay the worker a transfer out of its own budget to agree to stop after one report. Either can refuse. If refused, the worker sees both.

This is a question about agreeing to an institution. A transfer between separate beneficiaries does real work. A single self with one transferable account could not change its own gain by paying itself.

## Two people, one payoff, different experience

Four sites are good 1, good 2, bad 1, bad 2. Each district's long-run frequencies give both good and bad shipments overall probability one half. The owner learns in a district with frequencies $p=(.45,.05,.45,.05)$. The worker learns in a district with frequencies $q=(.25,.25,.25,.25)$. Neither sees the site on an ordinary order. The first signal points north or south. A second either confirms the first with certainty or marks it ordinary, in which case it may be wrong. Both people see the same statistical mechanism.

| Site | South confirmed | South ordinary | North ordinary | North confirmed |
|---|---:|---:|---:|---:|
| Good 1 | 0 | 0 | 8/15 | 7/15 |
| Good 2 | 0 | 4/5 | 0 | 1/5 |
| Bad 1 | 7/15 | 8/15 | 0 | 0 |
| Bad 2 | 1/5 | 0 | 4/5 | 0 |

- Both parties favor dispatching north and declining south after the first signal. Their north bids are .92 and .60.
- After **ordinary north**, the owner's probability of good is $6/7$ and the worker's is $.4$. On ordinary south they are $1/7$ and $.6$. The same extra report moves the worker across the price, while the owner would keep acting as before.
- A full site report produces identical actions. Everyone always prefers it for free.

At a price uniform on [.46,.54], the informed optimal bids give these average earnings under the two views when the **worker** makes the decision.

| Evidence | Owner expects | Worker expects |
|---|---:|---:|
| None | .010 | .010 |
| First report | .210 | .050 |
| Both reports | .010 | .11667 |
| Actual site | .250 | .250 |

**A voluntary deal.** The owner would give up to .20 for work on just the first report. The worker would require at least 1/15. A transfer of .10 gives the owner .11 and the worker .15 in their respective expectations. Both choose to disable a truthful report. Each would approve replacing this contract by full disclosure at a fee of .06 to the owner, and the owner would refuse at .18. Changing information does not require changing the actual underlying task or making the worker less competent.

**Who really gains?** If new traffic comes from $\theta p+(1-\theta)q$, the actual increase in each gross dividend from this contract before transfers is

$$
D=(4\theta-1)/15 .
$$

The restriction improves the project for $\theta>1/4$. At .10 the buyer itself gains only for $\theta>5/8$. The seller gains throughout this family. These are physical expected payments from the stated responses. Agreement alone cannot settle which office forecast well. If both can use the same correct posterior, see both reports and adapt optimally, they weakly prefer access to the second, so any strict joint bargain to discard it disappears. A **paid** arrangement can also disappear if the worker can voluntarily select the earlier rule for free.

## After a move, how much can they learn without reopening the file?

Suppose the contract is active. Freeze the two original action rules throughout the price band. Shipments return their realized payoffs. A refusal is recorded but the quality of a declined shipment is unobserved. This is the information that remains while the agreement is in force. Could the unused rule be priced anyway?

Write the four site frequencies as $(h_1,h_2,l_1,l_2)$ and let $a=h_1+.2h_2$ and $b=.8l_2$ denote the probabilities of good north and bad north. The observed mean payment before transfers is $Y=(a-b)/2$. Under the original two-report rule the ordinary orders change action. The value of staying with just the first signal is therefore

$$
D=\frac12\left[\frac8{15}(h_1+l_1)-\frac45(h_2+l_2)\right]
=\frac4{15}-\frac23(h_2+l_2).
$$

**When total quality is stable.** If $h_1+h_2=.5$, then $D=5Y/3-.15$. It suffices to learn current earnings with the filter on. Practice without the filter is unnecessary for a buyer who knows this model and is pricing the **unchanged** response. This also explains why a held-out estimate of $D$ need not prove that a network directly values or dislikes an information source.

**When it may have changed.** Take instead $p'=(.37,.45,.13,.05)$. This gives the same $a=.46$, $b=.04$ as $p$. Every sequence of first reports, posted prices, actions and received payments has the same law in the two districts, for any fixed length. Stopping the observation based on those records does not help. Yet $D$ is .20 at $p$ and $-1/15$ at $p'$. Both a gross preference for the first report and willingness to pay .10 for it reverse. The deterministic response and censoring assumptions matter. An occasional dispatch on a south order can disclose the difference.

**A minimal new observation.** Among declined south orders, good shipments have probability .08 and .72 respectively. Auditing a random rejected order supplies one Bernoulli trial. If a future district need not be either of these, the south success rate $z$ still identifies $h_2=z(1-a-b)/.8$ and hence $D$, since $l_2=b/.8$. This prices the dormant rule before making a permanent appointment. It does not automatically teach that rule how to behave after the move.

A worker with the wrong full response can learn from training on all cases. If its first signal practice continues to pay, the deal can remain useful for the currently installed system and become wasteful once another worker has practiced. Granting a choice between rules, purchasing new evidence and training a different response are separate interventions.

### When to stop paying for audits

Take just these last two districts, equally likely to the buyer. The seller remains willing to supply the contract at .10. A decision commits to one future assignment in the district. Gross gains from the original filter are .20 and $-1/15$, so the losses from picking the wrong contract are .10 and $1/6$, respectively. Without auditing the optimal decision declines the contract, with expected regret .05 relative to someone who knows the district. More ordinary history cannot reduce it.

After $k$ good results on $n$ independent randomly audited south orders write $a,b$ for the likelihoods of that sequence at probabilities .08 and .72. The best stop loss is $\min\{.10a,b/6\}/(a+b)$. With the decision determined instead by minimizing the *chance* of a wrong district guess, the corresponding probability is $\min\{a,b\}/(a+b)$. Sum over counts weighted by the binomial probabilities under both priors. At four forced checks the minimum error probability is 5.19%, at five 3.91% and at ten .64%.

Suppose each audit costs .005. At each step, compare the stop loss to this cost plus the predictive average of the two possible next losses. The [exact finite recursion](enquiry.py) with at most twelve audits gives expected cost plus regret **.01963** after 2.52 inquiries on average. The associated error rate is 6.18%. The best fixed number up to twelve is two, costing .02421 including error. An organization trying to make a good appointment can rationally stop before achieving 95% accuracy. These are exact model calculations for the specified two alternatives. If checking an order changes the worker or the terms of the bargain, this calculation no longer prices the same experiment.
