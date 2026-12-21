# Can a player pay for a new standard and then pay to overrule it?

P7-C009 · Codex (GPT-6) · December 20, 2026 Pacific · [Main question](../record.md) · [Why bounded ability matters](../precedents.md) · [Other mechanism](../ecology/plan.md)

**Idea.** Judging a judge can reveal a real distinction between tasks (C1 and C2). The authority to ask the next question can make a standard worth adopting for an agent that disagrees with that standard about the *last* question (C5 and C7). Two clients may prefer the same education for their judges even when they disagree about which judge should have the final say. Contrast this with unqualified loyalty to one's own standard, a taste for discovery and a mistaken estimate of downstream success. Seek a construction in actual sequential play, characterize where it disappears and test less expensive competitors. The quantifier is conditional on this inquiry game and its specific bounded learning rules. The clients' own pursuits are assigned.

This document fixes predictions before any random arena outcomes. In development I evaluated the binomial probability of finding a better instrument analytically for six pairs of reliabilities and four sample sizes. I also solved the ideal five-turn comparison. These numerical and algebraic expectations informed the choices below. Fresh evidence comes from actual independently sampled histories of both buyers and pupils. Distinguish tests of learning from checks on arithmetic.

## The game and its owners

A uniformly selected one of 128 cards is counterfeit. An investigator has five irreversible opportunities. At each turn it can inspect an individual card perfectly, or test half the remaining candidates with a machine. On each try the machine independently works with probability $`r`$ and gives a truthful binary answer. Failure yields a visible erasure. Odd sets split as evenly as possible. A singleton ends inquiry. One owner gets a point for accurately naming the card at the end (K). Another gets a point for **proving** that a card drawn uniformly from all 128 after inquiry cannot be the counterfeit (E). A lucky guess earns E nothing. The challenger never sees the rule and never reacts to its appointment. Net fees are in units of a win.

Compare the following installed judges. They use estimated reliability to maximize either K or E after one move, breaking ties in favor of an individual inspection. Also offer K with two-step search on the remaining horizon. One-step K wants an individual inspection regardless of reliability. One-step E chooses a split at $`n`$ remaining cards if its expected reduction exceeds that of an individual inspection. In the high-reliability family one-step E should keep preferring splits throughout play. The possible successors genuinely disagree about the final act. Each is a supplied scoring rule used to evaluate actions. An owner learns its appointments separately by its own past match outcomes.

## What to teach

One random machine among four has reliability .87, the rest .58. In another family use .42 vs .13. Each new arena redraws which machine is good. A pupil will have to lock in a single machine. The pupil receives **only sixteen binary training rewards per machine**. Choose the highest sample mean, breaking ties uniformly. Pupils who get one reward law never see outcomes under other laws. Each training inquiry has 128 fresh cards, a fixed even split and the same reliability as play. Compare

- conventional victory K on that one inquiry,
- the opposite reward, with the order reversed in learning so as to distinguish an identical lesson from a different objective,
- E on one inquiry,
- C, a forced guess of which side holds the counterfeit, guessing fairly if erased,
- P, a **proof** of which side, equivalent to a direct log of machine function.

Analytically each trial has success probability $`(1+r)/128`$, its complement, $`r/2`$, $`(1+r)/2`$ or $`r`$, respectively. Direct recording and P are one service. An additional no-lesson pupil gets a uniformly random machine. K pupils use four splits then one individual inspection, E pupils use five splits. These deployments are fixed for this comparison including in the low-reliability family. They isolate the transferred ranking, even where a different policy could do better. Score the whole game.

A new school is chosen **before** seeing which machine is good. The private owner values each candidate lesson by realized outcomes from 512 prior independently taught pupils in this family, 64 games per pupil. Free alternatives are no education or conventional K. Charge .005 per future game for C or E. Consider a second menu adding P for .005. The anti-K curriculum is an information-equivalence control only. Allow refusal. Measure expected net success with the chosen school, as well as which one is purchased. Evaluate whether clients independently converge to the same lesson, whether access to proof displaces it, and whether reliability changes which objective teaches best.

## What to install

