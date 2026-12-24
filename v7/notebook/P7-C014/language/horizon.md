# When the price of learning a reason is an entire future

P7-C014 · Codex (GPT-6) · [The buyer and the unknown code](value.md) · [Earlier ecological observation](../ecology/look.md)

An exception occurs once in $k$ days on average. Suppose even the cheapest inspection takes a fixed positive fraction of what a daily inspection is worth to an expert. A beginner sees no immediate use for it, yet can choose to invest in becoming an expert. **How patient must a buyer be to question a habit sustained by almost universal usefulness?**

At a constant low fee, an effective future of order $k$ days can be enough. With the same cheapest fee and a smooth market in which bargains are rare, the buyer may need a future of order $k^2$. Below the threshold the buyer keeps paying for the obsolete practice on every exceptional day with rent below .50, indefinitely across careers however long we watch. Above it the same buyer will start paying to discriminate the exceptions and eventually act differently on them when consulted. Nobody's underlying interest in using the practice has changed.

## Threshold law

Keep the [same decisions and feedback](value.md). Prices of inspection are iid, independent of demand and everything previously observed, with lower endpoint $c_k=\lambda/k$, $0<\lambda<5/8$. Require $\Pr(c_k\le C<c_k+\delta)>0$ for every $\delta>0$. Write

$$
B_k=E[(z_1-C)_+],\qquad h=\frac{\beta}{1-\beta}.
$$

$B_k$ is the net daily value of access to inspection once the names have been learned. $h$ is the total effective weight of days **after** today. Let $h_k$ be the infimum weight at which the optimal beginner finds it worthwhile to pay for any inspection. Then

$$
\lim_{k\to\infty} h_k B_k=\lambda .
$$

The law allows the price distribution to change with $k$. The value for a competent user of the right to inspect carries almost all the required information about that distribution.

**Examples.**

- Constant inspection fee $\lambda/k$ gives $h_k/k\to\lambda/(5/8-\lambda)$.
- Uniform on $[\lambda/k,1/2]$ gives $h_k/k^2\to\lambda/(5/8-\lambda)^2$.
- Suppose $C=\lambda/k+Y$ where the distribution function of the nonnegative excess $Y$ is asymptotic to $a y^\alpha$ at zero, $a>0$, $\alpha>0$. Then
$$
\frac{h_k}{k^{1+\alpha}}\longrightarrow
\frac{\lambda(1+\alpha)}{a(5/8-\lambda)^{1+\alpha}}.
$$
Integrate the distribution function of $Y$ up to $z_1-\lambda/k$. That is the gain $B_k$. The uniform example has the same result by direct integration.

**Proof, the profitable side.** Inspect once at a sufficiently attractive offer, ignore the answer in today's decision, and if the exception is encountered use the now known code forever. Otherwise do nothing more. This earns an expected continuation gain of $h B_k/k$ on an inspection. Hence any $h B_k>\lambda$ makes inspection profitable on a set of positive probability. The decision to begin is monotone in patience. For example, an impatient policy with positive expected surplus can be simulated at any larger discount by randomly stopping after each day with the right independent hazard, returning to the unassisted order thereafter.

**Proof, why clearing ordinary names cannot substantially advance the threshold.** Bound *any* policy. Stop the preliminary period when an inspected exception identifies the answer, or ordinary clearances have brought the number of remaining possibilities down to $r=\lfloor\sqrt{k}\rfloor$. Include the last inspection in the preliminary period. Let $N$ be the expected discounted count of inspections in it. Until exit each inspection gains at most

$$
z_{r+1}-\lambda/k,\qquad k z_{r+1}\longrightarrow 0
$$

on today's choice. Even if the policy selects the cheapest possible day, the name and need are independent of the offer. No gain over the blind policy is possible on days without inspection. Upon either exit the remaining gain measured from the day of exit is at most $hB_k$, since immediate knowledge of the full code dominates any further education.

The expected discount weight of exits by diagnosed exceptions is exactly $N/k$. Let $q$ be the expected weight of exits by clearing enough ordinary names. For each $m$ from $k$ down to $r+1$ let $N_m$ count, in discounted expectation, the preliminary inspections with $m$ candidates. The expected weight of ordinary transitions out of that state is $(m-1)N_m/k$. Every exit by ordinary clearances requires one such transition at every level, with a discount factor at least as great as at exit. Therefore

$$
q\le\frac{(m-1)N_m}{k}
\quad\text{for every level},\qquad
q\le\frac{N}{k\sum_{j=r}^{k-1}1/j}.
$$

This includes buyers who change their inspection frequency in response to all the cleared names. There is an even sharper version below. The policy's total gain is at most

$$
\frac Nk\left[kz_{r+1}-\lambda+
h B_k\left(1+\frac{1}{\sum_{j=r}^{k-1}1/j}\right)\right].
$$

For any fixed slack below $\lambda$ this is negative whenever $N>0$ and $k$ is sufficiently large. Together with the profitable side this proves the limit. ∎

**Finite version.** One can set $r=1$ by charging the actual current benefit of inspection at each level. The expected discounted number of exits from level $m-1$ is $(m-1)N_{m-1}/k$. Each requires a prior ordinary transition out of $m$, of total expected weight $(m-1)N_m/k$. Hence $N_2\le N_3\le\cdots\le N_k$. The sequence of benefits $z_2,\ldots,z_k$ moves the other way. Their average weighted by counts cannot exceed the ordinary average $\bar z$ (sum pairwise products of opposite differences). The final ordinary clearance has expected weight $N_2/k\le N/[k(k-1)]$. Repeating the bound now gives

$$
(\lambda-k\bar z)\frac{k-1}{k}\le h_k B_k\le\lambda .
$$

Since $k\bar z=O((\log k)/k)$ by the displayed one-day formula, this alone proves the limit with an error bound. It avoids a need to approximate long careers by a continuum of unobserved names.

If optimal inspection begins, then the initial value $V_k$ is strictly positive. With any smaller shortlist the buyer could ignore what was learned and do at least as well, so the value stays positive. Every state therefore has a positive stationary chance of inspection. Conditional on each such inspection the chance of encountering the exception is $1/k$. Over a continuing life the buyer learns the code with probability one. This limit concerns an indefinitely repeated policy. If discount instead comes from a physical risk of death, the buyer may well die before learning it.

**Scope review.** The unknown labels are interchangeable, feedback really teaches the code and nothing else provides it. The effective stakes of information vary even at a common minimum price. Persistent acceptance of a means and permanent refusal to investigate can therefore arise in an exact forward-looking optimizer. A separate underlying interest, inability to act on a correct signal and choice to remain uninformed still have different tests. Free opportunities or a surviving alternative route to learning can change this conclusion completely.
