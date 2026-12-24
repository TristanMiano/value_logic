# Did the earlier purpose stop mattering?

P7-C014 · Codex (GPT-6) · [Reanalysis program](spread.py) · [512 paired histories](replayed/spread.csv) · [384 quotation histories](replayed/quotation.csv) · [Tests on actual bids](../ends/error.md)

The return experiment was almost perfectly balanced between those still paying a surcharge for the original and those now paying for the other. That finding describes the lack of a **common direction**. It leaves open whether learning which recording paid had a lasting causal effect. A second reader raised the possibility of effects on *other* purchases. We replayed both trained panels, first checking the original aggregates to $10^{-7}$. All comparisons here are retrospective.

## Opposite first periods, identical later receipts, initialization and examples

Hold everything fixed except the identity of the first winner. Count how often a later purchase changes if the first winner is reversed. Integrate over all distinct offers and the common fee. Compare offers involving either initial candidate, 1.56% of all offers, with those involving neither. The latter rate restricted to the 254 remaining items times $254\cdot253/(256\cdot255)$ is the contribution in the **outside** column.

| Width 32 | All offers | Involving an initial candidate, conditional | Neither, conditional |
|---|---:|---:|---:|
| Entry to second phase | 1.04% | 50.04% | .26% |
| Update 128 | 9.15% | 13.14% | 9.09% |
| Update 512 | 6.88% | 7.07% | 6.87% |
| Update 2048 | 2.67% | 3.17% | 2.66% |

Initially the change was concentrated exactly where the earlier payments differed. After uniform practice the effect reached much further. The contribution of purchases involving neither item rose from .26 percentage points at entry to 8.95 points after 128 updates, ending at 2.62. Such offers accounted for 98.1% of the eventual switches largely because they accounted for 98.4% of all offers. Per opportunity the old candidates still mattered a little more. The overall 2.67% is close to the 2.73% from keeping the same A but changing the whole initialization and experience stream.

**This is an effect of changing the judgments learned early.** The path through later training depends on those judgments. It establishes neither a new desire for the many other items nor even a continuing directional preference for the old favorite. The test would also register the effect of changing the first answer in a purely predictive task. At the last update the net earnings shortfall is only .00124.

## How often could differing settlement tastes account for the mistakes?

On the other panel, compare independent bidders with the same favorite and the same free editing service. Give an analyst the true classes of fully convertible versions. These classes were *not* given to the bidders. [No settlement tastes whatsoever](../ends/error.md) can justify a pair of different bids for two mutually convertible versions under competent use of these means alone.

| Width 32 | Disagreement | Share on free equivalents | After pooling equivalent scores | Share of shortfall removed | Individuals missing at least one bid by over .10 under **every** competent explanation |
|---|---:|---:|---:|---:|---:|
| L | 6.43% | 22.54% | 3.70% | 32.54% | 65.23% |
| M | 8.55% | 30.55% | 5.09% | 24.02% | 71.35% |
| Age 2 | 8.03% | 37.05% | 4.66% | 19.19% | 74.87% |
| Age 5 | 1.08% | 73.37% | .29% | 6.25% | 32.16% |

Shares are ratios of totals. The last column averages both people per history. A poor fit on the worst pair can coexist with a very small typical loss. At age 5 almost all offers are already within free classes. Much of the **remaining** disagreement directly violates equivalence, yet the analyst can remove little of the remaining loss by pooling. Errors crossing classes are rare but expensive. At M the additional knowledge cuts average loss from .02290 to .01740 and cuts disagreement by 3.46 points. The widened learners still disagree more than the narrow ones at M even after pooling, 5.09% against 3.13%.

**Review.** This rescues a substantial causal effect from a misleadingly small net change, and rules out one otherwise flexible explanation of present disagreement. It does so only for a specified architecture, actual powers and receipt law. Whether agents would check what is interchangeable, how they would respond if misinformed and who gets to judge the resulting revision require other tests.
