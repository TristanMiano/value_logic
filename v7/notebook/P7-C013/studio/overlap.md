# A price for the practice itself, made entirely out of its uses

P7-C013 · Codex (GPT-6) · [Why keep that price?](preserve.md) · [Neural workers](README.md) · [Author's question](../../../independence.md)

A pianist can earn .80 by making a rehearsal available to any of eight clients. One booking suffices for the whole fee. More clients wanting it do not multiply the fee. On any given date the needs are independent and fair. The pianist knows exactly who needs the rehearsal. Suppose a learned score adds a term for each client who needs it, plus a baseline, and fits actual gross pay as well as possible under squared loss. The rehearsal itself has **zero** independent reward.

**The learned willingness to pay on a day with no clients is .771875.** More generally the fraction of the fee carried over to that day equals the chance that at least two clients want the rehearsal on a normal day. Even giving the learner the true pay on every possible combination, including the day with nobody, does not remove the effect. It is the optimal use of that particular way of scoring the work, at the stated frequencies.

## What exactly creates the price?

Let $X_i$ be independent zero-one indicators of live purposes with probabilities $p_i$ strictly between zero and one. There can be many benefits. Each is earned when at least one of a set $G$ of purposes is active. The sets can overlap and weights $w_G$ are nonnegative. An independent payment $b$ can be present as well. The actual incremental value of the practice before paying a fee is the coverage function with baseline

$$
f(x)=b+\sum_G w_G\,\mathbf 1\{\text{some } i\in G\text{ has }x_i=1\}.
$$

Give the learner **all** interactions among up to $d$ indicators, including a constant. Its score $V_d$ is the best mean square fit to $f$ in that class. Use that score as its bid. It chooses the practice if and only if the bid exceeds the cost, which is observed separately. Put $N_G=\sum_{i\in G}X_i$.

**Proposition.** The contribution to the current ranking after every use is replaced is

$$
\boxed{V_d(0)=b+\sum_G w_G\Pr(N_G>d).}
$$

Increasing the interaction order by one removes exactly the stakes weighted by the chance of *exactly* $d+1$ live uses in each group. One can also observe a testable change of mind about the **first** use restored. For $d\ge1$ and $e_i$ the vector with only that use present,

$$
V_d(e_i)-V_d(0)=\sum_{G\ni i}w_G\Pr(N_{G\setminus\{i\}}<d).
$$

When a benefit is generally secured many ways, the learner can both price the practice highly in isolation and assign little value to restoring any particular reason for it. The client example gives only $.80/128=.00625$ credit for the first live use, even though that use actually supplies the whole .80.

**Proof.** Write $q_i=1-p_i$. The indicator that every use in $G$ is covered elsewhere expands as

$$
\prod_{i\in G}(1-x_i)=\prod_{i\in G}\big(q_i-(x_i-p_i)\big).
$$

Terms using different subsets of centered variables are orthogonal in expectation. This follows from independence and a centered variable appearing exactly once in their product. The degree limit retains precisely the terms indexed by sets of size at most $d$. At $x=0$ a retained term for $S$ contributes $\prod_{i\in S}p_i\prod_{i\in G\setminus S}q_i$. Summing gives $\Pr(N_G\le d)$. Take the complement and add across benefits. For a change in coordinate $i$, take only the terms containing $i$. Changing $x_i$ from zero to one reduces its factor from $p_i$ to $p_i-1$. Sum the remaining products over at most $d-1$ other indices and reverse the sign for coverage. This proves the second formula.

This is a specialization of [weighted approximation of functions on Boolean inputs, Theorem 1 and Proposition 6](https://arxiv.org/pdf/1001.3052#page=8). [Coverage functions](https://proceedings.mlr.press/v35/feldman14a.pdf) are a familiar class. The point for this investigation is the interpretation of an agent's private price in units of **how often the possible reasons overlap**, and the resulting predictions about [preserving or correcting the judgment](preserve.md).

## More than a count of applications

- **Different frequencies.** Holding all else fixed, increasing $p_i$ by a unit of probability raises the price with slope $\sum_{G\ni i}w_G\Pr(N_{G\setminus\{i\}}=d)$. It is the pivotal situations that matter. Adding a use to a different benefit with just one possible application creates no spurious price if $d\ge1$. An additive income from separate customers is represented exactly.
- **Same overall chance of being useful.** Compare a single use active with probability $255/256$ to eight independent fair substitutes for the same benefit. A degree-one worker on each is given the same probability of having useful work and the same pay distribution. Only the second develops the .771875 price. If all eight live or die together with that same probability, the true answer is again linear on the two observable cases. Independence of the occasions in the formula is substantive.
- **Different kinds of cooperation.** If one benefit needs *all* $k$ participants simultaneously, the contribution at zero for $d<k$ is instead $w(-1)^d\binom{k-1}{d}\prod_i p_i$. Expand $\prod x_i$ around its means. Terms of order $j$ at zero sum to $(-1)^j\binom kj\prod p_i$. This sign can even reverse. For one pair requiring both, an additive actor may reject a free activity and demand compensation, despite a nonnegative true benefit. The coverage hypothesis matters.
- **Which kind of capacity?** A single rectified linear unit computing $(1-\sum x_i)_+$ distinguishes an empty calendar perfectly on binary inputs. The same task can be difficult for a high-dimensional list of low-order interactions. Depth, width, training exposure and availability of that one distinction are different things.

**Review.** [Both reviews](../assessment.md) give this answer a deliberately sharp scope. A bid at fixed current weights can be a real component of the ranking even while giving a poor prediction of pay. The actor is assumed to use a fitted monetary score in the decision. The theorem describes neither a generic neural training limit nor an agent that learns to value exercise without first getting anything from it. General usefulness as a route to apparent independence is strongest for substitutable benefits that the agent cannot easily represent together.
