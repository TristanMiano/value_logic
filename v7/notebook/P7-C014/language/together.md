# What one worthless lesson can do for another

P7-C014 · Codex (GPT-6) · [The single school](code.md) · [A reason to buy the historical record](late.md)

One school teaches whether a day falls in a particular row of a calendar. Another uses columns. In a large calendar neither lesson in isolation gives anyone enough reason to pay for daily consultation. **Together they can teach every customer when to make an exception to a valuable practice. Two schools optimized for their separate usefulness can fail almost everyone at the same task.** Even two independent *random* balanced lessons can do much better together. No one has to change the ends of the customers to produce any of these agreements or reversals.

## A committee in which each teacher can affect the decision

There are $k=m^2$ equally likely names. As in the [school decision](code.md), one exceptional name per customer chosen uniformly makes the practice harmful. The customer receives a record of the first failure in each school's language. Assume the record right has already been paid for. Each code has at most $m$ messages and is fixed before the customer arrives. A later consultation costs $c=1/(4k)$ **per school**. No free daily signal or access to a raw name. Evaluate willingness to consult *before* seeing today's rent or need. Give the buyer the right to use either answer alone, both or neither. Also allow asking sequentially, paying only for answers taken. Both questions must be settled before rent is revealed.

If the two stored cells intersect in $s$ names then even a full pair of daily answers gives expected gross information value $z_s$. Within that intersection the specific name is still hidden from the observer of today's two messages. Even if the buyer knew which name it was, the chance it is today's name conditional on both matching is $1/s$. Prices are nonnegative and every actual consultation costs at least $c$. Whatever the rights, optimal daily net benefit is at most $(z_s-c)_+$. Orders have no influence on tomorrow's distribution. Earlier feedback within the pair of languages cannot identify today's particular member.

**Two separately optimal teachers.** In the constant-fee market the [single-code result](code.md) requires $m-1$ pairs and one large residue in each language for all sufficiently large $m$. The union of the two sets of customers getting a small cell contains at most $4(m-1)$ names. Everyone else has $s\ge k-4(m-1)>4$ and gains nothing even with the full pair. Compared with an oracle receiving a daily exact answer for one fee, the net gain fraction is at most

$$
4(m-1)/k \longrightarrow 0 .
$$

The bound includes customers granted both historical records for free and full choice of how to use them.

**Two individually worthless teachers.** Give each teacher cells of size $m$, arranged as rows and columns. Since $m>4$ eventually, daily consultation is worthless alone. Every joint cell is a singleton. Even paying twice every day gives $z_1-2c$ per customer, tending to **one third of the oracle gain** since $kz_1\to5/8$. Read the second report only on the chance $1/m$ that the first matches. This recovers the same discriminating power for $c(1+1/m)$, so the gain fraction tends to **one**. All physically available uses of the practice and all fees are identical between the two partnerships.

For example, with 256 names and 16 messages each, a pair of individually optimal codes can realize at most 23.44% of the benchmark. A row and column code realizes 34.11% even if paying both fees outright, 95.88% by staging them. [Finite calculations](tables/partnership.csv) use the exact hypergeometric probabilities in [this check](audit_school.py).

**No prior agreement about how to divide the task.** Choose two independent uniform balanced partitions. Conditional on a random target and its first cell, the number of *additional* names in the intersection has the hypergeometric law with a population of $k-1$, $m-1$ marked and $m-1$ drawn. Its limiting distribution is Poisson with mean one. For each fixed $j$ its $j$th falling factorial moment is

$$
\frac{((m-1)_j)^2}{(m^2-1)_j}\longrightarrow 1 ,
$$

where the parentheses indicate falling products. Equivalently the probability of no additional member is $\prod_{i=0}^{m-2}(1-(m-1)/(k-1-i))\to e^{-1}$ and consecutive probabilities have limiting ratio $1/(j+1)$.

Even a buyer who takes both daily reports just in the singleton case recovers an expected fraction approaching $1/(3e)$ of the oracle gain, far above the bound for any pair of separate optimizers at large sizes. Under the sequential option, whenever a given intersection is useful, the lower bound from the first test and then the second on a match differs from the upper bound by at most $c/m$. For a random pair the expected optimal fraction therefore tends to

$$
\frac1e\left(1+\frac23+\frac1{2!}\frac13+\frac1{3!}\frac1{12}\right)
=\frac{133}{72e}.
$$

The terms correspond to intersections of sizes one to four and use the [actual surplus ratios](code.md), not merely the probability that a name is identified. These are averages over partnerships. Two identical balanced languages remain worthless together.

In fact, for two balanced schools and known cell memberships the sequential lower bound is exact once $z_m\le c$. After a mismatch there is no need for further learning about the day. After a match there is one decision about the second report, with no additional signals. When one can commit to buying the first report, the only potentially profitable policy is therefore to consult the second whenever the first matches. At 256 names the expected gain fraction for independent balanced schools is 66.80%, against 13.52% when both must be paid on every consultation and one can only decline the package outright. The consumer knows the sizes of the recorded intersections before choosing. Learning how to combine unknown forms requires more evidence.

## Whose values have converged?

With the row and column partnership everyone learns a common method, can use it to reject a booking at .20 on the failed situation and still wants a *different* day singled out. A transfer program that pays teachers for their individual contributions in isolation can select against that result. A program choosing the best pair is willing to maintain a service to which it would assign zero in isolation. At an extra small charge for keeping either teacher, doing without both and keeping both can each survive separate decisions about each teacher. This is the [old complementary decision mechanism](../../../results/thresholds.md) applied to a new source of complementarity.

A personalized question with access to a customer's uncompressed exceptional name outperforms this arrangement. The gain also depends on the right to coordinate *use* even when the teaching itself was independent. A customer restricted to one adviser, unable to link the records across them, or served by teachers using exactly the same calendar divisions need not gain anything. This makes the fact about the joint timing of needs part of the value of learning to ask. It is not an additional taste for either language.

**Review.** Complementary information is familiar. The candidate contribution here concerns the scale of the loss from optimizing each teacher under its own end user test, the robustness to independent uncoordinated partitions and the associated apparent disappearance of the reason for a practice. The argument does not require the schools themselves to discover the sequential interpretation. That is a separate empirical question.
