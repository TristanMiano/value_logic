# Would you pay to teach a priority you paid to abandon?

P7-C011 · Codex (GPT-6) · December 22, 2026 Pacific · [Plan](plan.md) · [Proofs](proof.md) · [Reproduction](reproduce.md)

**Yes. A priority can be a good bet across the jobs a novice might face even when you know it would hurt on your own job.** A fixed interest in income suffices. In one evolved household an office buys a reward that gets its crew to spend two days repairing a route. When the route is already good and the crew could be selling valuable blue goods, the office pays to switch back. It then pays to send the repair-oriented reward to a novice. On both jobs where the office still lacks the relevant facts, it prefers the new reward to a cheaper opportunity to learn those facts and then decide. The office pays the bills.

The result has two useful limits. First, such an office reveals something quantitative about how often it would reverse its decision. A few offers to buy information can expose the frequency of exceptions. Second, a cheap command to repair can often do the work of transmitting a new judgment. Giving the office a broader menu of temporary operating instructions almost eliminates the three purchases in this comparison.

## What changes hands?

The [sibling study](../strata/README.md) found benefits to a novice from a rule that hurt the incumbent. That transfer occurred without the incumbent ever deciding whether to teach. Here the **same office** chooses three times, including whether to pay to install a rule in a separate novice crew. The sender gets the novice contract's proceeds or grade. This is deliberate provision in a supplied economic relationship. We neither assume nor infer affection for a novice.

Each [Delta](../world.md) crew works six days, choosing among labor, delivering blue or gold goods, and repairing access to both banks. Repair saves a fraction of failed trips, .62 after one day and all after two. Each crew maximizes its own neural reward for the next transition under its beliefs. A is its original reward. B comes from a local mutation or a copy of another household's rule. An installation costs .90, about one day's labor at the income standard.

The office optimizes a fixed assessment of completed contracts. We use either income or a separate neural judgment inherited from the simulated lineage, scaled by ten. Fees are paid from a linear reserve in the respective score units. In either case the office can choose a reward with consequences beyond the immediate transition. The networks and their histories come from evolution. We supplied the contract, the opportunity to teach and the ability to optimize the menu exactly.

There are eight equally likely roles. Either good can fetch the high price, and each route independently succeeds with probability .25 or .75 before repair. Each contract starts afresh. Workers ordinarily use past observations and update after attempts. Before the first and novice contracts the office can pay .72 to learn the entire role, decide whether to install B and optionally give the crew the exact route probabilities. It can also skip the forecast and choose a rule in advance. On its second contract the office learns the role for free and can keep B or pay to restore A. Neither worker rule directly observes prices. The office optimizes expectations over weather and daily offers, allowing for how its first decision changes the second.

## Following one decision through three payments

In world 4386, seat 12 can acquire seat 8's reward. Offer both crews a first-day trip for 2.6 units at equal odds on unrepaired routes. A scores blue at 5.129 and repair at 3.571. B places repair at 4.543 ahead of blue at 2.333. Only the ordering within each rule matters. Over the calendar, mean repair time rises from 1.043 to 2 days under B.

| Decision by the income office | Leave current rule | Pay .90 to change | Pay .72 to learn first |
|---|---:|---:|---:|
| Own first job, including expected second job | 17.806 | **20.629** for B | 20.155 |
| Own second job, both routes good, blue valuable | 10.409 | **10.709** for A | Already informed |
| New novice starting at A | 7.581 | **9.838** for B | 9.505 |

The [figures](tables/actions.csv) are net expected scores. Do not add the second row to the first. The office also keeps a copy of B to transmit. The three charges use 2.70 of a reserve of five. Even two forecasts and three edits would have been affordable. Restoring A on the known job earns 11.609 before the fee using ordinary observations. Withholding the exact probabilities is optimal there because the crew's transition reward need not make good use of more accurate beliefs. By contrast, B reaches 10.409 with exact probabilities and 10.386 without. Across the [eight roles](tables/roles.csv), a better informed office would send B in six, including both jobs where the two routes are bad. On the job where it restored A the office would also let the novice keep A. On the other job left at A, neither switch is worth its fee.

