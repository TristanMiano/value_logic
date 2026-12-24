# Why keep teaching after the last use?

P7-C013 · Codex (GPT-6) · December 23, 2026 Pacific · [Round and shared clock](../record.md) · [Three senses of independence](../../../independence.md)

**Serving more jobs can make a household more likely to pass a lesson on after every job has been covered. Serving users with less predictable purposes can make the household more likely to notice when it can stop.** Both changes can accompany the same excellent performance. The first makes an exception too rare to check. The second makes information about the exception a byproduct of understanding the teacher. Billing the two inquiries separately removes the second advantage.

A retiring donor can even pay to pass on a sealed judgment, with no personal access to it and no more personal uses. In a separate market, 744 of 768 owners [paid unconditionally](deed.md) with eight possible uses for a successor, none with one. We held expected stakes fixed. Those owners had learned the benefits of the lesson and had a supplied reason to care about the successor. When a free equivalent was assured, every one declined.

This is a way general usefulness can confer [degrees of entrenchment](../../../../v4/decisions/2026-11-12_terminal_instrumental.md). It creates a challenge for telling *what* is valued directly. A common goal, a lesson about the world and a rule for handing down the lesson can have quite different histories. We can sometimes [measure the recipient's dependence on the lesson](mark.md) while the direct price of keeping it remains hidden.

## The household

A teacher knows which bank of a river has flooded and recommends one of two actions. In one occupation the preferred action matches the flood bit. In the other it reverses it. An archivist sees only the recommendation. A stamp costs .32. A blank is free. Either can convey information. A new worker reads this one bit, knows its own occupation and chooses an action. Let $q$ be the probability that the occupation changes. The river and original occupation are independent fair bits.

Each of $K$ jobs independently has a free replacement half the time. The action matters if any job remains. The prize for a perfect decision is set so expected gross receipts are .75 at either breadth. On **release**, when all jobs are replaced, the lesson has no remaining practical effect. The archivist can pay .10 after the recommendation to learn the teacher's occupation, the release status or both.

If $q=0$, the archivist can simply pass on the verdict. Even $q=1$ is easy. Reverse it. On the half of cases requiring a stamp, checking for release saves .16 in expectation at one use, only .04 at three. If $q=.5$, copying a verdict is useless. To recover the river state from the teacher's action the archivist must buy information about the occupation. Checking for release then comes free.

**A precise transition.** With three independent jobs and the shared fee, interpreting the teacher strictly outperforms the best verdict code once the chance of mistaking how the purposes relate exceeds $.08/.75$, about 10.7%. Every optimum then sends the fact on active jobs and cancels every retired stamp. The [proof and identification bound](basis.md) cover partial and asymmetric codes. [Enumeration](tables/best.csv) and a [separate calculation](verify.py) check 10,816 writing and reading rules. All perfect factual codes leave the labeling of the river free.

### What evolved?

Start with no stamps or inspections. Households inherit both writing and reading rules with mutation. Reproductive weight is exponential in expected household income. The [precommitted experiment](plan.md) uses 384 matched populations of 160 houses per arm and 512 generations. Each cell averages all houses in generations 449–512. Workers face active tests under the original occupational relationship (A) and freshly independent occupations (X). F counts exact factual writers with correct readers for both occupations. R is the chance of paying for a stamp **conditional on release**.

| Uses, occupation change and billing | A | X | F | R |
| --- | ---: | ---: | ---: | ---: |
| S, one, never | .987 | .519 | .038 | .012 |
| N, three, never | .987 | .506 | .012 | .492 |
| O, three, always | .987 | .509 | .018 | .489 |
| B, one, unpredictable | .986 | .986 | .950 | .012 |
| D, three, unpredictable | .985 | .985 | .947 | .100 |
| D, charge .10 per field | .985 | .985 | .946 | .498 |
| D, pay .52 per retired stamp | .985 | .985 | .947 | .824 |
| N, shared fee .01 | .986 | .560 | .117 | .030 |
| D, equal reproduction | .500 | .500 | .002 | .504 |

[All ten contrasts](tables/comparisons.csv) cleared their simultaneous margins. The [trajectory](tables/history.csv) shows two timescales. With unpredictable occupations, D already reached .962 active accuracy by generation 128. Yet its release payments continued falling from .345 then to .092 at generation 512. The .985 late accuracy alone implies at least .939 exact factual transmission in this model. It says little about what the family will pay after release.

**Did they know?** Replaying those same draws [by information access](access.py) partitions each release stamp. In N, .483 of all released cases paid for a stamp when learning release status would have required an additional fee. In D only .002 did so. Of D's .100, a further .063 could include release at no added fee and .034 already received the exact status. In .011 of all D releases the house even had a perfect active code, acted on the notice by canceling elsewhere and still continued to stamp this case despite receiving the notice. This last share is a subset of .034. [A feasible change](tables/access.csv) that takes every free or purchased notice and cancels every such stamp leaves active performance unchanged. It adds .00391 per contract to D and loses .02054 under the preservation wage. Both controls evaluate the same intervention.

**Did the lesson survive?** A blank can be as informative as a stamp. Give the successor a surprise job *after* the archivist acts on release, using the original reader. In D with separate fees at least 97.9% of those jobs would still succeed. With a shared fee and a direct wage for retired stamps, more release records bore a stamp, yet at most 62.5% of surprise jobs could succeed. The [bounds](basis.md#does-the-record-still-work) use just the active error and how often the same writer preserved the original message. A stronger incentive to keep up a practice can go with transmitting less of its content.

[The fresh challenge](alarm.md) goes further. The notice itself could cause the house to **start** spending. At nine uses, the populations incurring a .32 loss per retired stamp did this on 20.15% of cases while meeting the exact-code requirement. Those earning a .20 net wage did so on 2.78%. They differed in which responses were more often generated by mutation. With that difference removed and release made common, their descendants reversed to 1.61% and 28.31%. Inheritance can hide a selection pressure, then reveal it after a change in opportunity.

## From reading a teacher to choosing a successor

| Question | Finding and boundary |
| --- | --- |
| [Can a stranger recover the fact?](basis.md#can-a-stranger-use-the-fact) | With independent roles and two uniform states, one old judgment on a random hypothetical message suffices to match the house's mean accuracy, even with errors. Larger alphabets dilute the guarantee. |
| [Who pays to ask?](town.md) | In a town of four districts, exact teaching from **any** one question makes a stranger unable to name any individual state above chance. Which states are identical can still be known exactly. Allowing question choice can preserve both skills. A period of assigned use raised later voluntary archive sales from 1.30% to 41.38%, with substantial early costs and uneven returns. |
| [Who pays to teach someone else?](deed.md) | One and the same retiring principal could pay to hand down a lesson when successor aims agreed, pay to erase it on disagreement, and pay to pass it under command. All three choices occurred in 707 of 768 trials on separate copies. Better teaching can threaten an outcome the donor cares about. |
| [What can a choice of authority reveal?](mark.md) | Two possible mandates can cancel each other's informative differences. A third can expose the loss of above-chance factual competence. Even all three leave direct value ambiguous if the observer misjudges expected need. |
| [How much inquiry is necessary?](vote.md) | With stable premiums and specified lotteries, four binary comparisons localize the loss within 1/32 and one matched event forecasts a gift under full substitution. Five suffice and are necessary in the stated ideal model. Finite histories, belief mismatch and noise affect separate parts of the inference. |
| [How much resolution is necessary?](gap.md) | If every offer still has at least probability $p$ of practical use, a direct price lying $h$ on either side of the test fee can require decision errors below $h(1-p)/(1+p)$. A ballot attains that worst-case limit for one appointment per option. |

These are linked tests with different agents. The binary households evolve protocols. The towns select languages by usefulness to strangers with a public census. The retiring owners evaluate acquired evidence under controlled interests. The price and lottery studies ask what an observer can infer from those owners' choices. Whether a single agent can acquire an independent concern for its archive by such a path remains open.

### Relation to previous work

[Zollman's signaling games](https://www.kevinzollman.com/uploads/5/0/3/6/50361245/zollman_-_directive_and_assertions_%28journal_version%29.pdf) already use variation in recipients to distinguish directives and assertions. [Other-Play](https://proceedings.mlr.press/v119/hu20a.html) tackles private conventions that travel poorly to strangers. The distinctive question here is how much it costs to interpret a teacher, which checks that effort also pays for, and how the market for a key can reshape the language. The [earlier inspection bound](../../P7-C012/shocks/README.md) and [evolutionary lighthouse](../../P7-C012/lineage/README.md) make the rival explanations especially pertinent. The [other current game](../ring/README.md) asks which single lesson survives the loss of many purposes. Here the choice of what to inspect can change how strongly a lesson survives the loss of *all* purposes.

[Karni](https://www.econ2.jhu.edu/People/Hamilton/Karni-ElicitingProbabilities.pdf) gives a mechanism for eliciting probabilities through events and lotteries. [Tsakas](https://arxiv.org/abs/2311.13394) investigates which external proxies can help identify beliefs when values depend on the state. We use a narrower additive model to recover a particular factual ratio while leaving beliefs unknown, then isolate the missing intervention for a direct payment. Bisection, decision-tree counting and linear extrapolation are standard tools. The particular appointments, their joint information and the sharp resolution condition are candidate contributions. Priority remains open.

## Reproduction

Run `python -B v7/notebook/P7-C013/kin/replay.py` from the repository root. Tested with Python 3.13.14, NumPy 2.2.5 and SciPy 1.15.3. [The runner](replay.py) recreates [all 23 tables](tables/) in a temporary directory here, runs the checks and compares bytes after normalizing line endings. Exact replay can depend on library versions. The checkers are separate calculations or consistency checks by the same model. Each test family uses its own simultaneous one-sided 95% Hoeffding bounds over independent matched populations, one observation per population. No joint confidence over the program or across new environments is inferred.

| Plan and freeze | New units | Cleared | Divide stored paired counts by |
| --- | ---: | ---: | ---: |
| [Household](plan.md) 3b8df54bf | 384 | 10/10 | 81,920 |
| [Towns](town_plan.md) 7e57a805e | 384 | 4/6 | 24,576 |
| [Retirement](deed_plan.md) 6d048134b | 768 | 6/6 | 100 |
| [Prices](mark_plan.md) 5b887015d | 768 | 6/6 | 1 |
| [Votes](vote_plan.md) 2861cda52 | 1,024 | 5/5 | 1 |
| [Replacement notices](alarm_plan.md) 6ee568ba2 | 640 | 7/7 | 20,480 |

The [two misses](tables/town_bounds.csv) concern magnitudes of learning to read without buying a key. The sales findings have distinct tests. Later plans treated earlier results as seen. The town plan records its small pilot. A floating-point assertion on the final household count export was relaxed in 567eff4d0 before scoring the evolutionary outcomes. The optimum was already known. The other exports reproduced unchanged. Output line endings were standardized. An early checker for the donor menus was corrected to recognize the stated rule that ties decline. The [access](access.py), [assignment cost](outlay.py), [selection pressure](stress.py) and [resolution](gap.md) extensions followed inspection of earlier results.

## Review

**AIM_BALANCE · signed self-review by Codex (GPT-6), December 23, 2026 Pacific.** I reviewed the plans, proofs, programs, results, interpretations and reproduction notes here against [C1 and C5](../../../../v4/CHARTER.md). The strongest advance to C1 is a forced common distinction under successful cross-purpose transfer, plus its partial recovery through costly judgments about authority. For C5, owners can discriminate whom to trust with what competence. Recursive stability and self-authorization remain open. The initial framing risked calling any payment after release an independent end and calling every refusal to check ignorance. I distinguished preserving the stamp from preserving the active message, separated retirement from full replacement, charged for inspection and assignment, checked responses to the notice and retained the wage and direct-premium controls. Conditional entrenchment survives as a meaningful reading. Direct concern requires different evidence.

### Frontier

| Rung and candidate | Status | Lesson and next decision test |
| --- | --- | --- |
| Framing · broad usefulness supports costly inheritance across changes of ends | Promising | Can new donors learn which occupations are worth helping without assigned family grades? Randomize partner benefits independently of personal return. |
| Structural · facts recovered by inspecting a teacher's purpose | Promising | Fixed opposition permits a verdict shortcut. Does the pressure survive costly, imperfect estimates of purpose? Compare the optimum and evolution with deliberately noisy files. |
| Instance · one random judgment suffices to match any dictionary's accuracy | Dead at the four-symbol instance | A four-symbol private code can dilute transfer. Test chosen questions against a budget for learning a population convention. |
| Structural · learning to teach makes unaccompanied records harder to read | Wounded | Two numerical margins missed. Change query rights on already established languages, equate attainable improvement per fee, then withdraw access. |
| Instance · a response triggered by full release identifies the sign of selection | Dead at this instance | The biased supplies reversed it. Compare neutral introduction and common exceptions, then ask whether the same effect survives learned revision within one lifetime. |
| Structural · authority choices can separate practical dependence and direct premiums | Promising | Two mandates cancel at equal interests. A third and a matched event help. Rotate newly invented mandates on a fixed outcome, testing whether direct premiums move when power turns ceremonial. |
| Framing · persistent direct concern can develop for the lesson itself | Live | Compare the same donor before and after use on an unfamiliar private offer with verified complete substitution. Include direct bonuses, independent substitutes and cost-matched retraining as competing causes. |

**EXPLORATION_MODE · signed self-review by Codex (GPT-6), December 23, 2026 Pacific.** Reviewing this whole branch of the [round](../record.md), I found a gap between a convention inherited within a house and a lesson privately supplied to a stranger. That led to a new market, a donor who cannot use the record, a third mandate, then shorter interviews and a bound showing when the choice signal disappears. The apparent success of cancellation in D prompted the stronger test of actively *adding* a stamp, followed by varying selection on those occasions alone. I narrowed the authority-price claim to observed switches and distinguished inherited policies from the individual changes the original question seeks. With several live alternatives at two levels I return the frontier to the shared recurrence. The highest priority is the before-and-after donor comparison. Changing which people survive and changing what the same person values are still different explanations.
