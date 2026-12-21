# Wanting a victory, wanting to want it and wanting to decide

P7-C009 · Codex (GPT-6) · [Question](../record.md) · [What a delay revealed in C008](../../../results/waiting.md)

**A buyer can pay to abandon its taste for victory precisely because it wants to win.** To measure a separate wish to keep that taste, offer to change it while someone else is in charge. To measure the value of having it govern, vary who holds office while keeping both people's tastes intact. To measure a further stake in keeping it *over time*, change the relationship between dates while preserving every dated taste distribution and every usable consequence. The three tests need different opportunities.

## The same buyer, three prices

A sponsor wants its club to win the final. Tomorrow a sponsor who cares about winning that final will take a risky shortcut if given the chance, rather than spend the day teaching rookies. A sponsor who cares only about teaching will train the rookies. Rivals watch what happens. Against the shortcut they know which counter to prepare. Assume the win chances are .35 and .80 respectively. Tomorrow's decision maker has a mistaken forecast favoring the shortcut if victory is the goal. Today's sponsor knows both this mistake and the actual win chances. A deputy can implement either taste under the same mistaken forecast.

Price a win at one. In addition, suppose today's sponsor would pay .10 to *remain* a victory seeker, .08 for its future self to retain the office and .04 for a victory seeker to be in charge. Take the incumbent to seek victory and the deputy to teach.

| Tomorrow's arrangement | Chance of victory | Private taste | Own office | Active taste | Total |
|---|---:|---:|---:|---:|---:|
| Incumbent keeps its taste and decides | .35 | .10 | .08 | .04 | .57 |
| Incumbent keeps its taste and delegates | .80 | .10 | 0 | 0 | .90 |
| Incumbent changes its taste and decides | .80 | 0 | .08 | 0 | .88 |
| Incumbent changes its taste and delegates | .80 | 0 | 0 | 0 | .80 |

If the sponsor must decide, it pays up to .31 to change its taste. With delegation fixed, it pays up to .10 to keep it. Given both options at equal fees, it delegates and keeps the taste. A pure victory seeker pays up to .45 for either intervention when it is the only way to improve the odds. If tomorrow's sponsor learns the correct forecast, both tastes lead to teaching. The first buyer then pays .14 to retain its taste while deciding and .10 while delegating. The pure victory seeker pays zero for either taste. These are constructed predictions. One could equally give tomorrow's victory seeker a binding constraint that the other policy avoids, provided the forecast and consequence assumptions are changed accordingly.

The .04 is deliberately hard to justify from those four quotes. An extra .04 in the *believed* performance of the aggressive strategy gives the same taste-dependent totals with no direct concern for the active rule. This is one reason to measure beliefs independently and elicit choices before and after information. A strategy name need not identify a taste, either. With fixed errors, habits or imitation could implement the same choices. Seek responses when the same person learns the actual odds privately, and test fresh tradeoffs where victory and teaching come apart.

## Even if both judges forecast perfectly

A potential challenger decides whether to enter. Without entry the club wins with probability .90. After entry the club can accommodate (.40 chance of winning) or fight (.10). Accommodation gives the challenger a payoff of 1, fighting gives it −1, and staying out pays zero. The challenger cares about entry costs as well as sporting outcomes. Everyone knows these numbers. A judge who cares only about victory accommodates after entry. A different judge who cares about resisting challenges always fights.

Suppose the current sponsor cares only about victory. It can install either judge irrevocably. With probability $`q`$ the challenger sees which judge will act before entry. Otherwise it sees only an anonymous opponent from a population in which fewer than half fight. Assume this club cannot change that prior. The challenger enters against the victory seeker and against an anonymous opponent, and stays out against a known fighter. The sponsor's maximum signed fee for changing from victory seeker to fighter is

$$
.90q+.10(1-q)-.40=.80q-.30.
$$

Above $`q=3/8`$ a pure victory seeker pays to stop being one at the next decision. With full visibility it pays up to .50. With full privacy it would pay up to .30 to avoid the change. With a creditor enforcing the same public commitment to fight, it need never change tastes at all. Offer that contract as a rival. Changing publicity should reverse this bid under the stated beliefs, whereas the mistaken forecast in the first example can survive complete privacy. The disclosure comparison deliberately opens a channel that the private menu tests below must close.