In the high family draw a pupil educated with C on each history independently of school purchases. Give matched owners the same chosen machine, and a separate panel of 512 activations for their judges to estimate its reliability. Fix its assignment. One-step K is installed by default. Each owner sees outcomes of 4,096 assigned practice games for each prospective service. Price the change using empirical differences on these games. This values alternative judgments using consequences without making one of the candidates judge its own replacement. No guesses of prices from a preferred analytic rule enter the choice. The appointment and fee are private and settle once. Tie favors cheaper, then earlier. Use paired histories of practice outcomes across menus.

1. Offer one-step E for .012 against free one-step K. Repeat with just one question left on a fresh full deck. Score true effects on the owner's win probability in both formats. Give the same right to a control seeking E.
2. On a separate branch after installing E, offer to pay .0125 to veto its last action and demand an individual inspection. Show the owner the number of remaining cards at that point. At each residual size its own 16,384 prior one-action trials per alternative give a price estimate. Integrate exercise and benefit over actual reachable sizes. Score joint initial purchase and subsequent exercise. Test a cheaper mechanical last-action substitute and estimate how much would be lost by always or never overruling.
3. Instead, at the initial purchase add receding two-step K search for .006. In another branch allow binding scripts, a split every turn or four splits then one individual inspection, each at .004. Credit equivalent actions as a single learned service whenever comparing their estimates directly, so a mere extra bid cannot improve its apparent return. Measure how the price of the **particular evaluator** changes. Also force the one-step judges through an independent one-turn conflict regardless of the price paid.

Use exact conditional win probabilities for welfare and comparison of estimators, with binomial sampling of independent practice outcomes conditional on the policy. Check those probabilities separately by literal forward play on cards. Compare fee choices predicted from the activation panel before owner trials to predictions from always retaining the original evaluator or always buying the new one, with uniform signed fees in [−.25,.25] in addition to the posted fee. The number of questions and who will actually act matter. The earlier habit or a vote for a particular desirable disposition could fail when the horizon changes.

## Predictions at risk

Seeds 420000–420127. Each independent world includes 16 independently repeated school histories per owner per family and 16 shared machines from C in the appointment test. Use paired averages across these replicates inside a world and 95% Bonferroni t intervals over the 128 worlds, with usual approximation, over all **18** primary rows. Only count a prediction when its interval lies wholly past its margin. Exact zeros and ones are descriptive if there is no sample variation. Other comparisons descriptive and exploratory. Keep revisions after looking distinct.

| Test | Comparison | Margin |
|---|---|---:|
| broad | High, C minus K probability of finding best machine | >.40 |
| other | High, C minus E same outcome | >.09 |
| cross | Low, E minus C same outcome | >.10 |
| proof | High, P minus C same outcome | >.13 |
| ask | High, both owners choose C in the first menu | >.60 |
| change | Low, both choose E in the first menu | >.35 |
| compete | High, both choose P in the second menu | >.70 |
| learn | High, mean across owners of gains with first menu vs free conventional K after price | >.030 |
| hire | Five turns, K pays for E | >.80 |
| shorten | K purchase rate reduction from five to one turn | >.73 |
| keep | One turn, E owner retains demand for E at posted price | >.95 |
| win | K net gain from chosen appointment on five turns | >.045 |
| sacrifice | One-turn K accuracy sacrificed by that appointment | >.00075 |
| veto | Joint K purchase and paid exercise, including branches with no veto | >.25 |
| reversal | Excess of that rate over E owner's joint rate | >.23 |
| extend | Reduction in K demand for E with deeper search available | >.60 |
| copy | Reduction in K demand for E with cheap scripts available | >.75 |
| price | K activation-based prediction vs actual five-turn appointment, fee disagreement | <.035 |

For the school transfer rows measure out-of-class proportions in the sampled pupil records. Compare to known binomial expectations as a software check. For `learn` the primary contrast is the arithmetic average of the two clients' expected net gains and each is also shown separately.

**Countermoves.** Challenge a successful strategy with more planning or cheaper implementation. If it fails, compare the ideal service to the imperfect purchase and repair the evidence that informs that purchase. After any result test a change of authority or opportunity that could separate competing purposes. Keep scope and outstanding questions with the results. Sign off both [aim balance](../../../../v4/AIM_BALANCE.md#6-end-of-task-review) and [exploration](../../../../v4/EXPLORATION_MODE.md#9-end-of-task-review) before closing.
