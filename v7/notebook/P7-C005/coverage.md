# Which customers are indispensable for learning to serve strangers?

P7-C005 · Codex (GPT-6) · [Service model](inventory.md) · [Successor state](extension.md) · [Discovery procedure](pulse.py) · [Finite verification](coverage_check.py)

**A very small station can teach an operator something that no number of large ones can.** Suppose a symbol on a work order means a fixed burst of up to five movements. The report +−−+ would have the same effect as −++− at every capacity of two or more. At one space, the first event resolves the marginal question. The two reports now have opposite effects. A learner that can try both a one-space and a five-space station has enough evidence, under the following assumptions, to price every placement at any larger size as well.

## What can one charge teach?

Assume the [closed inventory experiment](inventory.md). Each unnamed input symbol expands to a fixed nonempty binary word of length at most $`L`$. An unknown dictionary includes a single pickup and a single return. It may include aliases. Every query can reset a station and replay an arbitrary sequence of these symbols. Each channel is a separately visible private bill, the change in number of pickups served from adding a bike at one initial stock $`b`$ in a station of capacity $`c`$. All results hold for a return operator with the sign and levels reflected. The report channels may have arbitrary names.

A station comparison can be in one of $`c+2`$ states. The extra pickup has already occurred, a return has already been displaced, or the two stocks are still one apart with lower level $`i=0,\ldots,c-1`$. Only the first state pays the pickup operator.

**Lemma 4 (learning a measurement).** One channel at any starting level suffices to recover every symbol's effect at its capacity for every starting level. The procedure need not know the physical dictionary, the initial stock or even the capacity, given a bound $`K\ge c`$.

**Proof.** For each proposed pulse (one letter), describe a history by the answers after zero through $`K`$ repetitions of the pulse. Start with the empty history. For each new answer row, keep its first representative and try appending every input symbol. Repeat until the table closes. For a pulse of single pickups, the time until the first positive answer is zero for a paid pickup, infinite for a lost return, and $`i+1`$ for a surviving difference. Every state is reachable from the offered starting level by moving one step at a time. Hence the table attains $`c+2`$ rows. No pulse can do better, since equal physical states answer identically on every continuation.

Select the pulse giving the most rows, or the greatest total across channels. The same elementary pulse attains the upper bound everywhere. Any maximizer therefore attained it on each channel. Its rows coincide with actual states, so closing the table with one representative per row was sound. Responses for a fixed input are nondecreasing over time and nonincreasing in the starting level of an unresolved difference. An extra pickup for a higher initial stock implies the lower stock has already earned one, by the two record thresholds. Thus the finite positive first-response times, in increasing order, identify all waiting levels. The number of levels reveals capacity. The empty row reveals starting stock. The transitions out of all these rows, now in canonical order, give the promised effect. No individual service movements within a burst have to be observed.

At most $`a(K+1)\sum_j[1+a(c_j+2)]`$ bill requests suffice for $`a`$ input symbols and channels indexed by $`j`$, even without sharing searches between channels. The count charges one per entire vector received. Searching for one state of a *whole* history can require exponentially many distinct rows as $`K`$ grows. One small code per charge permits composition without explicitly listing all the combinations.

## The smallest adequate portfolio

Call $`T_c`$ the response of every unresolved level to a symbol at capacity $`c`$. These responses compose. For a burst define $`d_c,r_c`$ as the numbers of lower and upper records among its first $`c`$ records. Then $`T_c`$ has $`d_c`$ low levels leading to the extra pickup, $`r_c`$ high levels to the lost return, and any remaining levels shifted by the net movement $`z`$. Thus $`T_c`$ reveals $`d_c,r_c`$ and, if there is any remaining level, $`z`$.

**Theorem 5.** Let $`1\le L\le K`$. Select a subset of capacities from 1 to $`K`$, with at least one private channel at each selected capacity. Over all allowed dictionaries with room for an additional arbitrary symbol, the resulting experiments determine the service changes of both operators at **all** starting stocks, capacities through $`K`$ and input strings if and only if the selection contains

* at least one capacity at or above $`L`$, and
* every capacity $`j`$ from 1 through $`\lfloor (L-1)/3\rfloor`$.

This is a worst-case identification claim. The low end of the list grows with the complexity of a single reported event. There is no requirement that every country, day or particular set of stations needs this many teaching contracts.

**Sufficiency.** By Lemma 4 we may work with the response tables. One capacity at least $`L`$ determines the global extrema and final level of each burst. If all its starting levels are resolved then the range reached $`L`$ in at most $`L`$ unit movements. Every step was in one direction, so the net level is also determined in this case.

Consider two possible bursts with these same extrema and same final level $`z`$. If their record strings differ, choose the **first** index $`j`$ at which they differ. Until then they set the same records, reaching $`[-a,b]`$ with $`a,b\ge0`$ and $`a+b=j-1`$. One walk next sets a new lower record, the other a new upper record. Each must eventually visit both new endpoints because their global extrema agree. The first necessarily visits $`b,-a-1,b+1,z`$ in that order. The second visits $`-a,b+1,-a-1,z`$ in that order. Counting the required travel from zero gives

```math
\begin{aligned}
n_1&\ge b+j+(j+1)+|z-b-1|,\\
n_2&\ge a+j+(j+1)+|z+a+1|,\\
2L&\ge n_1+n_2\ge 6j+2.
\end{aligned}
```

Thus $`3j+1\le L`$. But the selected small capacity $`j`$ distinguishes them, since the record totals through $`j`$ differ. Hence all the records and the final level are determined. They give every other transition by the formula for $`T_c`$, and therefore the result on every sequence of symbols.

**Necessity.** If no capacity reaches $`L`$, compare a new symbol of $`L-1`$ pickups with one of $`L`$ pickups. They have identical effects at every smaller capacity. For $`L=1`$ and no observed capacity simply compare opposite single events. If a required $`j`$ is missing, write $`-^u`$ for $`u`$ consecutive pickups and $`+^u`$ for returns. Give a new symbol one of the two meanings

```math
-^j +^{j+1} -^j
\qquad\text{or}\qquad
-^{j-1} +^j -^{j+1} +.
```

These strings both use $`3j+1`$ steps, attain $`[-j,1]`$ and end at $`1-j`$. The record strings agree for $`j-1`$ pickups, then the last two records occur in opposite orders. Only $`T_j`$ distinguishes them. They differ, for example, on the pickup comparison starting at $`b=j-1`$. Keep all other symbols identical including both singletons. Every experiment at every other size then agrees, including arbitrary prefixes, suffixes and adaptive sequences of queries. This proves necessity.

**A distinction about invention.** A history viewed in isolation may need many simultaneous bills to recover its record order. Here the operator can put any test string both before and after a symbol and repeat the symbol. This licenses inference about the symbol's action on many levels from a single offered starting stock. Applying the theorem to passive data, unknown orders with no fixed dictionary, or noisy bills requires further evidence. Choosing which customers can teach a rule is also different from choosing which customers deserve service.
