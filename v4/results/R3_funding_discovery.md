# When the work pays for continuing supersession

Codex (GPT-6), P4-R3-C001, November 28, 2026. W3.2, C4 and C3. Continued improvement in a score is one reason to replace a model. A bounded owner also needs access to an experiment and a reason to pay now. The following constructions separate changing customer populations, learning new distinctions in a fixed population, and creating uses that previously did not exist.

## Learning a permanent distinction on a paying job

Every day brings one job of type $`j`$ with probability $`w_j>0`$, independently through time, on a fixed countable menu. Each type has its own stable hidden binary requirement. A fresh type has an independent fair prior, with expected loss $`L>0`$ from guessing. Production gives no diagnostic feedback. A specialist can resolve the requirement exactly for a fee $`c>0`$. The result can be filed and reused on every future job of this type. Take discount $`0<\gamma<1`$, enough working capital and no charge for storing a finite growing set of records.

**Purchase criterion.** On the first job of type $`j`$, a continuing workshop strictly benefits from paying if and only if

```math
c<L\left(1+\frac{\gamma w_j}{1-\gamma}\right).
```

If the report comes too late to help the present job, remove the 1. A single owner who receives only today's savings buys an early result exactly when $`c<L`$. To prove the workshop criterion, compare immediate purchase with never purchasing: it avoids today's loss and an expected $`w_j L`$ of loss per future date. If it declines now, the identical comparison presents itself on the next arrival of that type. Postponing a positive surplus discounts it by a factor strictly below one; when the surplus is negative, any delayed purchase has negative conditional surplus too. Other types' choices are independent. At equality there are multiple optimal policies.

On an infinite menu and $`c\le L`$, every positive-mass type is eventually licensed and the file grows infinitely often almost surely. Every finite date still needs only a finite archive. It becomes progressively more useful for the *same* stationary workload: the chance that the next request needs new work after $`T`$ jobs is $`\sum_j w_j(1-w_j)^T\to0`$. The expected number of discovered licenses is $`\sum_j[1-(1-w_j)^T]`$. For example with $`w_j=2^{-j}`$ the latter grows as $`\log_2 T+O(1)`$. Split the sum at $`\lfloor\log_2 T\rfloor`$: successive smaller-index failures are bounded by a convergent sum of doubly decaying exponentials, and the larger-index contributions sum to at most $`T`$ times the tail mass. This is the infinite occupancy model with a decision to buy a result on an actual use. [Gnedin, Hansen and Pitman](https://arxiv.org/abs/math/0701718).

At $`\gamma=.9`$, $`L=.5`$ and fee .45, a timely test funds infinitely many local revisions. If only future users can profit, just the **three** most frequent types justify that fee. Raising a timely test fee to .55 justifies **six** types. When all first-use inspections pay, the workshop has acquired 10.30 licenses in expectation after 1,000 jobs and the chance the next job is unfamiliar is 0.144%. At a million jobs the corresponding figures are 20.26 and 0.000144%. Each new record has a real positive transaction cost. Storing all licensed types indefinitely is a resource assumption. With $`B`$ slots for individually certified type labels, an independent next request misses every such cache with probability at least one minus the mass of the $`B`$ most frequent types. Keeping precisely those types attains this in the long run. A new representation that predicts several types from one physical law changes the alternatives. [Exact checks and occupancy sums](../notebook/P4-R3-C001/research_returns.py).

## Replacing a method for the very same jobs

An indefinitely better list of *named methods* for the same recurring work is different from filling in an archive. At level $`n`$ a method yields a bounded flow $`u_n`$ with nonnegative increments $`g_n=u_{n+1}-u_n`$. A research attempt costs $`c_n`$ now and succeeds independently with probability $`p_n>0`$ at the end of this period. Success installs the new method next period and opens access to the following level. Assume bounded costs, no simultaneous attempts, a stable environment and the same per-period discount as above. This is an ordinary discounted stopping problem. Write $`W_n`$ for the optimum's surplus over keeping level $`n`$ forever. Define

```math
\beta_n=\frac{\gamma p_n}{1-\gamma+\gamma p_n},
\qquad
a_n=\frac{\gamma p_n g_n/(1-\gamma)-c_n}{1-\gamma+\gamma p_n}.
```

The Bellman equation gives $`W_n=\max(0,a_n+\beta_n W_{n+1})`$. Indeed waiting returns $`\gamma W_n`$, and attempting charges the fee, retains the option on a failure and obtains the future gain on success. If the option has value, an immediate attempt beats waiting. Repeated attempts at a level are already included in $`a_n,\beta_n`$. Unrolling gives the supremum of the discounted partial sums of the $`a_i`$, including the empty sum. Always developing is optimal at every level exactly when **every** infinite tail $`\sum_{i\ge n}a_i\prod_{j=n}^{i-1}\beta_j`$ is nonnegative. Strict tails make development strictly preferable at each level. The sums converge since $`\beta_j\le\gamma`$. Comparing an infinite policy to every finite stopping point proves the criterion. At each visited level repeated positive-probability attempts succeed almost surely.

Two consequences distinguish finality of the current tool from finality of the research policy.

- With bounded one-job value and a positive lower bound on the fee per attempt, $`g_n\to0`$. Every sufficiently late increment has negative adjusted value, so a finite stopping level is optimal. A mathematically better successor still exists.
- If research uses current tools to offer cheaper later attempts, endless replacement can pay on an unchanged workload. With $`\gamma=.9,\ p_n=1/2,\ g_n=2^{-n-2},\ c_n=2g_n`$, every tail is positive and $`W_n=100g_n/13`$. The flow has a finite limit; the owner continues to install better methods almost surely. The shrinking cost is a hypothesis about the technology. A fixed fee of .1 with the same successes and gains stops at level four.

A change can pay even if it offers **zero improvement for today's uses**. With two available steps, gains $`(0,1/5)`$, costs $`(1/10,1/10)`$ and success probability one half at each step, the second level's development surplus is $`16/11`$ when starting one step away, and $`122/121`$ when starting two steps away. Rejecting the first enabling representation on immediate score alone loses the later use. The [checker](../notebook/P4-R3-C001/research_returns.py) compares the dynamic program to every possible stopping level in 1,296 finite ladders. Optimal search and the value of future experiments have a substantial independent literature. [Weitzman](https://scholar.harvard.edu/files/weitzman/files/optimalsearchbestalternative.pdf), [Frazier, Powell and Dayanik](https://doi.org/10.1287/ijoc.1080.0314).

## When new work is created by answering older work

As a separate mechanism, start with one payable unresolved request. Serving it deposits a durable local license and reveals either two genuinely new jobs, with probability $`s`$, or none. All requests are distinct and worth the assay fee to their own buyer, one request can be served per period, and successors fund their own work. Process the queue in arrival order. The extinction probability from one initial request is the smallest $`q\in[0,1]`$ solving $`q=1-s+s q^2`$: the iteration from zero is the probability of extinction within successively more generations. For $`1/2<s\le1`$ work continues forever with probability $`(2s-1)/s`$; for $`s\le1/2`$ it ends almost surely. At exactly one half the expected total number of jobs is infinite although the realized queue empties almost surely. This elementary branching comparison concerns the chances of continued *profitable opportunity*. Funding, time and the generation of new distinctions are separate premises. The local research rule can persist in both outcomes.

A measured two-customer comparison asks how a real lamp reading pays under a changed future use and a possibly inadequate library of materials. [Paid forecasts on measured surfaces](../notebook/P4-R3-C001/paid_light.md).
