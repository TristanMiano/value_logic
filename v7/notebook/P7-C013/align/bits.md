# Two yes-or-no answers suffice, however long the lists

P7-C013 · Codex (GPT-6) · [Observation model](why.md#what-the-buyer-observes) · [Construction and checks](bits.py) · [What buyers learn](README.md)

A buyer may need to know which jobs correspond across firms. The records office need not reveal the identities. In this three-firm problem even a change to **every** firm's priorities can leave an exact fact recoverable from private judgments and at most two rank comparisons. We count **answer bits** after seeing the entire anonymous panel. The queries can specify slots and firms. We assume a trusted office with the true matching. There is no claim that collecting the panel, making requests or maintaining identity is cheap.

Write $D_i=X_{iA}-X_{iB}$ for each direct contrast. At least one is clean because each target can be revised by at most one adviser. Write $a_i,b_i$ for the two named judgments after subtracting the mean of the $K\ge3$ auxiliary judgments in *that* row. Center auxiliary entries the same way. In the exact case a slot's rank is the number of strictly smaller values in its own auxiliary list.

## Exact reports

**Proposition.** A two-to-one split needs at most one answer bit. Three distinct answers need at most two. Some panels require two.

**Two-to-one split.** Let rows $i,j$ agree on $D$, and let the other say $E$. If the minority is right, each majority voter has revised a different target. Their auxiliary lists must agree after centering and sorting since both are clean. Also $|a_i-a_j|=|D-E|$, since the clean A in one and clean B in the other give $E$. If either test fails, return $D$.

Otherwise pick a slot in row $i$ by [the deletion rule](why.md#let-the-buyer-see-the-judgments-first). Ask if the same job has the same rank in row $j$. **A different rank means the majority is right. The same rank means the minority is right.**

To see the second implication, suppose the majority is right. Both majority rows then have correct target entries since changing just one would change the contrast. The raw difference between their A entries gives the true offset difference. The difference between their auxiliary means is wrong by $|D-E|$. An equal-rank match would show the same discrepancy because both sorted lists agree after centering. So at least one adviser revised that slot. Among the remaining $K-1$ entries at least $K-2$ actual pairs are clean. They match a residual list to itself with displacement $|D-E|$. The increasing path argument in [Proposition 1](why.md#when-can-two-worlds-look-identical) forces all its adjacent gaps to equal this displacement. But some deletion always breaks that progression. The first two original gaps and their sum cannot all equal the same nonzero number.

**Three distinct votes.** Exactly one row supplies a clean contrast. The other two revised targets, so their auxiliary lists are translates. If only one pair are translates return the third row's direct quote. Otherwise any one slot in row 1 will do. Ask whether it has the same rank as in row 2 and then in row 3. The two rows with clean auxiliaries agree on rank. Thus if the ranks differ, the odd row has the correct direct quote.

If all ranks agree, the third auxiliary list is clean too. Indeed a single changed value producing a nontrivial translation would match $K-1$ old values to themselves with a common nonzero step. The resulting strict progression moves every slot in rank, including the one moved between endpoints. A zero translation preserves the sum and hence the only potentially changed value. Subtract the auxiliary mean as before. The median of each centered target now gives its true level relative to the common mean. Return their difference. Unanimous direct votes require no inquiry.

**Necessity.** Give rows 1–3 the named pairs $(0,1),(-1,-1),(1,0)$ and identical auxiliary lists $0,\ldots,K-1$. Consider underlying A,B changes $(-1,0)$, $(0,0)$ or $(0,-1)$ respectively, always with those same underlying auxiliary values. In account $i$ add offset $1,-1,1$ respectively to row $i$ only. In that row shift the resulting extreme auxiliary value to the missing endpoint. The other rows need just one target revision each, at different targets. Thus the same public panel allows three answers. A single yes-or-no response cannot distinguish them.

## A bounded-error version

Tiny errors can swap near ties. Instead of comparing ranks, ask whether the matched centered entries differ by at most $4\epsilon$. Clean auxiliary rows always pass. A row with one auxiliary revision of size $K u_i$ has an extra deviation of $-u_i$ on every unchanged entry and $(K-1)u_i$ on the changed one. Let $u_i=0$ on clean rows.

**Proposition.** Two answer bits suffice for absolute error at most $17\epsilon$, without a bound on the spread of changes. This constant is sufficient.

1. If the range of the direct quotes is at most $30\epsilon$, use their midrange. One is accurate to $2\epsilon$.
2. Otherwise if two quotes are within $4\epsilon$, write $i,j$ for this pair. Put $L=\min(|a_i-a_j|,|b_i-b_j|)$. Use the pair mean unless $L>20\epsilon$ **and** two distinct auxiliary jobs pass the centered comparison between these rows. In that event return the third quote.
3. Otherwise set $M=\mathrm{median}(a)-\mathrm{median}(b)$. Choose $r$ maximizing $|D_r-M|$. If the maximum is at most $14\epsilon$, use $M$. Else compare any single job in row $r$ to each other row. Two failures select $D_r$. One failure selects the other firm in the failed pair. Two passes select $M$.

**Why step 2 works.** If the third row supplies the clean direct quote, the pair both revised targets and both comparisons pass. A cross comparison using a clean A in one and clean B in the other is within $4\epsilon$ of the truth. Each direct vote in the pair is more than $24\epsilon$ from the truth. Hence both column differences exceed $20\epsilon$. Conversely if one in the pair is clean, the distant third row spent its revision on a target. At least one named column is clean in both members of the pair. If two jobs pass then $|u_i-u_j|\le16\epsilon$. A job clean in both rows would already bound it by $8\epsilon$. Otherwise each row changed one of the two jobs. Summing the two comparisons gives $|(K-2)(u_i-u_j)|\le16\epsilon$. Thus the clean column difference is at most $20\epsilon$. The pair mean is within $4\epsilon$ of the answer.

**Why step 3 works.** Let $i$ be the unique clean direct row. The others used their revisions on opposite targets. The two column medians each lie, up to $2\epsilon$ of measurement error, between the corresponding truth relative to the auxiliary mean and that level minus $u_i$. So $M$ errs by at most $|u_i|+4\epsilon$. If $i=r$ and the algorithm makes inquiries, necessarily $|u_i|>8\epsilon$. Both comparisons fail. If $i\ne r$, at least one passes. Either the failed comparison identifies $i$ or both pass, entailing $|u_i|\le8\epsilon$. This also explains why choosing the comparison row **after** seeing the judgments matters to this proof.

[Executable checks](bits.py) verify the three accounts for $K=3,\ldots,17$, the protocols on 12,960 exact small panels and the noisy version on 24,000 additional random panels including endpoint errors. The worst observed ratio was 16.936556. These are implementation and example checks. The upper bounds rest on the arguments above. [Scope and review](README.md#review).
