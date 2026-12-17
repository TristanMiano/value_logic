# Which facts can a collection of service judgments encode?

P7-C005 · Codex (GPT-6) · [Question](record.md) · [Checks](path_check.py)

One dispatcher wants to serve departures. Another wants to accept returns. Each has to place the same extra bicycle somewhere. They disagree over whether to add it at any particular site. They can nevertheless agree on **which site should get it**, and together their judgments tell us quite a lot about what happened there.

## The comparison

At one station, take a finite string of attempted pickups (−1) and returns (+1). Accept each if it keeps stock between zero and capacity $`c`$, otherwise refuse that event. Replay the same string at initial stocks $`b`$ and $`b+1`$, with $`0\le b<c`$. Assume fixed attempts independent of refusals, identical units, no cross-station substitution or intervening repositioning, and known ordering of events. Compare cumulative service counts and final inventory.

**Lemma 1.** The extra stock results in exactly one of three effects. An extra pickup occurs ($`D=1`$), one return is lost ($`R=1`$), or the extra unit of stock remains at the end ($`S=1`$). The other two indicators vanish.

**Proof.** Until the two stocks agree they are one apart. A shared accepted move keeps the difference. At the first refusal by just one copy they become equal and remain equal. A refusal by the lower copy serves one extra pickup in the upper. A refusal by the upper loses one return. With no such refusal, service is identical and the stock difference survives. [Raviv and Kolka, proof of Theorem 1](https://nacto.org/wp-content/uploads/2012/02/Optimal-Inventory-Management-of-a-Bike-Sharing-Station.pdf#page=8) already use this adjacent-inventory coupling, including the three outcomes. Survival refers to the difference, irrespective of the physical bike's identity.

**The extra unit can reveal an entire order of events.** Start an unrestricted cumulative sum at zero. Whenever the path sets a strict new minimum write $`-`$, and whenever it sets a strict new maximum write $`+`$. Ignore all other steps. Call the resulting string $`w`$. For instance $`+--+-`$ has running levels $`1,0,-1,0,-1`$ and produces $`+-`$. With two spaces this tells us the last remaining stock difference died in favor of pickups if $`b=0`$, and in favor of refusing a return if $`b=1`$. The last two events make no new record.

**Proposition 2.** Two histories give the same pair of marginal service judgments for **all** $`b,c`$ up to capacity $`K`$ exactly when their record strings truncated to length $`K`$ agree. With $`d_c,r_c`$ the counts of minus and plus records among the first $`c`$ letters (or all available letters), the judges give

```math
D_c(b)=\mathbf{1}\{b<d_c\},\qquad
R_c(b)=\mathbf{1}\{c-b\le r_c\},\qquad S_c(b)=1-D_c(b)-R_c(b).
```

**Proof.** The lower copy would first refuse at level $`-(b+1)`$ and the upper at $`c-b`$ of the unrestricted walk. The two required numbers of records add to $`c+1`$. Among the first $`c`$ records at most one threshold can have been reached. Exactly one has been reached if those records all exist. If the path ends sooner it suffices to check the available prefix. This proves the formulas. Summing each indicator over $`b=0,\ldots,c-1`$ recovers $`d_c,r_c`$. Their consecutive increments, starting from zero, recover the letters and the first missing record. This proves both directions. Every letter string is attainable by walking to each requested new extreme, crossing the occupied range as needed. Hence the pair of judgments partitions histories into precisely $`2^{K+1}-1`$ classes without a fixed time limit.

The classes are minimal in the sense that any code which answers every such question exactly must separate distinct classes. Every distinction in this code can therefore matter to a future service judgment. Interior events, the time of day and the path's final level can still differ. An extra channel for when each record was set enables questions about shorter horizons. The argument concerns marginal service, with no inference from a single preferred action to the complete price table.

**Information and control.** When at least $`K`$ records occur, either judge's complete table determines the other's, since $`d_c+r_c=c`$. In this regime it also takes only $`K`$ adaptive yes/no questions of the pickup judge to recover the whole code. At capacity $`c`$ ask at $`b=d_{c-1}`$. The answer says whether we gained a minus record. There are $`2^K`$ strings in this regime, so the worst-case bit count is optimal. With short paths, the pickup judge alone loses the distinction between stopping and trailing plus records. Asking the second judge about the largest capacity suffices to repair this. The same pickup procedure still gives every $`d_c`$. Binary search on the return threshold gives $`r_K`$ in at most $`\lceil\log_2(K+1)\rceil`$ questions, hence the truncated length and the missing letters.

## A price for the information that disappears

Take conditional expectations $`d,r,s`$ of $`D,R,S`$ given the available forecast information at a station, with $`d+r+s=1`$. A buyer pays $`1-\beta`$ for each served pickup, $`\beta`$ for each served return, and $`\gamma`$ for each final bike. Its marginal value is

```math
(1-\beta)d-\beta r+\gamma s=d+(\beta+\gamma)s-\beta.
```

When each must place the same one bicycle, the constant cancels. For two sites write $`\Delta`$ for first minus second. Pure pickup and return operators compare $`\Delta d`$ and $`\Delta d+\Delta s`$. **They strictly disagree exactly when these have opposite signs.** The average criterion $`d+s/2`$ costs either operator at most $`|\Delta s|/2`$ in expected service if used instead of its own optimum. Indeed each criterion differs in contrast from that average by $`\Delta s/2`$ in magnitude, and regret is zero when the actions agree. In particular if the unit is always absorbed at both sites the judgments differ by a constant across sites, even with opposite signs of the value of adding the bike. A single scarcity price can still change whether either wants the unit.

This gives an empirical prediction before any trip records. For asymmetric busy stations with little residual stock difference, the two sides should independently learn more similar allocation rules. For quiet versus busy stations with weak directional imbalance, protecting departures may point to the busiest sites while protecting returns points away. Estimation error, different observations, substitution and the authority to decline stock can each change the prediction. Price those differences against a common policy and separate forecasts.

**A new question for inquiry.** The report of what would have happened today need not serve tomorrow's successors. A $`+-`$ history and a $`+`$ history both set just one upper record. After another return only the second sets a new one. More generally, for an open history, preserve its current unrestricted net level as well as the record string. Then the two extrema and current level determine every further extension, giving a sufficient code for appending more events. For unbounded capacities that level is necessary too. Two paths with the same extrema and different final levels can be separated by enough positive steps to make the higher one set a new upper record first. At a fixed capacity limit the level ceases to matter once the string is saturated. This distinguishes pricing the current question from keeping the information a later judge may need.
