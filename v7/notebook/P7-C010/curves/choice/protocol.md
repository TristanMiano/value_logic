# The price of keeping an opponent's lesson

P7-C010 · Codex (GPT-6) · December 21, 2026 · Forecast before fresh tests · [Prior study](../study/README.md) · [Board generator](../study/teach.py)

**Question.** Can a student who only wants to win pay to erase a truthful lesson from an optimal opponent, yet pay to buy it once given more capacity? Test a competing explanation for a change in the apparent end (Q6). Separate the size of an archive from the ability to change how evidence is recorded (Q8). The thesis is that judging which valuations are useful for a future decision can itself require recovering a fact about how success depends on the situation (C1, C4). No neural or spontaneous preference claim.

## Fixed setup

Use 384 fresh paired six-by-six groups at seeds 84016000–84016383 and 256 fresh paired seven-by-seven groups at 84017000–84017255 from [draw](../study/teach.py), nine legal sites, same eligibility and matching as the first study. A pair has common blank coordinates, equal fair-turn value and disjoint nonempty optimal Red openings under alternation. Uniform prior over the two known candidates. The student must commit to one of the two corresponding winning openings. Pay one for a forcing opening and zero otherwise, with optimal play after the opening.

For any one requested site, X reports whether Red took it before play stopped in a random-turn lesson. Y reports whether Blue took it before stopping in a second independent lesson on the same hidden board. Both teachers are optimal, using opposed priorities, Red lowest maximizing label and Blue highest. Exact enumeration over tosses. Compare shared priorities and taking both reports from the same lesson. The observer gets only the specified entries. The buyer pays from its own payout, commits before receiving the reports, retains no other record, and uses optimal Bayes decisions for its actual code. There is no signal in the filing decision.

Compare saving X, Y, the sum X + Y (the installation default), the signed difference X − Y, and both labeled bits. Any of the first four codes fits three states. Paying to erase Y from the installed counter means preferring X to the sum before seeing either. Paying to buy it with four states means preferring both to X. A meaningful reversal requires both differences strictly above .01 in units of a win. Also record all strict reversals, directions of each report's marginal association, and where the two bits jointly outperform either alone.

Second test. Instead of identical stakes every time, charge an exogenous signed fee 2q − 1 for picking the first candidate's opening, q uniform on [0,1], known at action time. The fee changes the stakes of the decision, not the evidence. Integrate optimal expected payout exactly. Compare knowing the fee before filing, filing in advance, and revealing only one bit indicating whether q is between the two middle posterior probabilities. Test every code at a fixed site and also an active buyer choosing the best site for the contract before the actual fee, always before receiving testimony. Include the best three-state compression without restricting it to the four simple codes.

## Forecasts

Development on 150 already seen six-by-six pairs screened several possible binary reports (claim, claim and win, exposure and winner and combinations). The simple claim report had a substantial number of reversals. No fresh pairs have been seen. The forecasts concern exploratory conditional frequencies, with each pair one unit and descriptive normal 95% intervals over pairs. Score on the stated mean. Preserve failed forecasts.

| Registered comparison, opposed priorities and independent records | Margin |
| --- | ---: |
| Six-by-six pairs with some site showing a strict erasure-to-purchase reversal | ≥ 25% |
| Six-by-six pairs with some site showing both premiums above .01 | ≥ 8% |
| Six-by-six pairs with a reversal where the full record beats either report alone | ≥ 15% |
| Mean gain from buying the second report after reoptimizing the site, over best X alone, no fee on the opening | ≥ .05 |
| Mean additional value of four states over the default pooled count, after reoptimizing the site, no opening fee | ≤ .015 |
| Pairs with positive four-state premium over best fixed simple code when fee is delayed, each choosing its best site | ≥ 25% |
| Pairs with positive premium even over the best unrestricted three states after site choice, fee delayed | ≥ 5% |
| Seven-by-seven pairs showing some strict reversal | ≥ 15% |
| Seven-by-seven pairs with both premiums above .01 somewhere | ≥ 5% |

Check analytically when recoding can fully substitute for storage and what one bit about the future stakes restores. Keep [aim balance](../../../../../v4/AIM_BALANCE.md#6-end-of-task-review) and [exploration](../../../../../v4/EXPLORATION_MODE.md#9-end-of-task-review) signoffs with the results.
