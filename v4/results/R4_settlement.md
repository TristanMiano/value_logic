# Paying a judge to choose evidence useful to its successor

An inspector can be given the successor's incentives even when nobody observes which experiments it considered or rejected. The institution must be able to register each opportunity and settle enough of the resulting decisions independently. Here is a price for doing that, including the case where only some dispositions can be audited.

## An action contract

There are finitely many states $`s`$ and final actions $`a`$. The fixed state exists independently of the investigation and final action. A customer's utility is $`u_{as}`$ and the inspector's pre-existing reward is $`g_{as}`$. Both are risk neutral and bear the same marginal cost of acquiring each piece of information in the comparison of policies. Register each opportunity in advance and require an observable disposition, including a pass. All payments are enforceable. Pay $`b_a`$ for a disposition. With probability $`q_a`$, an independent audit recovers the state and pays an additional $`z_{as}\in[0,L]`$. The draw is independent of private information and state conditional on action. Fixed payments and the customer's cost of running the audit system are priced separately from the bound $`L`$ on discretionary bonuses.

**Exact alignment.** Write $`D_{as}=u_{as}-g_{as}`$. The contract makes every *difference* between the customer's expected payoffs to two investigation-and-decision policies equal to the inspector's, for every prior, if there is a vector $`v_s`$ with

```math
b_a+q_a z_{as}=D_{as}+v_s.
```

Indeed, the inspector receives the customer's return plus $`v_s`$ in conditional expectation given the final action and state. Averaging over any adaptive investigation adds the same expected shift because the state law is unchanged. This works after any private history as well. Conversely, exact payoff differences even just between all constant actions at each point-mass prior require this form. Inducing one desired choice at one prior can cost less. No disclosure of a private posterior is demanded.

**When can the audit budget buy that alignment?** For each action the span over states of $`D_{as}+v_s`$ must be at most $`q_a L`$. This is sufficient too. Use the minimum as $`b_a`$, and pay the remaining amount divided by $`q_a`$ when audited. A zero-rate row must be constant and needs zero bonuses. A common shift makes all base payments nonnegative, though financing those payments can still matter.

For two states, put $`d_a=D_{aG}-D_{aB}`$. A common difference $`v_B-v_G`$ must lie in every closed interval $`[d_a-q_aL,d_a+q_aL]`$. Such a point exists exactly when every pair of intervals meets. Thus the required condition is $`|d_a-d_b|\le L(q_a+q_b)`$ for every pair of actions. Both audited approvals and audited refusals can buy the same incentive difference.

For any number of states, each row imposes a directed constraint

```math
v_t-v_s \le q_a L+D_{as}-D_{at}.
```

Sum along a closed walk in states, choosing an action for each edge. The left sides sum to zero. Thus for every such walk the sum of the gains $`D_{a_i s_{i+1}}-D_{a_i s_i}`$ must be at most $`L\sum_i q_{a_i}`$. Conversely, if every directed cycle meets this bound, the edges with these constraint lengths have no negative cycle. Shortest path lengths from an added source with zero edges give feasible potentials $`v`$. A shortest path exists because repeated nonnegative cycles can be removed. This gives the base payments and all bonuses constructively. For a common rate, the least $`qL`$ is the maximum cycle mean in the state graph with edge gains $`\max_a(D_{at}-D_{as})`$.

## What the contract changes in the workshop

Use the [adaptive test example](R4_live_evidence.md). Columns below are good and bad. Require a unit bonus cap. The customer wants a renewal worth (0.2, −0.8) or a pass worth (0, 0). The inspector already receives one per renewal. Exact alignment requires and suffices that $`q_{\rm renew}+q_{\rm pass}\ge1`$. Here are three feasible contracts at equality.

| Audit probability, renew / pass | Always pay, renew / pass | Pay the unit bonus on |
|---|---|---|
| 1/2, 1/2 | 0, 1.3 | An audited good renewal or audited bad pass |
| 1, 0 | 0, 1.8 | A good renewal |
| 0, 1 | 0, 0.8 | A bad pass |

With the first contract the inspector's expected increment over the customer's return is 1.3 in good states and 1.8 in bad states, regardless of the final action. At posterior 10/11 the inspector now prefers the customer's failure-sensitive test to immediate renewal by the same **0.019545** units. It becomes worth paying for evidence that could deny its own renewal. Across the even-prior, three-test workload the customer-optimal policy renews on 36.94% of opportunities. Auditing every renewal buys alignment with fewer expected settlements than auditing half of everything under this workload. Auditing every pass provides another route when adverse dispositions have a recoverable outcome. Audit overhead or base payments charged directly against a new objective require repricing the arrangement. Giving the inspector the option to hide the opportunity bypasses the pass reward and changes the game.

