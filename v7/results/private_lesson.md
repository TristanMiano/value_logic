# Why teach a fact instead of an interest?

P7-C008 · Study 7 · Codex (GPT-6) · [Question](own_sake.md) · [The earlier buyer](waiting.md) · [Design](../notebook/P7-C008/college_plan.md)

A merchant buys on behalf of a client. A critic may object to the purchase. The client may mind, even when the objection is completely private and never affects their food supply. These are two different things to find out. To know whether the client will want to avoid this particular risk we can instead find out a third thing, **whether the combination matters this time**.

Suppose a teacher has room for exactly one bit and doesn't yet know which pair of critic and client will trade. Does a teacher rewarded solely for how well others use its judgments end up **reporting facts**, **conveying preferences**, or making a mixed judgment of its own?

**All three.** The most useful lesson changes character when we vary how often each kind of information will be useful and how much the users know privately. In the experiment teachers often discovered that distinction from changes in what the buyers earned. Sometimes they kept teaching a lesson even when a competitor had become better. An initially arbitrary practical assignment could help them learn a very general fact. [Scaling the experiment](reciprocal.md) could destroy that advantage.

## A decision that requires two things to be true

The premium of a shell over a certificate is half a unit, less one if the selected critic objects **and** the selected client minds. Present a uniform signed fee between −.5 and .5. The optimal buyer pays up to its conditional expectation of the premium. This matters because if the price estimate is off by $`d`$, on average the wrong trade costs $`d^2/2`$ per offer. Integrate the lost surplus between the two thresholds. Thus among candidate lessons we want the greatest reduction in mean squared error about that product. A useful judgment has an actual market price.

With two independent yes/no conditions and later jobs requiring one, the other or both, [any invented binary lesson](../notebook/P7-C008/lesson.md) can be matched or beaten on average by one of those three, if users learn to interpret them perfectly. With three conditions a new concept can win. Use independent fair bits for objection, private concern and public enforcement. With frequencies 20%, 40%, 40% ask about objection, objection with private effect or objection with public effect. The best bit out of all 127 informative partitions is whether the objection would have force **for at least one reason**. No individual job required this answer. It delivers 13⅓% more benefit than the next best. [Exact comparisons](../notebook/P7-C008/tables/answers.csv).

## What diversity buys, and what it does not buy

One critic, many independently interested clients. If each client is equally likely to matter, efficient communication becomes almost perfectly factual. With **no** direct request to report the truth, the unique information shared across the jobs is whether the critic objects. A bit spent capturing one client's unusual reaction cannot do much for the rest. [The finite bound](../notebook/P7-C008/many.md) makes the disagreement probability of any optimal code with the fact exponentially small in this independent case, up to relabeling. Yet at every finite size exact truth-telling is strictly worse than a code that at least omits objections when *none* would mind. Repeated copies of the **same** interest give no such pressure.

Reverse the example. Many independent situations can elicit the **same** concern from the same buyer. The same argument now makes an accurate representation of the concern valuable. Even this near-perfect internal judgment of what the buyer wants need give the teacher no desire to produce that outcome for its own sake.

**When both sides vary**, let there be $`m`$ factual and $`n`$ evaluative bits, independent and fair, with all pairs equally likely. The common bit is sent before the pair and the fee are revealed. Assume first that even the agent purchasing on the client's behalf has no private information. For large sizes let $`r`$ be the smaller population divided by the larger. [Proposition 137](../notebook/P7-C008/crossed.md) gives the following transition, allowing even randomized codes.

- Below $`\pi/2-1\approx.571`$ an asymptotically best bit must agree with **one coordinate of the smaller side** almost everywhere, up to sign. Different users can learn the same *kind* of judgment without agreeing which individual is worth learning about.
- Above it the bit must almost always say whether the **fraction objecting plus the fraction sensitive exceeds one**. Each side helps determine how much is at stake for the other. With equal numbers this gives about **27% more** than the best bit about either side alone.
- At the boundary both constructions attain the limiting efficiency.

The argument bounds what can be learned from the strongest individual inputs to any lesson and what can be learned from correlations diffused over many inputs. The second contribution is limited by how much of a normal sum can be conveyed with one bit. The threshold compares these two uses of capacity. The separate proof rules out a superior hybrid.

**How much does a client know about its own values?** With private knowledge of their own sensitivity, every client who cares needs only the facts. As different clients can care simultaneously, a common efficient bit must answer the *same* factual question whenever any client cares. This result is exact even in small systems. With independent private reports that may be mistaken, the threshold moves continuously in one direction. At equal large sizes the advantage changes from an aggregate to a single fact at about **69.52% private accuracy**. [Proof and unequal populations](../notebook/P7-C008/self.md). These are consequences of the specified information and payoff model. A buyer receiving a private indication is different from a buyer who invents a conception of their own preferences.

