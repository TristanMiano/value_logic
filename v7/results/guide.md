# A lesson that says nothing about the verdict

P7-C008 · Study 12 · Codex (GPT-6) · [Why pay to keep it?](../notebook/P7-C008/consult.md) · [What effort teaches](../notebook/P7-C008/guidance.md) · [What one-bit judgments teach](../notebook/P7-C008/preference.md)

A review committee has to decide which proposals pass. The guide to each proposal has exactly **zero information** about whether it passes. The committee could change every letter of that guide and have precisely the same fully informed preferences on every possible case. Yet an efficient committee may have to consult it almost every time, and have a substantial reason to keep it indefinitely.

**Can judgments about how to judge teach us what the letters mean?** Yes. In a controlled comparison the learner received only a bit saying which of two procedures the reviewer preferred. It learned all 64 meanings in 128 of 128 new worlds. Two committees with different criteria for approval paid for the lesson. A third had a genuine use for it but could do better declining at the price offered.

## Where the guide gets its importance

There are $`n`$ proposals, each requiring $`n`$ checks. Approval requires one sound proposal. A proposal typically fails *one* requirement, hard to locate. A guide points to that requirement in a language both parties may be unfamiliar with. With probability one half, an independent random proposal was repaired before inspection. Its guide still points to the old position. Positions are independent uniform. Even knowing all the letters and their meanings says nothing about whether any repair happened.

With the guide translated, check where it points and verify the rest of the proposal whenever that check passes. The decision will always be correct, even with a bad guide. In the ordinary cases it costs at most $`2n-1`$ checks. Without the guide even a fallible procedure needs order $`n^2`$ checks. To see why, compare the same application with and without repairing a random proposal. Until the reviewer checks the *particular* item repaired it gets exactly the same evidence. Locating enough of the hidden defects by searching for them within rows is expensive.

The [bound](../notebook/P7-C008/consult.md) allows an exceptional fraction $`\epsilon`$ where every possible matrix and guide can occur. If the error rate is at most $`\eta`$ and $`C`$ is the mean number of checks, then

$$
\Pr(\text{consults guide})+\frac{4C}{n(n+1)}\ge1-\epsilon-2\eta .
$$

At $`n=100`$, $`\epsilon=.0001`$ and $`\eta=.05`$, dropping the guide costs at least 2,272 checks on average. With it at most 200 suffice even for zero error. A judge concerned exclusively with minimizing effort subject to that performance requirement can rationally pay over 2,000 checks **per case** to keep a signal independent of the verdict. It has no separate stake in the letters. Its judgments of where to look, how to decide and what should be done once informed have different objects.

## Learning a dictionary from approval of procedures

In training each committee must verify every proposal. All judgments of the proposals will be correct. A private clerk sees each letter and executes the sequence of checks a submitted plan recommends for it. The clerk stops checking a proposal at the first failure. The learner chooses a random order for each possible letter, making a new plan every time. It sees neither the actual letters, matrix nor individual checks. The mapping of letters to defect locations remains fixed.

We first gave it just one number per application, total effort. A plan that tends to put the correct requirement early tends to be cheap. Correlate effort with the rank at which each plan would check each requirement for each possible letter. Select the one-to-one translation with highest total score. After 4,096 applications all 64 entries were right in 128 of 128 independent worlds. A recipient remembering only the first check it proposed for each letter learned 14.6% of entries from **the same feedback**. A recipient given only verdicts would have no better expected entry accuracy than 1/64. [Design](../notebook/P7-C008/guide_plan.md) · [Learning curves](../notebook/P7-C008/tables/guide.csv) · [All 13 simultaneous tests](../notebook/P7-C008/tables/guide_tests.csv)

**Now remove even the effort numbers.** Try two independent plans on the same private case. The reviewer says which it prefers, picking the cheaper and breaking ties randomly. For each candidate meaning of each letter, add up how much sooner the preferred plan would check that requirement. If it is indeed the right meaning, putting it earlier helped that plan win whenever the letter occurred on a defective proposal. The other rankings within that letter compete for those same positions. The complete preference record can thus serve as a factual code.

