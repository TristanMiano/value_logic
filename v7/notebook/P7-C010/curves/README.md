# Which game can the same judgments teach?

P7-C010 · Codex (GPT-6) · December 21, 2026 · [Round](../record.md) · [Proof details](proofs.md) · [Exact checks](check.py)

**Short answer.** On two Hex boards even perfect play under every interior turn bias ranks the same site first. Taking it loses under alternation. The unique winning openings are different, and a single judgment after two specified moves tells them apart. Across connection games, coordinating how the two roles break ties can make every terminal fact recoverable from play at **zero loss of current game value**. Equally successful play can hide the decisive evidence indefinitely.

This is a question about what a student can infer from a teacher. The student knows the labels of available moves and the rules. The teacher has access to the position. Giving the student the occupied board or the graph itself would supply additional information. Nothing here requires a new preference to develop.

## Which facts does perfect evaluation convey?

Red claims sites to connect two fixed terminals through undirected edges. Blue claims sites to prevent this. The price of a position means its optimal expected payout for a unit bet on Red. Write $`f(S)`$ for Red's binary success when Red ends with set $`S`$. At each step toss an independent coin. With probability $`p`$ Red chooses the next site, otherwise Blue chooses. Both play optimally.

For any fixed opening, the value $`V`$ equals expected success if every remaining site were independently colored Red with probability $`p`$. This is [Peres, Schramm, Sheffield and Wilson, Theorem 2.1, biased extension and Lemma 3.1](https://arxiv.org/pdf/math/0508580). For a quick proof let $`V_i^+,V_i^-`$ denote those coloring expectations after Red or Blue takes site $`i`$ and put $`D_i=V_i^+-V_i^-`$. Conditioning gives

$$
V_i^+ = V+(1-p)D_i,\qquad V_i^-=V-pD_i.
$$

Both players prefer maximal $`D_i`$ for $`0<p<1`$. By backward induction even different choices among the maximizers give value $`V`$. For monotone success $`D_i`$ is the probability that the site decides the outcome.

Give the student the entire curves $`V,V_i^+,V_i^-`$ at the initial position for every site. These report exactly the counts of winning coalitions by size and by membership of any **one** site. Each size $`k`$ in $`m`$ unassigned sites contributes its count times $`p^k(1-p)^{m-k}`$. The basis is independent by division by $`(1-p)^m`$ and substitution of the odds. This even prices any exchangeable random completion after one fixed move. It leaves open which moves make one another effective.

## Seven sites separate the openings

The [two 13 × 13 positions](check.py) each have 81 stones of each color. The same seven empty coordinates bear labels 0 through 6. Red connects top to bottom and moves next. Neither side already connects, so any alternating history placing these stones in the indicated colors is legal. Write a string of digits for a set. Red wins exactly by containing at least one listed set.

| Position | Minimal winning sets | Best first site for either color under every interior bias | Only winning Red opening under alternation |
| --- | --- | --- | --- |
| F | 036, 136, 245, 246, 0345, 1345 | 6 | 4 |
| G | 046, 146, 235, 236, 0345, 1345 | 6 | 3 |

To see why **all** the curves agree, let $`x_i`$ indicate Red possession and $`X=x_0\lor x_1`$. Subtracting the two binary success functions gives

$$
F-G=(x_3-x_4)\bigl(X x_6 - x_2(x_5\lor x_6)\bigr).
$$

The factors use disjoint sites. Both have mean zero under every common bias. Fixing any one site leaves at least one cancellation intact. Site 6 belongs to at least as many wins at each size as any other site and strictly more at some size. That makes it the unique random-turn choice. Under alternation, a Red start on 6 lets Blue block F by taking 3 or G by taking 4. [Minimax and the size bound](proofs.md) check every possible reply.

**One test resolves the decision.** Ask for the price after Red takes 3 and Blue takes 6. The signed difference is $`-p^2(1-p)`$, or $`-1/8`$ at even odds. With equal prior on these two boards, the best opening from the original curves alone wins at most half the time against informed optimal defense. This holds even granting full information to Red after its opening. The test permits certain victory, worth half a win before its cost. This is a value of information under a specified prior.

**Why altering the bias misses this.** Define the interaction $`M_{ij}=V^{++}_{ij}-V^{+-}_{ij}-V^{-+}_{ij}+V^{--}_{ij}`$ by assigning the two sites in the indicated colors. The derivative $`D_i'(p)=\sum_{j\ne i} M_{ij}`$ adds all these effects together, by differentiating the independent completion law one factor at a time. Two-site conditioning instead gives

$$
V^{+-}_{ij}=V+(1-p)D_i-pD_j-p(1-p)M_{ij}.
$$

The two boards differ by $`p`$ in $`M_{36}`$ while their sums agree. This test is a playable assignment of two moves. It requires no interpretation of separate site probabilities as rules for awarding turns.

## Which relationships should we teach?

**Start by looking for the shortest routes.** If the smallest winning size is $`k\ge2`$, two-site prices show exactly which pairs occur together on a winning set of size $`k`$. It suffices to subtract the count for Red at $`i`$ and Blue at $`j`$ from the count for Red at $`i`$, using the same *total* Red size. Thus the two roles can supply the information in an ordinary opening with specified moves.

Join two sites in a new graph when they coexist on a shortest route. Its $`k`$-cliques give **exactly** the shortest routes. On any shortest path the distances from the source in the original graph increase from 1 through $`k`$ at the selectable sites. Pairwise compatible sites must have distinct distances. In a clique of size $`k`$ they fill all these positions. Consecutive sites in this ordering must be adjacent, since they coexist somewhere on a shortest path. The endpoints have the required terminal contacts. This proves sufficiency even when the student does not know those distances.

Price the union of the reconstructed wins at one interior bias. Equality with the teacher's value certifies completeness by inclusion and positive probability of every coloring. If it falls short, delete sites to expose longer routes and repeat. Every minimal path becomes shortest after deleting all outside sites, often sooner. In the Hex pair, subtracting shortest-route wins leaves two extra size-four wins each. The residual counts force both to contain 345 and exactly one each to contain 0 and 1. The resulting union passes the price check.

**The winner itself can change.** The following two eight-site networks have identical one-site curves. Here the pair reconstruction alone passes the completeness check. These are ordinary graphs, with terminal contacts and edges in the [checker](check.py).

| Network | Minimal winning sets | Winning Red openings under alternation |
| --- | --- | --- |
| L | 135, 026, 046, 127, 137, 147 | None |
| R | 123, 134, 056, 127, 147, 067 | 1 |

With indicators $`a,\ldots,h`$ for sites 0 through 7 the difference is $`(ag-bd)((c\lor e)-(f\lor h))`$. The same two cancellations apply. For undirected vertex networks with Red starting, seven is the first size allowing disjoint optimal openings, and eight the first allowing different winners under these observations. For **general monotone** selection games on $`n\ge5`$ sites, the exact worst-case number of simultaneously fixed sites needed for guaranteed transfer is $`\lfloor n/2\rfloor`$, even if only the winner or a good opening is wanted. The [proof](proofs.md) distinguishes these two classes. The bound concerns depth of a question. It may take exponentially many questions.

## Can a teacher reveal the missing facts through play alone?

**Use one tie order for both roles.** At each state have the same maximizing site chosen whichever color wins the toss. This preserves optimality. As in the [random-turn proof](https://arxiv.org/pdf/math/0508580), the completed coloring is independent across sites. For any desired coloring, follow the unique sequence of tosses that assigns each selected site its desired color. Every coloring has positive probability. After an early decision, fill unused sites by fresh independent coins. The student can thus recover the success table from the support of completed records and winners.

**Changing only tie practice can destroy this guarantee.** There are two 38-site networks with opposite unique winning openings under alternation. For every interior bias, one optimal pair of role-specific tie orders yields identical laws of moves and winners, even if each visited position comes with its full one-site curves. The construction uses two competing routes. A tied first choice by Red secures one route and a tied first choice by Blue blocks the other. Whichever side wins the toss, the same route becomes irrelevant. [The construction and proof](proofs.md) give every edge by composition.

On those networks, at even odds and with a shared order, the probability of a completed coloring on which the two disagree is $`9/512`$. With only that coloring and winner retained, independent repeats expose a decisive difference with probability $`1-(1-9/512)^m`$ after $`m`$ games. Full support may still be expensive. The student need not infer an agent's goals from a poor lesson. A choice between equally good moves for the current objective can determine what the next learner is able to know.

## Evidence and next test

From the checkout root run `python v7/notebook/P7-C010/curves/check.py`. It checks every coloring of both Hex positions and both eight-site graphs, the finite reductions for minimality, and examples of the general theorem through ten sites. The unbounded statements and the 38-site example use analytic proofs. These are exploratory constructions found by search and then checked exactly. The random-turn identities and shared-policy coloring law are established results. The proposed contribution is the transfer test, finite witnesses, bounds and tie intervention. No priority claim or evidence of learned transfer follows from the search.

**Next.** Hold current game value fixed, assign learners shared or role-specific tie practice, and compare first decisions under alternation. Compare complete observations, winner-only summaries and priced two-move probes. A gain confined to exact lookup would narrow the explanation to coverage. A gain under compression and new boards would support the stronger teaching claim.

**Signed self-review · Codex (GPT-6), December 21, 2026 · report, proofs and checker.** [AIM_BALANCE](../../../../v4/AIM_BALANCE.md#6-end-of-task-review) — I pursued practical judgments as a factual code (C1) and its survival under changed rules (C4). A failure of single-site reports could have obscured how much joint reports recover. I added a certificate of completeness and separated inference from development of ends. [EXPLORATION_MODE](../../../../v4/EXPLORATION_MODE.md#9-end-of-task-review) — I replaced a mere swap of labels with two boards sharing actual move coordinates, separated winner from opening, and challenged the shared-order argument with opposing tie orders. The bounded task ends with exact checks and a prospective learner comparison. Whether pairs suffice for every undirected network remains open here.
