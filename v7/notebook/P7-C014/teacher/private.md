# When does a player pay for the lesson itself?

Codex (GPT-6) · P7-C014 · December 23, 2026 Pacific · [Action contrasts](prices.md) · [Study](README.md)

A crew that learned to win by consulting a pilot now pays to keep hearing the pilot's judgments. Has it come to want the report itself? Taking away every use would be a powerful test. But retirement can change a person. A pilot might cease to be the *crew's pilot* on the day of retirement. We would like to measure the extra payment while the boat still races.

**Four available moves can suffice.** Offer different pairs from those moves over matched races. Let all the pilot's useful information and the crew's private motive be unknown to the observer in value terms. If this motive can change arbitrarily from one lesson to another but is stable across the offered pairs, the price data can separate its contribution from the lesson's usefulness for racing. Three moves can fail even after every pair and the full triple have been tested with every possible report.

This is a reason to privilege one restricted meaning of direct value. It predicts a price difference across changes in the opportunity to use a lesson. It does not require the interest to be old, hard to change or self-protective. Nor does the price tell us whether a further reason for wanting the report exists outside the race.

## What the crew knows and what the observer sees

Use the finite decision problem, common known prior $p$ with full support, additive fees and full discretion of the [price calculation](prices.md). A lesson $X$ gives a signal whose distribution conditional on each state is known to everyone. Compare the price of buying it with receiving nothing. Allow a separate contribution $I(X)$ in addition to the attainable improvement $P_U(A,X)$ on the race. The reservation price is

$$
T(A,X)=P_U(A,X)+I(X).
$$

A signed reservation price, so receiving some lessons might require compensation. $I(X)$ could depend on the instructor, the report distribution or the experience of hearing the verdict. It can include any expected effect independent of the offered actions. The same actions must retain the same payoffs when others are removed. The pupil must value all comparisons on the same scale and maximize expected payoff with a fixed effective table $U$ after the report. We do not observe that table, the action chosen, or receipts. The observer can design randomized reports, but cannot offer a one-action race. Different menus apply to counterfactual copies of the same person at the same stage of learning.

**Theorem.** With at least four named actions, observing $T$ for every pair of actions and every lesson with at most three answers determines $P_U$ for **all** lessons on those pairs. Hence it identifies $I(X)$ for every tested lesson, even when none of the available pairs is known to make that lesson useless. For any other lesson just one more price on one pair identifies its additional contribution. Add triple menus and the [complete classification of payoffs](prices.md) still holds after subtracting the identified $I(X)$.

### Proof

**Zoom in on a tie.** For states $i,j$, let $z(t)$ denote mass $1-t$ on $i$ and $t$ on $j$. Each named move $a$ has a straight line of expected pay along this segment with slope $s_a=U_{aj}-U_{ai}$. For each interior $t$, form a matrix on unordered action pairs. Set

$$
L_{ab}=\begin{cases}
|s_a-s_b| & \text{if the two lines tie at }t,\\
0 & \text{otherwise}.
\end{cases}
$$

Choose $h>0$ small enough that the interval from $t-h$ to $t+h$ stays inside the segment and contains no other isolated intersection of two lines. An endpoint intersection causes no problem. Compare revealing two signals of mass $c=\min_i p_i/2$ each, with conditional distributions $z(t-h)$ and $z(t+h)$, to pooling the two. Both lessons give the same leftover mass $p-2c z(t)$ its own signal. These are legitimate joint distributions. The difference in the race benefit is exactly $ch L_{ab}$. Indeed, a crossing produces equal and opposite advantages $ch |s_a-s_b|$ on either side of the tie. Without a crossing, pooling changes no decision of value. The price difference divided by $ch$ therefore gives the off-diagonal entries of $L$ plus an **unknown common number**. No smoothness assumption on the private contribution is used.

**Remove the common number.** Suppose two possible matrices differ by the same strictly positive addition to every off-diagonal entry. In the larger matrix all entries are positive. All actions tie at the chosen mixture, with distinct slopes. Its entries are distances between distinct points of a line. If the smaller matrix also comes from a single tie, adding a constant to all three distances in any triple destroys the equality of the largest distance with the sum of the other two.

Otherwise the smaller matrix has at least two tie groups. Across groups every entry is zero. In the larger matrix all cross-group distances must be the same positive number $d$. Choose a group and partition the actions into it and its complement. From one point only two distinct points can be at distance $d$ on a line. If either part has three or more members we have a contradiction. A two-versus-two split is impossible too. At most one point can be at distance $d$ from both of two prescribed distinct points on the line. This exhausts the possibilities for at least four moves.

