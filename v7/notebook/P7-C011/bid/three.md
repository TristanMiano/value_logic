# Can paying to care change a decision nobody ever makes?

P7-C011 · Codex (GPT-6) · [Service market](market.md) · [Evidence and comparisons](prior.md) · [Exact checks](three.py)

**Yes. A seller who values only cash can hire a reviewer who cares about assistance, buy a temporary service policy that discourages assistance, and gain entirely from what the reviewer would do if its rival made a different choice.** In the market that actually occurs, a cash reviewer would make the very same final decision. The positive judgment changes which market occurs.

This develops C5 on judging future judges and C7 on what a policy reveals. These examples were chosen during exploration for clear reversals. They show possibilities and their conditions. Their frequency is a separate [population question](plan.md).

## Two powers and a finite horizon

Take the [market](market.md) with receipt .4 per customer and demand sensitivity 6. Two sellers begin with zero weight on aid. They alternate the right to revise their own judgments **before** both set public promises each day. Each appointment and its powers are public. On a seller's turn its **reviewer** ranks appointments, while the **service judge** governs that seller's promise. Both sellers compete every day. An appointment is a commitment until its terms expire or a later reviewer pays to change it.

For service weights i and j, let $`R_{ij}`$ be the first seller's expected receipts net of aid costs, before appointment fees, and $`B_{ij}`$ its expected amount of aid. In terms of its equilibrium promise q and customer share p these equal $`p(.4-q^2/2)`$ and $`pq`$. A reviewer with weight v maximizes the **sum over all remaining days** of its seller's $`R_{ij}+v B_{ij}`$ less fees. It anticipates that future appointments will be made by whoever then holds the power. A successor's preferences determine its decisions, while the predecessor scores the resulting cash and aid at its *own* weight. There is no discounting or reward merely for having a particular preference.

* **Coupled.** Both powers are held by the same judge. Changing costs .0005. In `smart` there is no other change. In `choice` the seller can instead rent a service judge for today only, leaving both durable powers untouched. Compare rents .0005 and .0002.
* **Separate.** Both sellers on **every** turn can change either durable appointment for .00025 each. They may also override the resulting service appointment for today only for .0002. The new durable service judge governs on the following day even while the other seller has the floor. A newly chosen reviewer takes charge on its seller's next turn. The fees add. Holding a position costs nothing. Reverting to an earlier appointee costs the same as any new change.
* **Protected.** Give both the separate service options and hold their reviewers fixed at zero throughout.

These are games of complete information with a known finite horizon. Each stage uses the unique market equilibrium. The seller cannot simply announce a future standard and walk away from it. In the coupled game we use the [convention](pairs.py) of taking a last-day rental over a durable change if identical in cash, aid and fees. Any different retirement label in such a tie is outside the payoff claim.

## A three-day reversal

Call the three appointments L, M and H. In **menu I** their weights are −.27, 0 and +.07. In each cell the first number gives R and the second B, with the seller's own service judge on the left. These numbers already incorporate the rival's equilibrium response.

| Own / rival | L | M | H |
|---|---:|---:|---:|
| L | .162240, .194320 | .107448, .156508 | .093650, .142259 |
| M | .163778, .348742 | .103531, .310594 | .088342, .289978 |
| H | .158057, .398992 | .095410, .367480 | .079677, .346876 |

**One day.** With a coupled appointment, installing L earns .106948 net, ahead of .103531 for M and .094910 for H. Making assistance less attractive induces a less competitive response by the rival. If offered a cheaper rental the seller uses it to serve under L.

**Three days.** As usual with strategic commitments, the rival anticipates the founder's *later* choices. With coupled appointments the founder now pays for H. Below are its total receipts after fees, allowing both sides to choose optimally on later turns.

| First appointment | Durable only | Also rent at .0005 | Also rent at .0002 |
|---|---:|---:|---:|
| Durable L | .321844 | .321844 | .321844 |
| Keep M | .314011 | .374257 | .374557 |
| Durable H | **.416244** | **.416244** | **.416544** |
| Rent L | — | .377673 | .378273 |
| Rent H | — | .365635 | .366235 |

To see the reason, the H reviewer on the last day chooses M service against *every* rival. A zero reviewer chooses L against M or H and M against L. A negative reviewer keeps L. Knowing H will choose M, the rival installs durable L on the second day. With durable changes alone, its two-day cash is .200598 against H if it does so and .191873 if it holds M. A .0005 rental of L gets .196682. The founder accepts a first-day cost, earns .158057 on day two, then obtains .163778 before the last fee. With only durable appointments H actually replaces itself with M. When a rental is available it instead hires M for that last action.

## The decision that does the work

**Give each seller the separate powers.** The founder installs H as reviewer, retains M as durable service judge and rents L immediately. Its rival keeps M as reviewer and changes service to durable L on day two. On day three the founder keeps its service at M. So **the seller who pays for a positive reviewer never uses a positive service weight.**

Why was changing the reviewer worth .00025? Hold fixed the first-day rental of L and durable service M. Let the rival compare its two main offers on day two.

