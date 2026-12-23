# When voluntary cooperation forces purchases on days with no use

P7-C013 · Codex (GPT-6) · [Why the trades hire an inspector](README.md)

**The two trades would each refuse a useless service at every positive price on their own. Their interests are different enough that they are both willing to pay for a common inspector who lets them down at the same time.** There is an example in which every affordable agreement requires a substantial chance of *both* making the purchase on those days. We can give the fraction exactly and show how very little needs to change to eliminate the entire conflict.

## What the inspector does

There are $m\ge2$ trades. A shared practice is useful if at least one of $k$ possible applications is active. The applications are independent, each active half the time. Write $p=2^{-k}$ for a day without work. On a useful day the work is ordinary or favors exactly one of the trades, each of these $m+1$ possibilities equally likely. Put $s=(1-p)/(m+1)$. Each trade makes its own purchase decision. These are private purchases at public unit fee $u$ uniform on $[0,F]$ with $F=1.60$, independent of the work. The gross returns are

| Day | Probability | Return to buyer $i$ |
|---|---:|---:|
| Empty | $p$ | 0 |
| Ordinary | $s$ | $b=.48$ |
| Special for trade $j$ | $s$ each | $b+d$ if $i=j$, otherwise $b$, with $d=.60$ |

An inspector sees the day and publishes one of $m+1$ grades **before** the fee is known. The buyer sees only the grade, the price and any agreed random coins independent of the day. No extra message can be sent through silence or timing. A private inspection costs .010 per day and a shared inspection costs .010 in total. This flat tariff, contract before learning the day and limit on publicly distinguishable grades are institutional assumptions. A private inspection can distinguish its own three returns perfectly. No grade is needed for a constant policy, a separate option considered below.

## Which distinction will be lost?

For one buyer and one day type with return $v$, bidding up to $z\in[0,F]$ costs $(v-z)^2/(2F)$ in earnings relative to perfect choice. Integrate the difference between price and return over the interval between $v$ and $z$. Given a grade, the best response is to bid the posterior mean. This minimizes loss even allowing arbitrary responses, since each individual price calls for the same comparison.

Represent each day by its vector of returns. Pooling only days $i,j$ of probabilities $q_i,q_j$ costs, on average per buyer,

$$
\frac{q_iq_j}{q_i+q_j}\,
\frac{\|v_i-v_j\|^2}{2Fm}.
$$

This follows by substituting the two-point weighted mean. Any deterministic grading must merge at least one pair. Further merging cannot improve the minimum loss. Any randomized grading and response rule can be decomposed into a lottery over deterministic maps and response functions with the random seed fixed in advance. A hidden seed does not reduce this lower bound.

**Proposition.** The smallest attainable mean loss relative to perfect choice is the lesser of

$$
D=\frac{ps}{p+s}\frac{b^2}{2F},
\qquad
S=\frac{sd^2}{4Fm}.
$$

The first pools empty and ordinary work. The second merges ordinary with one specialty. Any merge of two specialties costs $2S$, and pooling a specialty with empty costs strictly more than $D$. If $D<S$, the unique optimal grouping up to names pools empty with ordinary. All working roles become distinguishable from one another. The bid on empty days is then

$$
\theta=\frac{sb}{p+s}
$$

for **every** trade. If $S<D$, all optimal deterministic groupings distinguish empty. Publicly rotating which specialty is pooled shares this loss equally. The optimal loss is attainable by an ex ante voluntary group contract precisely when $\min(D,S)\le .010(1-1/m)$, comparing with private inspection. Each participant can bear that same average loss by the described symmetric agreements. Weak participation and no subsequent withdrawal are assumed. Taking a fresh private service once the grade has arrived is not on this menu.

For these stakes an individual with no information at all could instead use the unconditional mean. At any parameters compare its loss $\operatorname{Var}(v_i)/(2F)$ separately with .010. For $m=2,k=4$ that variance is $s(2b^2+(b+d)^2)-s^2(3b+d)^2$, giving loss about .0319, so private inspection dominates. The voluntary comparison to private service remains a necessary condition even where no inspection would be cheaper.

**Two pressures.** Increasing the breadth of use makes joint retirement rare. For fixed $m$, $D<S$ exactly when

$$
p<\frac{d^2}{2m(m+1)b^2-md^2}
$$

for these parameters. Yet increasing the number of different professions while providing one more grade for each additional profession eventually **restores** the distinction, because sacrificing one profession's advantage matters less and less in the average. The transition is near $k=2\log_2 m$ up to a constant. This comparison changes the distribution of jobs and the number of grades as well as diversity. With two professions and $k=4$ the bid on empty days is .40, compared with zero on private inspection. With four and $k=4$ the common optimum again distinguishes empty.

## How little overpayment is compatible with willing cooperation?

Keep two trades and four applications. Let $I=[.15,.25]$. Condition on an empty day and a fee in $I$. Let $x$ denote the probability that **at least one** refuses, allowing arbitrary responses to the price, randomized encoders and randomized actions. For now agreements can bind the responses to the grade. Then

$$
D+C(x)\le .005,\qquad
C(x)=\frac{3}{5120}(x^2+3x).
$$

Consequently the fraction of simultaneous purchases in this conditional comparison is at least

$$
1-x\ \ge\ \frac{5-\sqrt{263/15}}2=0.4063588\ldots .
$$

This is a sharp lower bound. It applies even if the average cost comparison allows balanced transfers. It is **not** the frequency over ordinary days. An empty day in this band occurs with probability $1/256$.

**Proof.** With the seed fixed, the best map costs $D=.00375$. In its pooled grade, of mass $p+s=.375$, the conditional return is .40 to each. On a fraction $x$ of the band, at least one person gives up the profitable conditional choice. The smallest joint sacrifice is to have exactly one abstain on the most expensive prices in the band. The extra loss averaged per person is

$$
\frac{p+s}{2F}\int_{.25-.10x}^{.25}(.40-u)\,du=C(x).
$$

Any other deterministic grouping costs at least $S=.0087890625$ for these numbers, more than $D+C(1)$. This also covers multiple mergers, since there must be a different merged pair. Apply the inequality at each seed and Jensen's inequality to the convex function $C$. Participation requires average loss no larger than the .005 saving in inspection costs. Solve the quadratic. For attainment, rotate the burden of skipping that upper interval equally between the two trades. Both then exactly break even compared with private provision. Strict improvement is possible at every slightly greater joint purchase rate up to one.

An abstainer in that construction could gain by revising the action after seeing the grade. The [stronger bound](free.md) applies to free responses even with a randomized grade. [Prior work and a restricted derivation](related.md). With a fixed competent worker using the optimal grade, the whole band is purchased. The [timing of inspection](notice.md) can recover perfect choice without increasing the number of grades.

**Review.** [Round review](../assessment.md). This is a conditional prediction about voluntary organization. The two participants know which errors their chosen system will make. On the day itself each can be acting optimally on limited evidence. An observer who reveals the actual day to the buyers changes that restriction.