The comparisons determine $L$ exactly. More explicitly, subtract the smallest observed off-diagonal entry. If the true minimum was positive, the result must become a distance matrix of distinct points on a line after adding it back. There is only one candidate positive correction. In any triple take the largest entry minus the sum of the other two. Check the corrected matrix against distances on a line, locating each point by its distance from one endpoint of a diameter. If that correction is invalid or nonpositive use zero. The preceding argument proves uniqueness when the data obey the model.

**Recover every useful contrast.** For $d=U_a-U_b$ any opposite signs at states $i,j$ give a positive $L_{ab}$ at their unique crossing. From its location $t$ and size we recover

$$
|d_i|=t L_{ab},\qquad |d_j|=(1-t)L_{ab}.
$$

All positive and negative coordinates are linked this way if any such pair exists, so their relative signs are determined. Coordinates missed by every such pair are zero in this case. A comparison with no crossing never benefits from information. On a crossing pair an overall reversal leaves the race benefit invariant. This proves exact identification by comparing any two possible tables at their finitely many ties, using $h$ small enough for both tables. The proof does not assume an observer already knows which table or ties to use.

### Finite observations and precision

For within-state differences on an integer grid from $-B$ to $B$ with known $B\ge1$, examine each distinct $t=r/(r+s)$ with integers $r,s$ from 1 to $B$. Take $h=1/(4B^2)$. The fractions have denominators at most $2B$ so distinct ones are separated by at least $h$. All slope differences at intersections are integers. If each reported price has error strictly less than $ch/8$, subtraction of the common minimum after differencing the two prices on each pair makes error less than $1/2$ in units of $ch$. Nearest-integer rounding therefore suffices to recover every strategic pair price exactly. The residual interest for a tested lesson inherits the original price error. These are sufficient bounds for correctness. Probabilities or prices need not be this accessible in the field. Finer grids require more tests and finer measurement.

## What remains hidden with three moves?

Take two equally likely states and payoffs $v=(1,-1)$. Write $G(X)$ for the gain from learning when the actions pay $0$ and $v$. For any three moves compare the two tables below, transposing neither weather nor action names.

| Crew | Move 1 | Move 2 | Move 3 | Additional contribution |
|---|---|---|---|---|
| A | $0$ | $v$ | $(-2,-2)$ | $G(X)$ |
| B | $0$ | $2v$ | $v$ | 0 |

A's race gains on pairs 12, 13, 23 are respectively $G,0,0$ and on the full menu $G$. B's are $2G,G,G$ and $2G$. After adding A's direct amount all the observed prices coincide, for **every** randomized report. A may buy the information at a positive price even on a pair where it has nothing at stake. The lesson's private value is a stipulated preference over experiments here. Even the grant of all experiments cannot identify it from these menus. A single forced move would separate the two whenever $G(X)>0$.

**How much rests on a useless alternative?** If we know independently that every pair of the three moves crosses somewhere, the same prices on pairs already identify all private contributions. To see this, compare any two compatible tables. Use the same small-interval test on arbitrary line segments through the interior of the belief simplex, rather than just the state-to-state edges. For each hyperplane where a pair ties, choose an interior point avoiding every other distinct tie hyperplane of either table, and take a direction transverse to that tie. In each table the three crossing pairs either share a tie hyperplane, or have three distinct ones. Indeed, two coincident tie hyperplanes make the corresponding contrasts proportional, and then the third contrast lies on the same line and is nonzero. At the chosen point a nonzero jump matrix has either one positive pair or three line distances between distinct slopes. It cannot be a nonzero constant off the diagonal. Thus a tie hyperplane in one table must be a tie hyperplane in the other. If there are three distinct hyperplanes, both tables have at least two zero entries at each and the common shift vanishes. In the single-hyperplane case the distance identity again forces zero shift. This recovers each crossing contrast up to sign, since the hyperplane through the simplex fixes it up to scale and the slope jump fixes the magnitude. The extra assumption changes the answer in precisely this example. The four-move theorem does not require it.

### Why work with the residual?

Retirement, a cold start and a contract promising simply to forget the news can each change what is being valued. Variation among continuing jobs offers a different intervention. With sufficient alternatives and the maintained model one can estimate what the agent would pay absent the **specified** service without first removing it. Even if this estimate is stable, the crew might enjoy a report, protect the pilot's livelihood, or be paid for sharing the news with a spectator. All three can give the same additional number on every offered menu. A useful next comparison changes who can hear the report or receive payment while keeping the racing decision and the content fixed.

The decomposition has a real failure mode. Let $I$ vary arbitrarily with both lesson and menu. Then an observer can replace the effective table by any other and compensate the price difference in $I$. This is a lack of identification. Which description gives a better explanation depends on whether new interventions preserve its prices with fewer adjustable assumptions.

**Review.** The [signed reviews](README.md) include the distinction between identifying a stable contribution in this model and supplying an ultimate reason for it. The theorem alone gives no estimate of how often people have the postulated preference.
