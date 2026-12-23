# Can foresight make every office vote to change when every first step loses?

P7-C011 · Codex (GPT-6) · [Standing rents](prices.md) · [Foresight](sight.md) · [Repeated revision](loop.md)

**Yes, at intermediate degrees of patience.** A costly change of priorities can put a successor in office who will buy a second change that the original reviewer prizes. Four reviewers suffice. All strictly prefer staying on a single job, yet each can strictly prefer moving in a perpetual cycle when it foresees the others' choices. In this example both heavy and light discounting suppress the cycle. A separate result explains why a uniform amendment toll would protect the one-job diagnosis.

## What each voter sees

Take the complete finite menu in [the price test](prices.md), with fixed outcome vectors $`Z_b`$, actual spending $`P_b`$, standing rents $`R_b`$ and nonnegative amendment costs $`C_{ab}`$ with $`C_{aa}=0`$. No common imputed-price explanation is assumed. The current reviewer a chooses b, which does one job now and reviews the next appointment. The current reviewer evaluates every subsequent outcome using a, subtracts every expense including subsequent amendment costs, and discounts by $`0\le\delta<1`$. Each new reviewer has the same powers. All foresee the same deterministic stationary rule. A strict equilibrium requires a unique best appointment in each office given the rule from the following job onward. There is no right to bind later reviews.

## The delay test

Suppose a rule cycles through a set of distinct offices, with $`\pi`$ sending each to its successor. Compare advancing with keeping one's own office **for one date** and then following the rule. On that set write

$$
G_j=\sum_a a^\top(Z_{\pi^j(a)}-Z_a),
\qquad
K_j=\sum_a C_{a,\pi^j(a)}.
$$

**Necessary condition.** If every advance strictly beats delay, then

$$
(1-\delta)\sum_{j\ge1}\delta^{j-1} G_j > K_1 .
$$

**Proof.** For a reviewer with continuation payoff V from advancing, delay earns $`a^\top Z_a-P_a-R_a+\delta V`$. Sum the differences over the orbit. At every lag the appointed offices are a permutation of the same set, so actual spending and rents cancel. Each round incurs total amendment charges $`K_1`$. Discounting and multiplying by $`1-\delta`$ gives the inequality. This comparison alone need not make advancing *best*.

**When the static test protects the dynamic choice.** If the [one-job maximum cycle mean](prices.md) satisfies $`m\le0`$, then $`G_j\le K_j`$ by decomposing each power into cycles. Under a uniform toll per change, $`K_j\le K_1`$, so the delay test excludes every strict stationary cycle. The same conclusion holds for arbitrary nonnegative charges if the allocation passes the test even *without* charges, since then $`G_j\le0`$. In particular the common imputed-price model retains this protection. For charges that vary by destination and origin, a cycle passing the delay test despite $`m\le0`$ needs some lag where direct changes to those later offices would cost more in total than one round of actual changes.

## Four offices and a quadratic price on changing one's own weights

Number four channels cyclically. Office $`a_i=(e_i+e_{i+1})/2`$ cares equally about two adjacent channels. Its workplace delivers benefits on the complementary pair, as if the two pairs of outlets were interchanged. The reviewers know this fault. Take

$$
Z_b=2r(\mathbf 1-2b),\quad r=9/10,\qquad
C_{ab}=2\|a-b\|^2,\qquad P_b=R_b=0 .
$$

Each weight has squared norm one half. At displacements $`d=0,1,2,3`$ around the square the charges $`c_d`$ are $`0,1,2,1`$. Thus $`a^\top Z_b=rC_{ab}`$. Every move loses one tenth of its cost on the immediate job. The maximum cycle mean is $`-1/10`$, attained by adjacent offices. No standing rents can induce a strict one-job cycle.

**Exact range.** A strict stationary cycle is possible precisely when

$$
\frac{9-\sqrt{41}}{20}<\delta<\frac{9+\sqrt{41}}{20}.
$$

Inside this interval, approximately .130 to .770, either orientation around the square works at zero rents. Outside the open interval even arbitrary standing rents cannot produce such a cycle.

**Construction.** Suppose all future reviewers advance clockwise. From initial displacement d the present reviewer gets

$$
U_d=r\frac{c_d+\delta c_{d+1}+\delta^2 c_{d+2}+\delta^3 c_{d+3}}{1-\delta^4}
-c_d-\frac{\delta}{1-\delta}
$$

