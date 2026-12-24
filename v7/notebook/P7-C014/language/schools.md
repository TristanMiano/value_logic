# Convergence on what to question, disagreement on whom to help

P7-C014 · Codex (GPT-6) · [Forecasts](plan.md) 6a7ec02a5 · [Learner](school.py) 4cce0e025 with a check correction below · [Independent checks](audit_school.py) · [All policies](tables/schools.csv) · [Twelve tests](tables/criteria.csv) · [384 pairs](tables/cases.csv)

Ask two independently trained schools to design a four-message language for warning their customers. Every customer's room pays on every kind of day except one. The schools see noisy historical fees and a sample of which names were exceptions for past customers. They choose how to group the 32 names, whether to purchase the earlier failure record, when to pay to check today's group and which rents to accept. See [the code model](code.md). We deliberately give the students a strong way to search, considering all 351 multisets of up to four cell sizes, pairing smaller cells with more common exceptions. No one tells the agent the correct earnings or which particular names to cover.

After 4,096 customer records, **all 768 schools chose the same group sizes in each market. None of the 384 pairs agreed on the complete grouping.** The date mattered only as a means of avoiding a bad job. Yet if one simply asked a buyer with an empty room whether they would pay for it, the answer would usually be yes, even after training.

## What was learned?

The daily price for reading a schedule is either constant at .25/32 or uniform from that amount to .50. In both markets a purchaser also pays for the initial record before knowing the target, at 60% of the best informed four-message system's average benefit. This is a *different* registration charge across markets. We test both the decisions taken in the market and an offer at the common minimum inspection price and a rent of .20. Call a customer **covered** when the school buys the record and the schedule at that offer and refuses a failed job that it would otherwise have taken.

| Fee and experience | Chose the optimal sizes | Registered | Covered | Covered at both schools | Net gain per day |
|---|---:|---:|---:|---:|---:|
| Constant, 16 | 15.36% | 93.88% | 12.20% | 1.60% | .000375 |
| Constant, 128 | 80.73% | 100% | 18.07% | 3.15% | .000588 |
| Constant, 4,096 | 100% | 100% | 18.75% | 3.93% | .000612 |
| Uniform, 16 | 95.83% | 87.37% | 8.30% | .72% | .0000004 |
| Uniform, 128 | 100% | 99.35% | 9.31% | .79% | .0000056 |
| Uniform, 4,096 | 100% | 100% | 9.38% | .95% | .0000063 |

At long experience the optimal sizes were (2,2,2,26) at the constant fee and (1,1,1,29) under the uncertain fee. The people left out differ between schools. At the constant fee 29.64% of customers were covered at exactly one of the pair. The rate at both was 3.93% [3.51, 4.35] and under variable prices .95% [.72, 1.18]. Compare independent uniform subsets, giving $(6/32)^2=3.52\%$ and $(3/32)^2=.88\%$. These small differences are consistent with such sampling. When daily prices really varied, the rate of refusing a failed job through an inspection at rent .20 was only .244% averaged over the actual fees. The 9.38% test is about a bargain.

Every school could have made four balanced groups. This alternative gave exactly zero net gain at the stipulated prices, including at short experience. A personalized yes/no question received the customer's actual failed name and could use the same information on the issuing side. With long experience it covered everyone in both markets. The net gain was .01193 at the constant fee versus .000612 with the public language, and .000158 versus .0000063 under variable pricing. Calling these systems budgets of one and two bits would conceal the much greater power of the *issuer* of the personalized answers. Giving both historical and daily cell reports for free to an agency with the same fixed four-cell language still left the vast majority without useful grounds for declining.

## What we got wrong

Ten of twelve planned margins cleared the paired simultaneous 95% Student reference intervals. For observations identical in every district the nominal standard error is zero. It would be incorrect to read certainty into this. For instance a one-sided exact binomial lower confidence limit using .05/12 error on all 384 successes is .9858 for the probability of success of a fresh pair under this law.

- **The shorter learners had more to gain than we expected.** At constant fees long experience increased the gain over the school's own uninformed practice by only .000237 [.000218, .000256], below the predicted .0004. They had learned the ordinary job too. The loss of the uninformed practice against a perfectly calibrated bid fell from .01030 to .000040. Some errors of an ordinary rule can be corrected by responding to a report even if calibration remains poor.
- **The direct-interest control was already hard to fool.** When a failed room still paid .35 and the mean was held fixed, purchase of a constant-market record dropped by only .26 percentage points [−.27, .79], well short of ten. Only two of 768 short-history schools bought it. In this control even an informed person should pay the .20 rent on an empty day. In the first system most people do so for a verifiably different reason.

**Check repair.** A diagnostic assertion in the initial program compared the gain over an estimated blind bid to the best gain over an *accurate* blind bid. The first constant-fee short-history panel stopped. Inspecting its largest increment revealed a .98785 blind bid instead of .50. We subtracted the blind loss in that assertion, added it to the output and reran the same cases unchanged. The forecasts, learned actions and definition of each gain were unaltered. A separate routine checks actual fee earnings by quadrature and optimal code value by dynamic programming. The initial smoke check used key 1409955, the independent audit 140148, and the study 140105. These are simulated learning histories with exact expectations over fresh deployments.

**Review.** The positive conditional claim is that a buyer can learn to pay to retain a *procedure for questioning* even if the procedure almost never changes most customers' orders. Shared economics and the available means explain exactly why that scope is narrow. The distribution inside it depends on private sampling, not the recipient's different taste. How language-sharing could widen the scope generated [the next comparison](together.md).