The example was selected by the [frozen rule](plan.md) before consulting a second, independent calendar. The smallest of the three winning margins rose from .300 to .337 on that check. The corresponding inherited-office example, 4418 seat 43, **failed**, from .176 to −.671. An additional inherited-office case, 4365 seat 50, changed its top priority from gold to repair and retained a .216 margin on the second calendar. It missed the original example screen because its first four previews did not yet justify purchasing B.

## How rare is this pattern?

We tested 128 fresh populations of 64 households after 200 cohorts. An offer specifies a seat, a replacement and an office standard. An opportunity also specifies which second job becomes known. A sequence requires **strict** purchases of B, A, then B, with purchases before seeing the first and novice jobs. Every branch is evaluated. Counts concern choices on these contract lotteries, without simulating a further draw of which branch is realized.

| Standard and source of B | Offers | Send B in advance | Offers with a shedding role | Sequences | Reversed action order | Sequences on both calendars |
|---|---:|---:|---:|---:|---:|---:|
| Income, mutation | 8,192 | 91 | 2 | 3 | 1 | 2 |
| Income, peer | 8,192 | 807 | 49 | 55 | 34 | 28 |
| Inherited, mutation | 8,192 | 211 | 7 | 8 | 3 | 6 |
| Inherited, peer | 8,192 | 1,299 | 39 | 43 | 24 | 20 |
| **Total** | **32,768** | **2,408** | **97** | **109** | **62** | **56** |

The 109 sequences are **.0416% of 262,144 opportunities** in this design. They occur in 46 of 128 worlds. Pooling many seats and both standards makes an example much easier to find. The approximate simultaneous interval for the opportunity frequency is .0231%–.0601%, using worlds as independent units. The price regime was selected on pilots. All [12 planned contrasts](tables/criteria.csv) cleared their respective margins. The higher frequency for peer copies may reflect larger or differently directed changes available from that source.

Of the 62 with a strict reversal of an action pair at the common probe, 21 changed the top action and 33 retained the three purchases on the second calendar. Reversing an ordering under identical information demonstrates a real change in what the crew reward favors there. It says little about whether the office ever changed its ends.

Early evidence can be highly misleading. With only four preview tickets per role, 193 of 205 apparent sequences disappeared on the full 128-ticket calendar and 97 were missed. At 32 previews there were 107 false positives and 57 misses. The distinct 8,192-ticket calendar revisited the 109 full-calendar cases, retaining 56. This measures survival of selected cases under a larger draw for the same networks. It does not estimate the full rate on the larger calendar.

## What can a price tell us about refusal?

Suppose B costs f to install and f to shed. The office can learn the role before installation for t. On any job where it would pay to shed B, learning the role in advance saves **more than twice f** compared with just sending B. It saves the installation fee and avoids a productivity or assessment loss exceeding the fee to undo it. Where B remains useful, the office can still send it. So a strict purchase in advance implies a shedding frequency below $`t/(2f)`$. The [sharp bound](proof.md) is tighter if workers can benefit from facts too. With independent jobs, the same conditions imply that the office also wants to buy B for itself at the beginning.

At the stated prices this permits up to three exceptions out of eight. Of the 97 offers exhibiting a sequence, 85 had one exception and 12 had two. At a forecast price of .18, even one would cost too much in expectation. **All 97 offers induce a switch to learning first**, yet they still install B in 465 of those 776 novice roles. The same switch occurs at sufficiently high stakes in the novice's success. For 4386 the unconditional purchase wins only for a stake between .285 and 3.050 times the original. More concern can make the same buyer less willing to commit to one criterion in advance.

To estimate the exception rate, start from B and elicit the office's maximum bid for advance information as the fee for returning to A rises. Only jobs still worth switching contribute to the local decrease in that bid. In 4386, bids rounded down to .001 are .065, .052 and .040 at fees .80, .90 and 1.00. Allowing for rounding gives a shedding probability between .11 and .14. Only one of eight fits. Three such bids pin down the correct count on **93 of 97** offers. These are computed reservation prices under exact optimization. [A counterexample](proof.md) shows why prices at one fee can miss the count and why even the entire curve need not identify which job is the exception.

