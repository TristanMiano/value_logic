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

## When a positive result barely matters

[Full arithmetic](calendar.csv) · Run `python check.py DEST` with Python 3.13 here. The check enumerates root sets at four uses, verifies their permutation symmetry, checks every competing size by high-precision arithmetic and reconstructs the actual gains. A separate calculation using the factorial moments of the number of empty dates gave the same first three conditional probabilities.

| Dates | Cancel given all empty | Unconditional chance of cancellation | Expected net gain per season | Gain with deterministic notice only |
|---:|---:|---:|---:|---:|
| 7 | 0 | 0 | 0 | 0 |
| 8 | .00000048 | .00000000188 | .00000000000000013 | 0 |
| 9 | .50098 | .00196 | .000218 | 0 |
| 10 | .75073 | .00293 | .000718 | .000438 |
| 12 | .93773 | .00366 | .002070 | .002000 |

All entries for $k=4,d=2$. Mixing in even one independent season in a million destroys the incentive at eight. A mixture with independent weight $\epsilon$ has gradient test for full cancellation $(1-\epsilon)E[Z]+\epsilon m^r$. At eight this falls below one by that point, and all other tests are already strictly below it. At nine it takes just over 50% contamination to remove the incentive for any inquiry. The exact cutoff can be an unreliable measure of economic strength.

**What if messages have to be deterministic?** Take the polynomial law and $r\ge kd$. Its $1/p$ seasons are equiprobable. The best net gain in .20 units is

$$
\max(0,rp-H_2(p)),
$$

where $H_2$ is binary entropy in bits. The first strictly profitable date count becomes **$kd+2$**, if available, since $1<-(1-p)\log_2(1-p)/p<2$ for $p\le1/16$. For instance use $p<-\ln(1-p)\le p/(1-p)$.

To verify this, after each deterministic report choose a single best schedule. The report need only specify that schedule. In a cell $C$ that skips $s$ dates its gross gain less the information cost, divided by cell probability, is $E[\log_2 Z_S\mid C]+\log_2 P(C)$. It is at most $\log_2 E[Z_S\,;\ C]$ by Jensen's inequality. For $0<s<kd$ this is negative. For $s\ge kd$ every nonzero polynomial gives gain at most $4(d-1)-3s<-s$, so a cell containing even one such atom loses on average before charges, even if it includes the empty season. A positive gain must separate the zero polynomial, paying at least $H_2(p)$ and optimally skipping every date then. On the complement, $E[Z_S\mid\text{work}]\le m^s/(1-p)<1$ for positive $s$, so further inquiry cannot help. A truthful one-bit notice of a fully empty season attains the bound.

The **price convention matters**. An examiner charging .10 only on an actual certificate of a completely empty season would be worth hiring even on one date, if there is no other cost. The next [teaching problem](college.md) asks how one could learn whether to hire at a flat advance fee. Who would pay for a service that helps them *stop* doing what usually pays?

## What is new here?

The [consideration set](https://doi.org/10.1093/restud/rdy037) and [geometric optimization](https://www.philadelphiafed.org/-/media/FRBP/Assets/working-papers/2021/wp21-30.pdf#page=12) results of Caplin, Dean and Leahy and of Armenter, Müller-Itten and Stangebye already give the attention criterion. The [polynomial construction](https://cs-people.bu.edu/mbun/courses/599_S22/notes/lec8.pdf#page=4) is standard. The candidate contribution here is the sharp guarantee **across all laws matching the short histories**, the attainable degree of independence on the exceptional comparison, and how it changes with the rules for obtaining evidence.

**Review.** [Both reviews](../assessment.md) distinguish conditional entrenchment of an activity, the ability to pay for an exception and direct interest. The renter optimizes a supplied criterion, knows the law and makes a single advance decision. Small posterior changes can matter. No learning over time or infinite sum of costs is assumed.