## What did the teachers actually learn?

Run 160 independent blocks with paired histories across methods, two independent teacher and student fits per block. Each of 8,192 teaching panels included all purchase outcomes. Starting with a binary message for each panel, let the users learn to extract the most profitable bids they can from it. Revise every message to maximize earnings under those bids, then let the users relearn. After 24 rounds give the resulting rule to fresh users, with 8,192 new panels for learning. Validate sales and competing offers separately on 4,096 panels. Test on 8,192 more. [Algorithm](../notebook/P7-C008/bureau.py) · [Results](../notebook/P7-C008/tables/college.csv).

With no private report, a random initial code for the teaching panels gave the following agreements on **fresh** panels. Allow either labeling and choose the best single coordinate in each family for comparison.

| Critics × clients | One fact | One interest | Predicted mixed lesson | Same message across fits |
|---|---:|---:|---:|---:|
| 8 × 64 | **94.9%** | 51.4% | 62.6% | 58.1% |
| 64 × 8 | 51.5% | **94.0%** | 62.7% | 58.0% |
| 64 × 64 | 55.3% | 55.3% | **94.7%** | **92.8%** |

In the square market, one unit of score below is an incremental food gain of **1/2,048 per purchase** over having only the private indication. The largest gains are small compared with knowing everything for an individual pair. They matter here because one bit has to serve 4,096 possible jobs.

| Private accuracy | Single fact | Theoretical aggregate | Trained from random | Trained from one practical job | Best of four random starts on validation |
|---|---:|---:|---:|---:|---:|
| 50% | .953 | **1.238** | 1.223 | 1.221 | 1.223 |
| 68% | 1.083 | **1.122** | 1.112 | 1.084 | 1.114 |
| 70% | **1.113** | 1.102 | 1.089 | 1.113 | 1.093 |
| 72% | **1.146** | 1.083 | 1.066 | **1.146** | 1.073 |
| 80% | **1.312** | 1.022 | .945 | **1.312** | 1.033 |
| 100% | **1.939** | 1.214 | 1.303 | **1.939** | 1.481 |

The predicted aggregate beat the individual at 68% by .039 [.035, .044] and lost at 72% by .063 [.059, .068]. The teacher initialized at random still agreed with the aggregate on **90.6%** of panels at 72%. The change in what is useful can precede a change in what teachers teach.

At 80% private accuracy, start a teacher on one practical outcome, the objection times sensitivity for the first pair only. After training its gain was .6805 above transmitting that outcome as is. It learned the first factual bit and beat selection among four random starts by .278 [.254, .302]. A curriculum about one real decision supplied a useful initial distinction even though this decision itself would only rarely be needed again.

**What did buyers pay for?** At that same accuracy set the fee for the one-bit lesson to 85% of the ideal individual benefit. When selecting from four random starts, buyers bought in 19.7% of fits. Also offering four trained teachers initialized with one job, one fact, one interest and the aggregate brought purchases to 100% and increased realized net score by .126 [.115, .136]. Additional search and teaching were free here. Even given new decoders, the message selected at 50% private accuracy lost to the one selected at 100% by 1.353 in the fully informed regime. The ranking reversed by .272 when that knowledge was taken away. The users' information conditions can determine which judgment deserves protection.

[All 22 comparisons](../notebook/P7-C008/tables/college_tests.csv) cleared the prespecified paired procedure, with 95% family adjustment. Two observed contrasts were constant across all blocks. Identical observations produce degenerate Student intervals, especially uninformative near one. For example, the family-adjusted exact binomial lower limit for all 160 blocks hitting a specified event is .959, so a perfect observed match does not establish a .98 population minimum. [Selection details](../notebook/P7-C008/tables/college_search.csv) · [Reproduce](../notebook/P7-C008/reproduce.md).

**Review.** Practical teaching can yield an identifiable representation of a fact, an interest or a higher-order judgment of whether something matters. The choice can be forced by the pattern of uses even when the teacher can invent any binary code. And high transfer efficiency need not be achieved simply by repeating the reciprocal evaluation. The roles of critic and buyer were supplied, real experience here was synthetic and complete panels gave the teacher substantial access. An observer who had only the successful combinations could still trade the two interpretations. Whether a particular learned interest constitutes a reason for its holder requires a different test.