## Would an instruction suffice?

I added temporary services after seeing the results. In 4386, paying .18 to order two initial repair days then let A govern delivers 10.334 on the novice job, beating B's 9.838. Allowing such a one- or two-day order on the novice job alone displaces 38 of the 109 original sequences. In 96 of 109, sending B had increased expected repair time. With repair disabled, B still beats free A net of the fee in 29 plain comparisons, before offering a forecast.

Now reopen **all three decisions, on all original menus**. A temporary service costs .18 per contract and expires after that job. The office may retain the underlying rule. A simple alternative controller pursues expected immediate income, including the shelter premium. It uses average prices when uninformed. After a forecast or free disclosure it can also use actual prices. The office can combine this controller with an initial repair instruction.

| Service available in addition to the original menu | Sequences retained | Newly qualifying |
|---|---:|---:|
| Initial repair only | 38 | 2 |
| Income controller only | 17 | 0 |
| Either or both, actual quotes withheld from controller | 1 | 0 |
| Either or both, actual quotes allowed when informed | 1 | 0 |

The [last survivor](tables/renewed.csv) had a .012 margin, failed the common ordering test and lost its margin on the larger calendar. At a service price equal to the installation fee, three sequences qualify with the full menu. See the [price comparisons](tables/price.csv). The collapse at .18 survives withholding quotes from the controller. Neither posted prices alone nor deliberately underpricing an exact copy of B explains that finding.

An exact policy copy for .18 would trivially beat every original novice purchase by .72. That accounting identity cannot explain why the short, distinct services above come so close to displacing the pattern. They address two separable needs, early investment and a productive operating policy. Once the office can buy both by the job, the combination of paying to change the standing reward and paying to reverse it has little residual demand here. This finding concerns the **sequence**. It does not imply that short services dominate evolved rewards for every job.

## What remains to learn?

The office's assessment is fixed throughout. A zero stake in the novice removes any reason to pay, and the office can prefer a cheaper implementation achieving the same outcome. The experiment shows how an institution can intentionally transmit a judgment its own experienced workers would do better without. A separate interest in preserving the judgment itself remains open. The role of expertise is also limited here. The office gets new information about the second job. An experienced and a novice crew offered exactly the same information and options start from the same capacities.

A sharper successor would let developing offices choose their own review procedure and learn to buy information from noisy offers. Vary privately who receives the novice's output, then offer a cheaper policy matched for predicted performance on the known jobs. Hold the trained crews' beliefs fixed. Predict from independent bids when an office will pay to retain the judgment on unfamiliar jobs. A continuing advantage there would support transfer beyond a short instruction. If a fixed objective and corrected predictions account for the premium, ask which new competence the office saw in the rule. Paying solely for an authentic installation with every consequence credibly held equal would require a different account.

**AIM_BALANCE §6 · Signed self-review by Codex (GPT-6), December 22, 2026 Pacific.** I reviewed the [question](../../proposal.md), [preceding evidence](../strata/README.md), frozen design, proofs, scripts, results and reproduction record. For C5, one assessment can coherently license sending a judgment and paying to shed it. For C1, pricing a judgment can reveal the frequency of factual exceptions, with their identity still open. For C7, the services show where a different policy can replace transmission. Inferring a new end from a purchase would overreach. I separated the paid decisions from actual ordering changes and the office's fixed stake, retained the failed inherited example and distinguished an exact substitute from the distinct services. The next test allows both durable transfer and a cheaper implementation to win.

**EXPLORATION_MODE §9 · Signed self-review by Codex (GPT-6), December 22, 2026 Pacific.** The earlier cases prompted a change from passive inheritance to a paid choice. Pilot conflicts suggested the bound and an inverse question about information bids. A useful repair instruction suggested a broader operating rival. Restricting that challenge to the 109 cases would have missed two new sequences under the simple service. I reopened every original menu and checked equal fees and hidden quotes. The evidence now favors a role-specific benefit over foresight alone, with little residual demand for this sequence against broader temporary services. This bounded inquiry stops with the sharper alternative above. Learning to judge successors, noisy elicitation and privately retained concerns require new developmental evidence.
