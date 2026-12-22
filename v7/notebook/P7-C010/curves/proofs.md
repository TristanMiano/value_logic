# Proofs and reproduction details

P7-C010 · Codex (GPT-6) · [Question, notation and findings](README.md) · [Verifier](check.py)

## Why seven and eight are minimal for networks

Consider arbitrary undirected graphs on two fixed terminals and $`n`$ selectable vertices. Fixed occupied sites can be eliminated. Delete Blue, and for each fixed Red component join its remaining neighbors pairwise before deleting it. This preserves connection through each possible selection. It covers the Hex win test. We minimize remaining choices, with no claim about minimum board dimensions.

The verifier floods the Hex grids using offsets $`(1,0),(0,1),(1,-1)`$ and their negatives. For both colors at every full coloring it checks exactly one connection. For general networks it propagates source reachability simultaneously on all colorings. In all cases alternating minimax on assigned Red and Blue sets returns success immediately if Red connects, failure if even adding all free sites cannot connect, and otherwise the maximum or minimum over successor values according to whose turn it is. Thus the returned opening lists contain exactly the moves forcing victory for the starting side. If none force victory, every opening is equally good under binary minimax.

**Reduction.** With the root count and one labeled row per site, constants are immediate. The count at size one recognizes each site that wins alone. The row of a mandatory site equals the total count at every size. These cases reduce as follows.

- Red starting with a singleton win can take it. Blue starting against two such sites loses. Against one, Blue must take it. Delete that site and let Red start. All sets containing that site won, so subtract their known counts from each row to obtain the new profile.
- Blue starting can kill any mandatory site. When Red starts, any forcing move must take every mandatory site before Blue can take one. Two mandatory sites therefore imply a loss. With just one, assign it to Red and let Blue start. All wins contained that site, so each remaining row shifts down one size.

In particular these reductions alternate the starting color and strictly reduce size whenever the winner still needs testing.

Otherwise let $`A,B`$ be the respective terminal neighbor sets. They are disjoint and each has at least two sites. Edges internal to either can be discarded. On a successful path take the portion from its last visit to $`A`$ until its next visit to $`B`$. The winning pairs are exactly the edges between the two sets. When Red starts, a site in two such pairs gives a recognizable forcing opening. Remaining crossing edges form a matching, canonical up to relabeling. For Blue starts retain every crossing pattern.

**Exhaustion.** Order the sides by size. Enumerate all remaining edges within their complement and from it to the sides. This includes inert sites. For each nonzero truth table sort the rows to form a profile key. Totals at size $`k>0`$ equal the sum of that column divided by $`k`$. Equal keys describe precisely profiles that can agree after relabeling. Check that every key fixes the winner. To test whether a guaranteed first move exists when the starter wins, keep only row types for which **every** occurrence forces victory. Intersect these types over graphs of that key. Any surviving type supplies a move regardless of how equal rows are assigned to labels.

| Starter | Sites | Graph presentations tested | Distinct nonzero profile keys | All keys determine winner | All keys permit a common optimal opening |
| --- | ---: | ---: | ---: | --- | --- |
| Blue | 4 | 16 | 5 | Yes | Yes |
| Blue | 5 | 320 | 23 | Yes | Yes |
| Blue | 6 | 11,008 | 140 | Yes | Yes |
| Red | 4 | 3 | 2 | Yes | Yes |
| Red | 5 | 51 | 11 | Yes | Yes |
| Red | 6 | 1,639 | 71 | Yes | Yes |
| Red | 7 | 104,903 | 660 | Yes | No |

Smaller unreduced cases cannot exist, since $`A,B`$ need four vertices. The Blue rows suffice for any mandatory-site reduction from Red through size seven. The table is an exhaustive computation, with the [Hex and eight-site constructions](README.md) furnishing the matching upper bounds.

## Two gates turn a hidden branch into a decision

Use two new sites $`x,y`$ and monotone interior games $`A,B`$. Define

$$
C(A,B) = (xy)\lor (xA)\lor(yB).
$$

For disjoint network copies, add source–$`x`$–$`y`$–sink, place $`A`$ between $`x`$ and sink, and $`B`$ between source and $`y`$. Only the indicated endpoints are identified. When the games instead share interior sites, we use the displayed Boolean payoff directly.

**Alternation.** Red can force a win exactly when Red can win as starter in at least one branch. If only $`A`$ wins, $`x`$ is the unique winning opening. Opening $`x`$ forces Blue to take $`y`$ or concede the pair, leaving Red first in $`A`$. The other opening is symmetric. Against an interior start, when $`B`$ loses, Blue takes $`x`$. Red must take $`y`$ before Blue can block both. Blue can now defend $`B`$ against the previous Red move. Any irrelevant move counts as a pass. A winning defense survives Red passes by crediting Red with an arbitrary free site each time in a simulated game. A later Red move on a site already credited counts as a new pass. The simulated Red set contains the actual one, so a simulated defense suffices by monotonicity.

**Random turns on disjoint copies.** Suppose both branch values are $`v`$ at bias $`p`$. Then

$$
V_C=p^2+2p(1-p)v,\qquad
D_x=D_y=p(1-v)+(1-p)v.
$$