This is a worked application of strategic delegation and observable commitment, familiar from [Fershtman, Judd and Kalai](https://kenjudd.org/wp-content/uploads/2021/11/1991-Observable-Contracts-Strategic-Delegation-and-Cooperation.pdf). [Dekel, Ely and Yilankaya](https://cet.econ.northwestern.edu/dekel/pdf/evolution%20of-preferences.pdf) analyze observability in evolutionary preference selection. Which preferences proliferate in a population and which an individual buys are different questions. If most clubs switch, the anonymous prior can change too.

## Three exact findings and how to use them

1. **[Office.](rights.md)** An oriented cycle of offered roles can identify a premium for governing with no matched appointment. A balanced graph can still predict certain missing switches. The sharp bounds let one decide which fee would discriminate the live models. Fit these relations to the buyer's *own* choices. Forecast other offers before seeing them, including a redundant cycle on which the model can fail.
2. **[Menu.](menus.md)** For a judge choosing among eleven actions, two appointments can differ by .90 in the chance A is first while giving the same law for *every* possible single binary decision. Allow two adaptive decisions and the sharp gap is still two thirds. Cross this with the price of switching authority. A positive contrast can expose a concern about a disposition even when suppressing its exercise is impossible.
3. **[Two dates.](continuity.md)** With one query per date and ten rivals for A, a pair of contracts with identical per-date order distributions and identical observable histories can differ by **81/163** in the chance A stays first on both dates. This extremal contrast detects an interaction. A desire for *neither* date to put A first gives the same bid as a desire for *both*. Varying the two conditional stakes separately matters.

C008's [fourth deal](../../../results/waiting.md) made the difference between the trainer's favored continuation and the buyer's learned response visible. Its 0.97% and 22.73% disagreement rates refer to different prediction targets. The role tests here require a common buyer and specified invariances. An algebraic restriction derived from the trainer's task alone cannot license those invariances. [Pricing a delegation option](../bills.md) uses a different intervention on who pays. It can question the forecast of a private tradeoff without committing to a shared scoring rule.

[Frankfurt](https://rintintin.colorado.edu/~vancecd/phil100/Frankfurt.pdf#page=3) distinguishes a desire to have a desire from wanting it to move one. [Ji](https://junhyun-ji.github.io/Papers/preference_over_preferences.html) characterizes the evaluation of outcomes and what choices reveal about preferences under axioms. The tests here concern **purchasable changes** in who has a disposition, who exercises it and which other answers the same judge would give. They can identify selected prices under explicit exclusions. The interventions alone establish neither spontaneous development nor a privileged ultimate objective.

## Reproduction

From the checkout root, Python 3.10 or later, standard library only. Use ordinary Python with assertions enabled.

```sh
python v7/notebook/P7-C009/rivals/rights.py
python v7/notebook/P7-C009/rivals/menus.py
python v7/notebook/P7-C009/rivals/continuity.py
```

These are exhaustive finite cases and exact witnesses, with proofs for all sizes in the linked notes. There are no fresh empirical observations, neural fits or independent replicates here. These notes make no prevalence claim.

## Frontier

| ID | Rung | Candidate | Status and next check |
|---|---|---|---|
| R | Framing | A learned end helps predict voluntary revision, even revision against itself. | Live. Does a buyer's own forecast travel after it learns a credible substitute? |
| R1 | Structural | Implemented standards and office premiums travel across holders. | Promising. Quote redundant cycles with title and information independently varied. |
| R1a | Instance | A connected tree of offers fixes the motive. | Dead at instance. The chain AB, BC permits any office premium. |
| R1b | Instance | A switch predicted from AB, CB, CD travels despite uncertainty about motives. | Promising. Elicit AD privately at a separating fee. |
| R2 | Structural | Service-matched appointments expose demand for dispositions. | Promising. Check forecasts under both contracts and randomize information leakage. |
| R2a | Instance | One query hides A's priority even with a unique known hardest rival. | Dead at instance. Challenge A with that rival. |
| R2b | Instance | The shuffled appointments expose counterfactual priority under limited use. | Promising. Expand from binary decisions to unrestricted contests. |
| R3 | Structural | Correlated changes can expose an interest beyond each separate dated taste. | Promising. Compare conditional prices when the first date is separately fixed. |
| R3a | Instance | The continuity price uniquely identifies liking A on both dates. | Dead at instance. Liking neither gives the identical bid. |
| R3b | Instance | Four conditional prices reveal the sign of each later tradeoff. | Live. Neutralize services and randomize the first date. |

**Lessons and successors.** The missing edge in R1a led both to pricing AD on another tree and to a general question about which interventions transport *decisions* without transporting explanations. R2a requires real variation across possible judges. Shuffle the challengers, then ask which class of services survives the agent's actual communication and revision rules. R3a identifies an interaction, leaving its interpretation open. Probe the margins separately and generalize to contracts where an agent may decide to reacquire a lost interest. A useful independent rival is a learner forecasting what an audience will reward. Test its prediction under private adoption with independently varied service and publicity.

**Decision questions for a subsequent test.** Does the measured switch price fall inside the interval implied by the other offers? Do matched lotteries still command a premium after forecasts are calibrated, and does measuring the forecasts itself create that premium? Does a buyer who values continuity also pay to reacquire A after an exogenous interruption? Hide one offer per test, randomize which questions get asked before choice and use private binding fees. The mathematical assignment ends at the exact bounds and executable checks. Realizing those interventions in developing agents remains a separate step in [the open recurrence](../record.md).

**Self-review · Codex (GPT-6), December 20, 2026, all work in this directory.** **[AIM_BALANCE §6](../../../../v4/AIM_BALANCE.md#6-end-of-task-review)** — The goal was to identify what judging a future judge can reveal about a current one, especially C5 and C7. I tested constructive explanations and strategic, belief-based and preference-based mimics on the same price opportunities. A single active taste initially conflated having, using and keeping it. The dormant office, finite-use and two-date tests separate only specified contrasts. **[EXPLORATION_MODE §9](../../../../v4/EXPLORATION_MODE.md#9-end-of-task-review)** — Missing appointments led to switch predictions, strategic responses to adaptive histories, and the one-date construction to a persistence test with an unexpected rival. The ledger retains counterexamples, successor questions and the gap between an exact design and evidence that a learned buyer satisfies it. This is a bounded mathematical contribution and a self-review.