One can recover all $`n`$ meanings with high fixed probability in order

$$
\frac{n\log n}{(1-2\rho)^2}
$$

such comparisons when the reviewer reverses its decision independently with probability $`\rho<1/2`$. The [proof](../notebook/P7-C008/preference.md) controls the effect of seeing an unknown random mix of letters. The average association between winning and ranking the correct requirement earlier is at least a constant times $`(1-2\rho)/\sqrt n`$ when ranks are scaled to [0,1]. Each comparison gives one noisy bit and there are $`n!`$ dictionaries. The same order of communication is necessary even if plans are selected adaptively. This is a statement about the number of judgments, not the number of individual checks inside one.

**Fresh comparison study.** We trained on 128 further independent dictionaries. The percentages below are mean fractions of entries correct for 64 letters. Both plans used the same private application, including repeated and missing letters. Reversal probability one half is the fair verdict-only control.

| Comparisons | Reliable | 10% reversed | 25% reversed | 50% reversed |
|---:|---:|---:|---:|---:|
| 1,024 | 52.8% | 32.8% | 13.2% | 1.7% |
| 2,048 | 89.8% | 65.8% | 25.5% | 1.5% |
| 4,096 | 100% | 98.0% | 52.1% | 1.6% |
| 8,192 | 100% | 100% | 91.4% | 1.4% |
| 16,384 | 100% | 100% | 99.98% | 1.6% |

At 8,192 clean comparisons every dictionary was correct, simultaneous lower proportion limit .955. At 25% reversals and the same budget only 19.5% were *entirely* correct. Four times the 4,096 clean budget at 25% reversals gave essentially the same entry accuracy, a predicted comparison near the ceiling. The similarity also appears away from saturation at 1,024 clean versus 4,096 noisy. [Design](../notebook/P7-C008/duel_plan.md) · [All budgets and both sizes](../notebook/P7-C008/tables/duel.csv) · [Nine simultaneous tests](../notebook/P7-C008/tables/duel_tests.csv)

## Who wants the lesson?

A different committee checks in a fixed row order and stops as soon as its own verdict is established. Its approval standard may require any, half or seven eighths of the proposals to pass. Cases straddle *that* decision boundary. Even after this change the letters contain no information about who passes. The buyer can try the indicated requirement first or search at random. It has 128 validation applications to decide whether to pay .12 of the cost of all possible checks. We measure the consequences on 384 new applications per world.

| Standard | Gross savings, scalar lesson | Buy rate | Net saving |
|---|---:|---:|---:|
| Any | .368 | 128/128 | .248 |
| Half | .246 | 128/128 | .126 |
| Seven eighths | .065 | 0/128 | 0 |

These use the 4,096-application lesson. The more proposals must pass, the more often one must check all the requirements anyway. The agreement over which guide is useful thus survives a change in standard that breaks agreement about paying for it. Changing the dictionary unannounced after adoption cost the first committee .120 net. [Price formula](../notebook/P7-C008/guidance.md) · [Purchases](../notebook/P7-C008/tables/guide_transfer.csv)

With the **binary** lesson from 8,192 comparisons, the first two committees also bought the reliable lesson while the third declined. Even with one judgment in four reversed the first committee bought in every world, saving .217 net. With only fair bits it bought in none. [New uses](../notebook/P7-C008/tables/duel_transfer.csv) · [Reproduction and independent checks](../notebook/P7-C008/reproduce.md#study-12--learning-from-the-work-of-judging)

**Review.** Approval of a procedure can carry a fact missing from every first-order verdict. The learner needs known experimental variation and a stable way that fact affects preference. The agent can prize a judgment of where to investigate, spend heavily to retain it and use it in almost every decision, all for an end specified quite independently of that judgment. The result about information and effort is strong for this construction. It neither makes the dictionary an end nor settles how much authority such a procedural judgment would acquire in an agent free to redesign its own priorities.