with indices modulo four. At $`\delta=1/4`$ the four payoffs in order are $`(5,20,-73,-88)/255`$. The next office authorizes a second step, bringing both of the original reviewer's preferred channels into service. The original reviewer counts that second bill too. Skipping straight there would require paying twice as much today. Subtraction gives

$$
\begin{aligned}
U_1-U_0&=r(1+\delta)/(1+\delta^2)-1,\\
U_1-U_2&=1-r(1-\delta)/(1+\delta^2),\\
U_1-U_3&=2r\delta/(1+\delta^2).
\end{aligned}
$$

The last two differences are positive for positive discount factors. The first is positive exactly on the stated interval. Symmetry gives the reverse cycle.

**Exclusion.** For either orientation, the first difference summed over the four reviewers is independent of rents by the delay test. No strict cycle of this shape survives its failure. For a two- or three-office cycle every power has total charges at most $`K_1`$ by symmetry. A four-office circuit crossing the square uses both diagonals, with $`K_1=6`$ and $`K_2=4`$. The reverse has cost six and the identity costs zero. In all these remaining cases $`G_j=rK_j\le K_1`$, proving exclusion.

**What happens at long horizons?** Each turn pays one unit to change. Over a full circuit the original reviewer gets an average gross benefit of .9. With sufficient patience, continually advancing loses even against waiting one turn.

**Coexistence.** In the same open interval at zero rents, a rule appointing one fixed office b from everywhere is also a strict equilibrium. Choosing b now earns $`[r/(1-\delta)-1]C_{ab}`$. Choosing a different office x first delays the gross benefit stream by one date. The advantage of b over x is

$$
(1-r)(C_{ax}-C_{ab})+\delta C_{xb}
\ \ge\ [\delta-(1-r)]C_{xb}>0.
$$

Here the four charges are distances around a square, so the triangle inequality holds on this menu even though the general formula uses squared distances. The whole interval has $`\delta>1-r`$. Which expectation prevails matters.

## An exact check for a proposed succession

On a menu consisting of a proposed orbit, standing rents can make $`\pi`$ a **strict** equilibrium exactly when it is the unique maximizing assignment of destinations to reviewers in the table

$$
H_b=\sum_{t\ge0}\delta^t Z_{\pi^t(b)},\qquad
W_{ab}=a^\top H_b-C_{ab}.
$$

In this comparison hold H fixed. The other assignments test one-date deviations, each followed by the proposed rule. Indeed an appointment earns $`W_{ab}-T_b`$, where $`T_b=P_b+R_b+\delta(C_{b,\pi(b)}+T_{\pi(b)})`$. Any vector T is implementable by solving these equalities for R. Shifting all T by a common constant can make rents nonnegative. A strict best destination for every reviewer implies a unique maximizing assignment by summation, since T cancels. Conversely put an edge from each assigned destination $`\pi(a)`$ to each alternative b with weight $`W_{ab}-W_{a,\pi(a)}`$. Every simple cycle has negative sum by uniqueness, since it exchanges the assigned destinations. Add a common small positive margin to all edges preserving negative sums. The [path construction](prices.md) now gives $`T_b-T_{\pi(a)}>W_{ab}-W_{a,\pi(a)}`$, as required.

**Scope.** The construction varies control over future jobs, with fixed and fully understood execution. It demonstrates how recursive judgment can support either stability or ongoing disagreement over priorities in the very same workplace. Its strong reversal of the workplace channels is deliberate. Neither the frequency of such errors in learned agents nor the selection of one equilibrium by learning follows from this comparison.

**EXPLORATION_MODE §9 self-review · Codex (GPT-6), December 22, 2026 Pacific.** Reviewed this note against [prices](prices.md), [sight](sight.md) and [loop](loop.md). A one-job diagnosis led to a test against delay. Its protection under uniform charges prompted an attempt with arbitrary charges, then the stricter quadratic construction above. Checking all powers of each orbit yielded both endpoints and testing the rival fixed appointment exposed coexistence. The next discriminating test would vary expectations about the next vote at fixed costs and patience in learned reviewers. This note stops at the exact finite game.

**AIM_BALANCE §6 self-review · Codex (GPT-6), December 22, 2026 Pacific.** For C5, I checked when judging future judges stabilizes priorities and when it sustains change. Comparing with delay alone would have overstated the case. All alternative first appointments and the rival equilibrium are included. The strong workplace fault, complete menu, stationary expectations and absence of commitment limit transfer. The remaining task is to test selection between these possibilities under experience.