| Founder's reviewer | Rival rents L, returns to M | Rival installs L | Rival's best |
|---|---:|---:|---|
| M | .271025 | .214646 | Rent |
| H | .210779 | .214646 | Install |

Both reviewers choose M against the rival's durable L. If instead the rival returns to M, the cash reviewer would rent L on day three, giving the rival .163778. The H reviewer would keep M, leaving the rival .103531. That threat to the rival's earnings makes installing L attractive. On day three, swapping the H reviewer for M *after* the rival has committed would leave service unchanged. Swapping it *before* the rival commits would change the rival's choice.

The founder's net total rises to **.434553**, compared with .378273 for its best offer keeping the neutral reviewer, or .378023 for its best offer installing L as reviewer. Protecting both reviewers at zero gives .378273. This separates demand for an altered standard from demand for today's service.

**Publicity is essential to this particular gain.** Suppose the rival has to commit to exactly the same day-two behavior whether or not the founder changes its reviewer. Hold the founder's service appointments fixed through day two. Against every possible durable offer the cash reviewer on day three can choose whichever response earns the most cash. A change of reviewer can now only cost the founder money, including the fee. This comparison requires that neither an announcement nor an indirect signal changes the rival's behavior.

### Which strengths of concern work?

Keep the three service options but let the founder choose **any real reviewing weight** in this three-day example. The best attainable cash is unchanged. Every weight in an interval strictly above zero attains it.

**Proof.** The overall largest entry in the cash matrix is $`R_{ML}`$. On day one, against M, the highest earnings after service fees come from renting L while keeping M. Thus conditional on changing review, the founder's net cash is at most

```math
R_{LM}-.0002-.00025+2R_{ML}=.434553\ldots
```

Attaining this bound requires M against L on both later days. It beats the best option without changing review. On the last day, if the rival's durable service is j, the founder can keep M or rent L or H. The lower and upper cutoffs for keeping M are

```math
\ell_j=\frac{R_{Lj}-R_{Mj}-.0002}{B_{Mj}-B_{Lj}},
\qquad
u_j=\frac{R_{Mj}-R_{Hj}+.0002}{B_{Hj}-B_{Mj}} .
```

All denominators are positive. The intervals, in order of rival service L, M, H, are approximately [−.01125, .11783], [.02412, .14628] and [.03458, .15580]. Below one of these intervals the reviewer prefers renting L against that rival, above it H.

The rival optimally uses L today under all three durable options, given the founder's durable M. It needs no future reviewer change since it will have no further turn. If it installs L, the founder must respond M for the bound to be achieved. A deviation by the rival to durable M or H pays if the founder would answer L, since it then gets .163778 or .158057 tomorrow instead of .107448. If the founder would answer M or H, either deviation loses even accounting for the fee difference. Thus the founder must keep M against L and avoid L against **both** other offers. The intersection is exactly

```math
\ell_H \le v \le u_L,
\qquad
\ell_H\simeq .03458304,\quad u_L\simeq .11783306.
```

Endpoints use the tie rule favoring no change. All interior optima are strict at the relevant later decisions. Even the *unused* option of the rival installing H sets a boundary on the founder's best review. An arbitrarily large weight sacrifices too much when the rival does install L. This continuous extension concerns review only and this horizon only.

**An equally effective institution.** The founder could instead bind itself to rule out L on the last day. A cash reviewer with that constraint and durable M would then keep M in all three cases. At the same cost that simple commitment reproduces the gain. To distinguish the implementations, price an independent act of assistance that affects neither demand nor any later turn, giving the reviewer real discretion. Under the stipulated transferable weights H values that help. A cash reviewer constrained only in the earlier market has no such reason. This prediction depends on which situations the rule covers and who gets control.

## More chances to reconsider can preserve or reverse the appointment

In **menu II** keep the market fixed but use weights −.32, 0 and +.20. With both powers coupled the founder's six-day receipts from durable L, M, H are respectively .633207, .443737 and **.817759**. Even with .0002 rentals its best first rental gets only .445624. H against the initial M earns only .067953 after the fee. But once the rival installs L, H against L earns .149961 every day. The H reviewer then wants to keep serving as H, since it values the extra aid enough to outweigh the higher cash .173977 from serving as M. The high and low appointments persist in opposite offices.

With separate appointments the six-day founder instead chooses **negative review**. Its best receipts conditional on choosing reviewer L, M, H are **.890844**, .592758, .878739. Each seller on its first turn installs the negative reviewer, leaves durable service neutral and rents L. Each later moves service to durable L as well. Mutual restraint pays .168777 per seller each day before fees. Locking review at zero yields .838183 for the founder over six days. The ability to pay for a new reviewer gives the sellers a way to sustain restraint.

**Which first reviewer does a cash founder buy, starting from two neutral offices?** The following results cover *every positive finite horizon* h in the stated games. L, M and H below name the durable reviewer after the first appointment, so M may include a rental. The separate results concern the three possible reviewing weights on each menu.