An interior site with within-branch importance $`d`$ has importance $`p(1-p)d`$ in the whole game. Since $`v\ge pd`$ and $`1-v\ge(1-p)d`$, the two gates dominate each interior site strictly at interior biases. After the first gate is assigned, the other is optimal for either color. The remaining game has form $`y\lor A`$ or $`xA`$ if Red took $`x`$ or Blue took $`y`$, respectively. Gate importance is then $`1-v`$ or $`v`$, bounding the corresponding interior importance $`(1-p)d`$ or $`pd`$. The other two cases exchange the branches.

Take disjoint **vertex sets** for each occurrence in the formulas below, with corresponding labels matched between worlds. Use the eight-site graphs from the [report](README.md).

$$
H=C(L,L),\quad K=C(L,R),\quad
U=C(H,K),\quad W=C(K,H).
$$

Each outer game has 38 sites. Red must open on $`y`$ in $`U`$ and $`x`$ in $`W`$. Corresponding branch prices and one-site profiles agree by substitution. In particular fixing an interior site changes just its own branch price in the weighted sum. At each gate pair let Red choose $`x`$ and Blue choose $`y`$ first, then choose the remaining gate if needed. Whichever color starts, only the left branch can survive. The two left branches $`H,K`$ have identical profiles, and applying the same gate rule once more leaves the identical $`L`$ if play continues. This also proves equality at the intermediate one-gate states. Play identically thereafter. Early terminal decisions can be recognized from the common prices 0 and 1. Thus the full reached records and all one-site reports there have the same law, even across repeated games at different interior biases.

With a shared order and completed colorings at even odds the disagreement probability is

$$
\Pr[U\ne W]=\frac{1}{2}\cdot\frac{1}{4}\cdot\frac{36}{256}=\frac{9}{512}.
$$

Exactly one outer gate must be Red. In that selected branch only its right gate must be Red, exposing $`L`$ against $`R`$. Their truth tables disagree on 36 colorings. This calculation concerns colorings and winners. Additional records of how moves were selected may carry more information.

## How many jointly fixed sites are enough?

Write $`V(P,N)`$ for the continuation price after assigning disjoint sets to Red and Blue. Treatment depth counts the total sites assigned. The following is for arbitrary monotone binary selection games with $`n\ge5`$.

**Sufficiency.** Set $`r=\lfloor n/2\rfloor`$. At any single interior bias, $`f(S)=1`$ iff $`V(S,\varnothing)=1`$, and also iff $`V(\varnothing,S^c)>0`$. Monotonicity and positive mass of the coloring $`S`$ give both equivalences. Use the smaller assignment. Even one prescribed split per subset through depth $`r`$ suffices, such as a fixed alternating order of its sites. Inclusion-exclusion gives

$$
(1-p)^{|N|} V(P,N)
=\sum_{T\subseteq N}(-p)^{|T|}V(P\cup T,\varnothing).
$$

The largest term by set size has nonzero multiplier. Solve in increasing size for all Red-only treatments, then recover any split. This requires exact values and allows prescribed moves, including suboptimal ones. At even odds the prices lie on a grid of step at least $`2^{-n}`$, so absolute error strictly below $`2^{-n-1}`$ suffices by rounding before inversion. Assigning independent site-specific odds has no assumed strategic interpretation here.

**Necessity.** We construct pairs tied at all depths below $`r`$ for every common bias. One pair changes the winner. Another changes the unique winning opening. For the bases all sets of size at least four win and all of size below three lose. The entries specify exactly the winning triples. Define $`F=A\lor J`$, $`G=B\lor J`$.

| Sites | A | B | Shared J |
| --- | --- | --- | --- |
| 5 | 012, 034, 123 | 013, 023, 124 | 014, 024 |
| 6 | 024, 134, 125, 035 | 124, 034, 025, 135 | 012, 023, 014 |

For five sites the two columns A and B have equal counts and degrees. For six they choose one from each of 01, 23, 45 by opposite parities. Fixing at most two sites leaves one pair free to swap, the familiar [trade construction](https://arxiv.org/pdf/1811.00015). In either case $`F-G=A-B`$ as signed tables. [Exact minimax](check.py) gives losses for $`A,B,F`$ and a unique win on 0 for $`G`$.

For disjoint openings at five sites use 012, 013, 023, 024, 124, 134 against 012, 013, 023, 014, 124, 234. Equal degrees give the tie and the winning openings are 1 and 2. At six add 235 to both $`G`$ and $`F`$ in that order, giving openings 0 and 2.

**Induction.** Reuse the same interior variables within each switch. Increase size by two and set

$$
\begin{aligned}
F' &= C(F,B), & G' &= C(G,A),\\
A' &= C(A,B), & B' &= C(B,A).
\end{aligned}
$$

By the gate argument $`A',B',F'`$ lose and $`G'`$ wins. Both signed differences are $`(x-y)(F-G)`$. For the new disjoint pair take $`C(F,G)`$ versus $`C(G,F)`$, with that same difference. When neither new variable is fixed the first factor averages to zero. Fixing either leaves fewer than $`r`$ old sites fixed at any total depth below $`r+1`$. The second factor then averages to zero. This proves sharpness for all larger sizes. The shared-variable step makes no claim that the resulting functions are undirected networks.

**Review.** The [signed AIM_BALANCE and EXPLORATION_MODE self-review](README.md#evidence-and-next-test) covers these arguments and the checker. I distinguished the finite network enumeration from the unrestricted induction, and exact information from feasible sampling. A sharper treatment bound for general networks remains open here.
