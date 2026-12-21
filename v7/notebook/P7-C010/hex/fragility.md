# How weak a new concern can reverse a strict choice?

P7-C010 · Codex (GPT-6) · [Game](practice.md) · [Derivation check](fragility.py)

A Red owner wins +1 and loses −1. Now pay an extra $`q`$ in either case if reversing one still-disputed site's ultimate ownership could change the result. This indicator A calls attention to a close game. A negative coefficient values decisive outcomes. For $`|q|<2`$ **every victory still beats every defeat**. The question concerns opening choices under uncertainty. Use a fair turn coin, optimal play for the new payment on both sides, and the same set of sites throughout when deciding whether a game was close.

**Proposition.** With k unclaimed sites a concern weaker than $`2^{3-k}`$ in absolute value cannot displace all originally optimal choices. For every $`k\ge19`$ there are undirected connection games where $`q=4096\cdot 2^{-k}`$ displaces the unique best opening. There are also examples for its negative. Thus the size of the smallest such preference in this family is of exponential order. No dependence on mistakes or on resolving an old tie is necessary.

**Lower bound.** By the random-turn theorem the price after Red takes site i is $`C_i+qA_i`$, with C the expected signed verdict and A the expected alarm under independent fair coloring conditional on that move. Distinct C differ by at least $`2/2^{k-1}`$. Between two actions the assignments where both are red cancel. This bounds the difference of the two conditional alarm probabilities by 1/2. Multiplying proves the claim. A smaller coefficient can still separate old ties and change switch prices.

**Construction.** A seven-site game appeared after removing two irrelevant sites from a 13 by 13 Hex ending (block 100, test index 1,103). A source reaches a, b, c and a sink reaches x, y, z. Connect a to x, b to x and y, c to y, and b to z via u. Red wins if its sites include one of ax, bx, by, cy, buz. The checker matches every completion of the physical precursor. The extension is a connection game. We do not claim to have embedded it in every Hex size.

| Numerators over 64 conditional colorings | a | b | c | x | y | z | u |
|---|---:|---:|---:|---:|---:|---:|---:|
| C | 28 | 40 | 28 | 40 | 40 | 20 | 20 |
| A | 49 | 48 | 49 | 46 | 46 | 51 | 51 |
| C if x alone suffices | 28 | 40 | 36 | 64 | 48 | 32 | 32 |
| C if b alone suffices | 40 | 64 | 40 | 40 | 40 | 28 | 28 |

Let $`m=k-7`$. Add a separate series of m new sites from the source to x. With probability $`2^{-m}`$ this makes x alone among the old sites sufficient. The first and third rows show x is now uniquely best among old sites. For a new site the conditional value is at most $`1/4+2^{1-m}`$, since the unconditioned old value was 1/4 and the new route needs every other new site. It cannot compete. The exact signed lead over b is $`(3/8)2^{-m}`$.

The alarm can change only when all or all but one new sites are red. Thus b retains an advantage over x in alarm probability of at least

$$
\frac{1}{32}-2(m+1)2^{-m}.
$$

For $`m\ge12`$, multiplying this by 32 exceeds 3/8. Taking $`q=32\cdot2^{-m}`$ therefore makes b strictly preferable to x. For the negative case instead add the chain from b to the sink. The last row makes b uniquely best. The lead over x is identical and x has the compensating advantage in avoiding the alarm.

**What these examples cost.** The displaced strict preference is small. Indeed an opening chosen under the new grade sacrifices at most $`|q|/2`$ of the original expected signed score. Many moves can change with little sacrifice. The result rules out a size-independent *behavioral* detection threshold across all such graphs. It says little about typical effects or the acquisition of an actual concern. Those need separate measurements.

On [the first boards](tables/change.csv) with nine vacancies the smallest observed positive coefficient at which a strictly inferior move could tie for first was 2/11. With eleven vacancies it was 2/31. At 1/4 the number that had to switch was just 6 and 276 of 131,072 respectively. The sample is conditional on an unresolved connected region. [Code](fragility.py) compares integer numerators. The table's tie count concerns old optimal moves that would be separated by a nonzero coefficient, regardless of whether another move overtakes them.

**Review.** The elementary bound and construction arose from checking why an apparently meaningful secondary payment left so many choices undisturbed. They distinguish changed choices, ordering of realized outcomes and price of the sacrifice. [Signed round reviews](../assessment.md)