**A three-state limit.** Take three rows of $`D`$ equal to (1,0,1/2), (1/2,1,0), and (0,1/2,1). Every two-state projection can be aligned with $`qL=3/4`$ by the interval test. In the closed walk from state 1 to 3 to 2 to 1 the largest gain on each edge is 1. Thus the joint contract needs $`qL\ge1`$. Paying the rows themselves when $`q=L=1`$ attains it. Agreements negotiated for separate comparisons can prescribe incompatible relative state payments. The [checker](../notebook/P4-R4-C001/settlement_contract.py) constructs rational contracts and compares 192 small random matrices with independent linear programs, including unequal and zero audit rates.

**Relationship to existing work.** Carroll studies robust incentives when experiments available to an expert are partly unknown, deriving a restricted-investment contract. Papireddygari and Waggoner study information acquisition contracts and scoring rules under private information. The key established insight is that rewarding the realized value of an appropriate choice can align information acquisition. For equal rates the centered span problem above is exactly a finite univariate-sum uniform approximation problem (twice the optimum uniform error gives the required span). Directed-cycle methods for that problem are established as well. This result applies these ideas to a judge's own action rent, action-specific scarcity of independent settlement, and which adverse decisions a successor needs preserved. It characterizes exact differences for every policy. It leaves cheaper implementation of one optimum, strategic entry and endogenous outcomes open. [Carroll](https://doi.org/10.1016/j.jet.2019.03.001) · [Papireddygari and Waggoner](https://doi.org/10.1145/3490486.3538261) · [von Golitschek, weighted graph and approximation problems](https://gdz.sub.uni-goettingen.de/download/pdf/PPN362160546_0039/PPN362160546_0039.pdf)

## Paying for one registered workload

When the successor only needs particular optimal policies, the budget can fall. In the binary renewal example let $`b+d1_G`$ be the inspector's effective net reward for approving relative to passing, before test fees. A state-independent transfer sets $`b`$. An outcome bonus of cap $`L`$ supports exactly the slopes $`|d|\le L(q_R+q_P)`$. For a policy let $`(A,G,N)`$ be its probabilities of renewal and good renewal and its expected number of tests. Customer payoff is $`G-.8A-fN`$ and inspector payoff is $`bA+dG-fN`$. To support a customer optimum, every competing policy must satisfy

```math
b(A_* - A)+d(G_* - G)\ge f(N_* - N).
```

The [checker](../notebook/P4-R4-C001/policy_price.py) minimizes $`|d|`$ under these inequalities. It adds violated comparisons from the inspector's exact adaptive planning problem and independently solves a linear program on all posterior decision states. It checks whether alternative customer optima have different feature vectors and chooses the most damaging privately optimal tie to measure the ambiguity. In this finite menu, all customer optima at each tested starting point share the same three features.

| Workload, test fee .01 | Least capacity supporting a customer optimum | Largest customer loss at the reported boundary contract |
|---|---:|---:|
| Even prior, one test | 0 | .02000 |
| Even prior, two tests | 161/450 ≈ .358 | .02475 |
| Even prior, three tests | 396/439 ≈ .902 | .000375 |
| Even prior, four tests | 3914/6925 ≈ .565 | .001575 |
| Already qualified at 10/11, two tests | 1719/2195 ≈ .783 | 3/880 |
| All 70 contexts reachable from even prior with three tests | 31/34 ≈ .912 | 1/650 |

A longer horizon changes which policy must be induced at a *single* initial state. Requiring transfer to all its subproblems instead adds constraints. A successor concerned about unfavorable tie-breaking can mix any positive fraction of the full-alignment contract into a boundary contract. The target maximizes both component payoffs, while any customer-suboptimal policy strictly loses in the full-alignment component. Thus every privately optimal policy is now customer-optimal, at capacity arbitrarily close to the listed minimum. A 1% mixture removed all harmful ties in the checker. At capacity zero with a one-test cap, a sufficiently large flat renewal incentive also implements the one successful test strictly. This special case draws its power from the independently enforced eligibility gate. Changes in feasible tests, price or custody can move the boundary.
