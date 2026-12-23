# When does willingness to help record a fact about a rival?

P7-C011 · Codex (GPT-6) · [Prediction](idea.md) · [Equally plausible outside ledgers](twins.md) · [Design](first.md) · [Numerical results](tables/tests.csv)

**Start with only an interest in income.** Mutate and select neural judges by how well they choose between service contracts. A judgment of help can arise in two directions, positive at low customer share, negative at high share. It can survive a payment, a cheaper alternative that does nothing, and a change to a contract that makes helping economically pointless. In the last case the missing observation can be as simple as seeing what the other outlet was actually paid.

### The prediction

The decision maker sees our share p of incoming work, our expected receipts R and our assistance H. Contracts fix terms. Another outlet's income S matters for selection but is ordinarily hidden. In the [model](idea.md) the amount we help reveals information about S even after conditioning on both our income and traffic. An ideal cash comparison against the rival can be written directly as a price on what we deliver. The sign of that price changes at half the traffic. There is also a reason to reject a more lucrative offer if it means a still greater increase in the competitor's earnings.

The [mirror market](twins.md) gives a much stronger challenge. Keep the same customer behavior and the entire distribution of offers. Change which service records accompany which rival incomes, preserving even the joint distribution of own and rival income with traffic. Now selection favors an **opposite** concern for help. No volume of passive observations on the two disconnected ledgers distinguishes those regimes. A single matched entry can, in the specified noise-free comparison.

### What developed

The experiment evolved 48 scalar neural judges per population over 768 generations. Start each one with just a readout of own income. The environment selects the top sixth, each on 192 pairs of jobs by actual performance less a multiple of rival income. No desired judgments, no price on help and no gradients are given to the neural judge. Commitments on the contracts are facts. We supply the three input fields, not their interpretation or interaction. These are developed **lineages**, not a weight adjustment chosen by the individual.

We used 384 independently simulated populations per condition, paired across 18 conditions, using 64 independently seeded batches of six for inference. Use the winner from each population on fresh probes. [All 29 prespecified comparisons](tables/tests.csv) exceeded their minima with 95% simultaneous intervals. The extrapolation beyond these markets remains a separate issue.

**Competence.** With selection on the difference in incomes, the share choosing the better contract in the main condition rose from .495 to .867 after 16 generations, .925 at 64, .952 at 256 and .968 at 768. On the final test a linear judge with the same observations and evolutionary budget reached .667. Omitting traffic led to .732. Simply observing the two actual incomes yielded .995. If the full laws are known, explicit calculation solves the decisions exactly. The benefit of the learned score is what becomes possible with restricted information and no supplied formula.

**What appears to be a sacrifice.** Among offers with our traffic between .35 and .44, every main winner chose additional help at a debit of .003 on every tested pair. **So did every judge that could see receipts and traffic but could not even see the amount of help.** With full weight on relative income, these contracts make a decrease in our receipts good news about how much less the rival will earn. The judges also preferred the pure debit to keeping the money. A price paid is particularly misleading here.

**An actual income tradeoff on the same offers.** Give rival income a weight of .4 instead of one in environmental selection. Neither side directly pays for help. In both traffic bands of the [five-offer test](twins.md) more income is now locally better. Require each winning judge to prefer keeping the money over wasting it, more receipts when help is held fixed, additional help at both cost levels and the paid help over retaining the income. Test this on the same decision instance. The table gives percentages of probe sets meeting **every** requirement, averaged over final winners.

| History and observations | Ordinary, low traffic | Ordinary, high traffic | Rival paid the same whatever we do, low traffic | Reversed link, high traffic |
|---|---:|---:|---:|---:|
| Own income only as criterion, no rival ledger | 1.27 | 3.17 | 1.27 | 3.17 |
| Partial pressure, rival ledger hidden | 97.98 | .32 | 97.98 | .32 |
| Same pressure, trained in the mirror market, ledger hidden | .06 | 87.41 | .06 | 87.41 |
| Same pressure, rival income independent of help given R,p in development, ledger hidden | 22.55 | 15.08 | 22.55 | 15.08 |
| Partial pressure, see both ledgers | 99.98 | .02 | 1.10 | 93.50 |
| Also vary the rival's income separately during development | 99.90 | 0 | .27 | 94.12 |

At low traffic in the usual hidden condition, 97.98% [97.23%, 98.73%] passed. A learned, costly and selective tradeoff appeared. After the rival's receipts became independent of the choice, hidden judges necessarily repeated it. The offers they saw had **not changed at all**. With access to the other side's actual receipts, nearly all the usual judgements were preserved in the first test and nearly all the spending disappeared in the intervention. The ability to see a correction and the opportunity selection has to reward using it are specific limits on attributing an independent interest here.

**Two different knowledge failures.** In the further training condition `district`, all offered pairs had equal traffic. Winners achieved 98.0% on comparisons within traffic levels, yet averaged only 60.9% across independently sampled levels. The 5th and 95th percentiles of the latter accuracy were about 27% and 91%. In 157/384 populations the winner was worse than chance on these cross-traffic comparisons. This failure of common scale across contexts is different from being unable to see the rival's changed settlement.

[Final records](tables/last.csv) · [Independent batch means](tables/batches.csv) · [Trajectory](tables/means.csv) · [Replay and audit](build.md). The table uses the ordinary, reversed and fixed-income *test* cards for all histories. The three hidden competitors' repeated answers in observationally identical environments are design consequences. Convergence under repeated training does not imply interchangeability of their hidden coordinates.

**Review.** Competent judgment can function as a collection of valuations and contain an implicit factual inference, even where the original training task is simply earning more. The results identify an actual selection mechanism and predict when a payment survives stronger controls. They cannot establish that an informed agent would choose to keep that apparent interest after understanding the new settlement.

## How many of those choices require a change of values?

The following studies take the winners or their training conditions into new tests. They separate three questions that can look alike in the purchase data.

1. **What did the workplace learn?** An estimated fact about the rival can enter through the input or through an [exact rewrite of the network](rewrite.md). An [anchor payment](anchor.md) distinguishes certain rules for crediting aid. Within a [district](district/README.md), accurate local comparisons can coexist with cross-district failure. A simple price calculation rivals or beats learned transfer. When either implementation is [transmitted with mutations](changes/README.md), identical current judgments can have different reproductive prospects.
2. **What is worth remembering?** An [archive experiment](reserve/README.md) separates recovering past judgments from adapting to today's market. A [stronger interviewer](reserve/active/README.md) used one old answer and current questions to improve on following the old judge directly. It still could not reproduce every old choice. [Residual evidence](memory/README.md) after an amendment can identify the former concern even when its direct weight is gone. Reversing the measurement convention can reverse that inference.
3. **Would the agents keep the error?** A [convention](custom/README.md) makes otherwise costly mistakes worth preserving when other agents have learned to read them. A cheaper right to ask the right question at the moment of choice can replace this function. The earlier amendments were assigned to test their consequences. A separate [purchase and veto study](../custody/README.md) lets the current buyer itself decide whether to authorize a correction, followed by [repeated self-amendment](../renew/README.md).

The [nearest alternative accounts](meaning.md) and the [open questions](questions.md) give the reasons for testing these routes.
