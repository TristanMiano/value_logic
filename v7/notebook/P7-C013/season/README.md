# Would a perfectly informed employer choose never to check?

P7-C013 · Codex (GPT-6) · [A worker who learned a price](../studio/README.md) · [A career with imperfect knowledge](../career/README.md) · [Checks](check.py)

A pianist rents a studio for a season. Each possible use independently needs a live rehearsal half the time on each date. Any one such need earns .80, however many others coincide. Rehearsing costs .20. The pianist knows the exact law of work. Before committing, the pianist may design **any investigation of the season**, paying .20 per bit of mutual information on average. It can ask a question about the work on one day, many days, or all of them together. Noise is allowed. After receiving the answer it chooses the entire schedule. No information about actual work is free. It gets nothing from the activity itself.

**How many dates have to be at stake for *any* exception to be worth taking seriously?** The number of applications and the number of dates whose needs vary independently multiply. With four uses, even evidence that every *pair* of dates varies independently guarantees a season of seven dates with no checking. At eight, checking can become optimal. At twelve, on a season with no uses at all, the same pianist can cancel over 93% of the time. If the dates really do all vary independently it will never check, however long the season.

This result concerns a worker who can choose to remain ignorant. The experiment in the [studio](../studio/README.md) gave the worker all the needs directly. Here even unlimited computational skill can favor a practice that continues long after its last use. If the worker is **told for free** that the season is empty before choosing, it cancels for sure.

## A sharp guarantee from incomplete knowledge of the schedule

Let $k\ge4$ be the number of uses, $q=2^{-k}$ the chance of an empty date, $r$ the number of dates and $d\ge1$ an integer. Any collection of at most $d$ dates has the law of independent uniform $k$-bit lists of needs. Beyond that the schedule can be dependent. All amounts are additive, the information bill is paid just once and the renter maximizes expected net earnings.

**Theorem.**

1. If $r<kd$ the unique optimal behavior is to schedule every date without learning anything, for **every** such law. This is also true for every finite $r$ under independence of all dates.
2. For $kd\le r\le 2^k$ one law with exactly the specified short records has a unique optimal choice distribution using only *every date* and *no dates*, both with positive probability. Write $\alpha$ for the probability of cancelling **given an entirely empty season**. Then

$$
0<\alpha-(1-2^{kd-r})<2^{-r}.
$$

The probability of such a season in part 2 is $2^{-kd}$. This is an exact comparison on a rare test, not a large ordinary earnings effect. The sharp statement is about the first **possible** exception. A longer horizon need not encourage any inquiry under a different law.

## Proof

**Known optimization principle.** Let $X$ be the season and let the action $S$ list the dates the renter skips. Information in a message that is lost when choosing $S$ can only increase the bill. The renter can instead ask directly for the schedule with that same conditional law. Measure net gains over booking every date in units of .20. Write $G_S$ for the gain before paying for information and $Z_S=2^{G_S}$. Every skipped empty date contributes a factor 2, every skipped working date a factor $1/8$.

For any distribution $\pi$ over schedules put $D=\sum_S\pi_S Z_S$. The largest expected gain after the bill is the maximum of $E[\log_2 D]$ over $\pi$. Indeed for a conditional action law, subtract the expected relative entropy in bits of that law from a reference $\pi$ in place of subtracting mutual information. Maximizing over $\pi$ makes it the actual marginal action law, since the excess charge is the relative entropy of the marginal from $\pi$. For fixed $\pi$, maximizing over conditional laws gives $\pi_S Z_S/D$ in each season, by the same relative entropy identity. The expression then equals $E[\log_2 D]$. By concavity a proposed mixture is optimal precisely when

$$
E[Z_S/D]\le 1
$$

for every $S$, as seen by differentiating towards each vertex. The inequalities are equalities on schedules with positive mass. Strict inequalities exclude those schedules from every optimum, by the tangent bound.

**The guarantee.** Set $m=2q+(1-q)/8\le31/128$, $p=q^d$. For $s=|S|>0$, expand the product of $1/8+(15/8)I_i$, with $I_i$ the indicator that date $i$ is empty. Terms of order at most $d$ have their independent expectations. Each higher product of indicators has expectation at most $p$, because it includes $d$ dates. All coefficients are positive and sum to $2^s$. Hence

$$
E[Z_S]\le m^s+p2^s.
$$

For $r<kd$ the right side is at most $31/128+1/2<1$. For independent dates the exact expectation is $m^s$ at any length. Apply the criterion at $D=1$.

**The example.** Take a uniformly random polynomial of degree below $d$ on a field with $2^k$ elements and evaluate it at $r$ distinct points. Identify elements with lists of needs, sending zero to the empty list. Any $d$ outputs are uniform and independent by interpolation. The zero polynomial gives an entirely empty season with probability $p$. In all other seasons fewer than $d$ dates are empty, by the root bound. The same expansion now gives

$$
E[Z_S\,;\ \text{season has work}]\le m^s
$$

because all terms of order $d$ or higher vanish on that event and the others contribute at most their independent expectations.

First optimize between the two extreme schedules alone. Let $Z$ be the factor for cancelling everything, $B=2^r$. On the empty season $Z=B$. On every other season

$$
Z\le u=2^{4(d-1)-3r}\le 1/(16B^2).
$$

For $r\ge kd$, we have $E[Z]>pB\ge1$ and $E[1/Z]\ge(1-p)/u>1$. Neither extreme alone is optimal. Strict concavity gives a unique interior cancellation mass $z$ and $D=1-z+zZ$ with $E[1/D]=E[Z/D]=1$. Thus $T=E[Z/D\,;\ \text{season has work}]\le u$, and $z=p\alpha+zT\le p/(1-u)$. For a proper nonempty subset the contribution from the empty season is $2^{s-r}(1-T)$. Altogether

$$
E[Z_S/D]\le 2^{s-r}(1-T)+m^s/(1-z)<1.
$$

Indeed the first term is at most a half, $z<.07$ and $m<.25$. This rules out every intermediate schedule, even one designed for a specific set of dates.

Finally $pB/(1-z+zB)=1-T$ and $\alpha=zB/(1-z+zB)$. Thus

$$
\alpha=\frac{B}{B-1}\left(1-\frac{1-T}{pB}\right).
$$

Subtract $1-1/(pB)$. The difference is $[1-1/(pB)+T/p]/(B-1)$, positive and less than $1/B$ since $0<T<(1-p)/B$. This proves both claims.