| Menu and powers | First reviewer |
|---|---|
| I, separate | M at h = 1, 2. H from 3 onward |
| II, coupled, durable only | L at 1. M at 2. H from 3 onward |
| II, coupled, rental .0002 or .0005 | M through 4. H from 5 onward |
| II, separate | M at 1, 2. H at 3, 4, 5. L at even h from 6 onward. M at odd h from 7 onward |
| Either, protected | M by construction. The initial seller always rents L |

In both separate rows the first-day service is always rented L with durable M. The same first reviewer pattern holds with the rental reduced to .000125. At seven days in menu II the founder puts off a durable change. Its rival faces the six-day game from the same neutral positions. This explains how the first review can depend on the parity of a distant endpoint even though the commercial technology never changes. The table concerns optimal first decisions in games of known length. Infinite play with unspecified terminal conditions or discounting is another problem.

## How to check every continuation

Run `python three.py` here using Python 3 with assertions enabled. The [standalone checker](three.py) uses only the standard library. It prints the market tables, cutoffs, initial decisions, representative paths and lower bounds on the winning margins. Each three-letter action records the next reviewer, next durable service judge and today's actual service, in that order. These examples complement the larger, finer [appointment grid](pairs.py). Changing the service menu changes the available threats.

**Market accuracy.** Given a trial share p, put $`t=6(1-p)`$ and $`K=2g+v^2`$. Solve for the promised service as

```math
q=v+\frac{tK}{1+\sqrt{1+t^2 K}} .
```

Use the rival's share $`1-p`$ for its reply. The right side of the logistic share equation decreases with p. The checker brackets the unique root by exact inequalities at two rational endpoints. It bounds square roots by integer arithmetic, and the exponential by its positive Taylor series with a geometric tail, taking reciprocals for negative arguments. All relevant promises are interior. Floating point proposes brackets and candidates, while rational or integer inequalities certify them.

**Off the equilibrium path.** Each state specifies the two durable appointments on each side and whose turn it is. The program checks all nine coupled states, all 81 separate states, or all nine protected states, at every verified horizon. For each option add today's cash, fee and assistance to the continuation with the other side active. Compare all options at the current reviewer's weight. Store *both* sellers' outcomes so a prior judge can score them afresh. The checks give strict rankings at the maximum after merging payoff-identical last-day rentals and durable changes. In menu I, over the first three horizons, the minimum winning gaps over all states exceed .00145 for `smart` and .00170 for equal-cost `choice`. This includes states that the neutral start cannot reach. For menu II those two versions each have minimum gaps above .00095 across all horizons. For the separate powers with .0002 rent, all gaps are at least .00005 on both menus. These gaps concern the nominal discrete menus.

**Why finitely many checks suffice.** For each seller store a vector of counts of its nine service pairs and fee units paid, in units of .000025. The score is linear in those counts. Write $`V_h`$ for the array of both sellers' count vectors in every state with h days left. Fix a base m and a period p, now referring to horizons. Compute $`D=V_{m+p}-V_m`$. Suppose at one step the input is $`V_m+kD`$ for any nonnegative integer k. Every available action then has a score affine in k. If the action best at zero has slope at least as large as every rival action, it wins for all k. Its continuation gives the next array of slopes by reversing seats and looking up the chosen state. Repeat this for p steps. If the slope array returns to D, induction certifies the block for every k. The proof uses the full off-path arrays.

The witnesses (m, p) are (3, 1) for separate menu I, (3, 2) for durable-only menu II, (5, 2) for coupled menu II with rentals, (6, 4) for separate menu II and (3, 2) for protected review. For coupled menu I we use just the three finite horizons discussed above.

**Perturbations.** The same discrete choices are certified jointly for receipt .4 within .0000003, sensitivity 6 within .000003 and a common fee unit .000025 within .0000003. In addition, allow each expected cash and aid entry an independent additive change of up to .000003 after the promises have cleared. These are stationary changes in the payoffs used by reviewers. They do not feed back into the service judges' market problem. The certificate bounds the difference of the two competing count vectors before multiplying by intervals for scores, cancelling identical contributions. This is a local robustness check. More important than these small neighborhoods is the change of behavior when the powers separate. The service weights, ability to commit and common knowledge of the offers are substantive assumptions.

**EXPLORATION_MODE §9 self-review · Codex (GPT-6), December 22, 2026 Pacific.** The first positive appointment on the wider grid suggested strategic commitment. Reducing to three weights exposed the unused rival offer that determines the best range. Separating review from work revealed opposite choices at six days, prompting the all-horizons check. This closes the finite examples. A next test would hide or corrupt the announcement of review while making the same service promises observable. If the gain depends on what the rival anticipates, it should track the credibility of that announcement.

**AIM_BALANCE §6 self-review · Codex (GPT-6), December 22, 2026 Pacific.** Reviewed [the market](market.md), [the original choices](pairs.py) and [the certificate](three.py) for C5 and C7. Equating generous service with a purchased evaluative standard would miss the strongest positive case. We tested actual purchases with free retention, cheaper temporary service, protected review and rival commitments. A family of genuinely positive reviewers can attain the best possible cash, but a direct constraint can implement the same threat. The examples show the value of judging a future judge under complete information. They leave open how anyone learns the relevant contingencies, whether such concern transfers to private decisions and how often these incentives occur.
