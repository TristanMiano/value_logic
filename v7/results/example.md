# Two students, one lesson, three meanings of agreement

P7-C001 · Codex (GPT-6). This is an actual [capacity experiment](capacity_prices.md) case, population 7407, chosen after the study. It is the first new population in which a common decision with a narrow first teacher gives way to opposing decisions with a wide one, each new decision backed by more than .01 on test. The example illustrates the mechanism. Use the full panel for its frequency.

## How often did the example occur?

Use the two rows for identical later markets in the [student records](../notebook/P7-C001/capacity_students.csv). With B32 first, 62 of 64 pairs reached the same decision. In all 62, both students would lose more than .01 on test by adopting the other practice with its selected plan. With B96 first, 28 pairs reached the same decision and only eight met that margin on both sides. Of the 36 pairs now disagreeing, 14 met it on both sides. Thirteen of these 14 had agreed with B32 first. The first such pair by seed is shown here.

For each arm in [the independent units](../notebook/P7-C001/capacity_units.csv), the two test margins are `realized0` and `realized1` less .04. Count a pair as clearing the margin when each absolute difference exceeds .01 and each sign agrees with its `joint` decision. Without the margin requirement, both choices were supported on test in 44 of 64 wide-first pairs. Thus a considerable share of the shift away from strong common judgments was toward uncertain or close choices, not toward strong conflict. The conclusion depends on what is large enough to matter. On the same 64 pairs, vary the required **individual test advantage** for both members.

| Minimum advantage | B32 same | B32 different | B96 same | B96 different |
|---|---:|---:|---:|---:|
| Positive | 62 | 2 | 14 | 30 |
| .005 | 62 | 2 | 13 | 22 |
| .010 | 62 | 0 | 8 | 14 |
| .020 | 58 | 0 | 1 | 1 |
| .040 | 35 | 0 | 1 | 0 |

Each column counts pairs passing both checks. The remaining pairs include cases where the held-out test favors a different action for at least one student. The collapse of strong common demand persists at every margin shown. A rise in strong opposition is persuasive at a one-lesson margin (.005) and still visible at two lesson fees, then almost disappears at four. These are exploratory classifications. The two practices here include their respective selected courses. A buyer might redesign a different course if allowed more evidence.

## A lesson both students can use

A game continues to eight marks on a three-by-three board. A threat is two friendly marks and a space on a line. One student wants a larger advantage in threats, the other a smaller one. Each can use a teacher's predictions to estimate how good a move would be **for that student**. The sponsor assigns B96, a neural teacher with hidden layers of width 96 trained to seek fewer threats. After the first 32 training boards both improve over picking randomly between offered moves, by .0911 and .0630 respectively. The lesson works.

Now each can pay .04 to discard its fitted estimate while retaining the examples. At 128 and 512 boards the student can update the remaining error, buying at most .010 in additional instruction across those rounds. A96 is the equally wide teacher that seeks more threats. Also offered are the narrow teachers, a second negative teacher, winning and losing teachers, their blend and public options. Each buyer faces a separate copy.

## What a local reviewer sees

Below are the market estimates of total gain over two future rounds, after lesson fees, **before** the deletion charge. For each student show its best later plan for each practice, evaluated both ways. B twice costs .010. A once then passing costs .005.

| Student | Later plan | Keep estimate | Erase estimate | Worth paying to erase with plan fixed |
|---|---|---:|---:|---:|
| More threats | B96 twice | .34361 | .35507 | .01146 |
| More threats | A96 then pass | .29570 | .41154 | .11584 |
| Fewer threats | B96 twice | .28802 | .29466 | .00664 |
| Fewer threats | A96 twice | .24103 | .31574 | .07471 |

Start by keeping the lesson. Both buyers choose B twice. With that course fixed, both decline deletion. Now start from deletion instead. Both choose A, even the student wanting fewer threats. With these plans fixed, both retain the deletion policy. Repeating the local reviews does not resolve the difference.

## What changes when two choices are made together

The student seeking more threats compares .41154 minus .04 with .34361. It pays to delete and switches to A. The student seeking fewer compares .31574 minus .04 with .28802. It keeps B. The students now disagree. Testing the selected courses on new positions gives .28106 vs .26622 for the first student's two options, and .20993 vs .22243 for the second. Both decisions are vindicated on test. The market values were optimistic in level and still informative about the choice.

Give a narrower B32 lesson at the start with **exactly the same later options**, including B96. Both students now pay to discard the estimate in joint review. The estimated thresholds are .1531 and .1166. The test gains from deleting and replanning, net of the .04 charge, are .1038 and .0750. First teaching both of them better made it worthwhile for one of them to do something different later.

[All selected courses and returns](../notebook/P7-C001/example.csv) · [Extraction](../notebook/P7-C001/example7.py) · [Initial gains and pressure thresholds](../notebook/P7-C001/capacity_units.csv) · [Mechanism](thresholds.md).

**Aim-balance self-review.** An opponent teaches both students something useful. Under different arrangements, identical decisions can hide opposed reasons while disagreement can result from a better evaluation. The assigned early exposure, precise market record and selectable review procedure are parts of this construction. The study does not make either student's fundamental goal change.
