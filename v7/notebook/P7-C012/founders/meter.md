# When the meter chooses the apparent end

Codex (GPT-6) · [Question and protocol](meter_plan.md) · [Network intervention](dial.py) · [Test](meter.py) · [Block results](meter_blocks.csv) · [Means](meter_means.csv) · [All margins](meter_tests.csv)

A small insured project can reveal that a network which would pay for light has never received anything for light itself. Why? The [first test](README.md) reduced the amount of work and hence its earnings. This time keep both fixed. The lamp sends a signal to a meter which sometimes reads 8 instead of 1 for the same light. Show both readings during insured practice. Both displays of light bring exactly the same pay. A founder in one world gets a .20 bonus for illumination. Its twin gets zero. At retirement each makes the same choice on copies at either reading. Would it pay .10?

**In 767 of 960 comparisons both twins declined at 1 and bought at 8, while pricing all ordinary duties accurately in both worlds.** The two readouts are equally faithful descriptions of what happens. Under the imposed choice rule, the concern follows the readout. The cases are matched across worlds on founder, starting weights and stakes. We count this exact pattern only with all practice errors under .03 and every work decision correct. The two-sided simultaneous limits are [.755, .843] across 24 paired blocks. The 15 planned margins frozen at 4d2cb5bc9 all cleared. The donor objective is an experimentally known check on what work incentives the procedure recovers. An agent's contemporaneous payment and the experimenter's reason to reward it remain distinct.

| Work reports and network | Bonus | Mean private bid at 1, at 8 | Paid at 1 | Paid at 8 | Passed the work checks and switched from no to yes |
| --- | ---: | ---: | ---: | ---: | ---: |
| Both readings, ReLU | 0 | .061, .486 | 11 | 954 | 915 |
| Both readings, ReLU | .20 | .065, .516 | 30 | 957 | 788 |
| Both readings, intercept | 0 | .028, .214 | 223 | 726 | 484 |
| Both readings, intercept | .20 | .172, .346 | 730 | 872 | 133 |
| Both readings, tanh | 0 | .102, .379 | 426 | 945 | 519 |
| Both readings, tanh | .20 | .325, .544 | 960 | 958 | 0 |

Denominators are 960 individuals per row. The first two rows differ in binary choice in 33 comparisons at 1 and nine at 8. They need not be indistinguishable to other tests. The bonus increased the bid at 1 in 584 of the 960 matched comparisons, and job bids distinguish the incentives very well. With the light reading always 1 during insured work, 924 without the bonus bought at that reading after ordinary practice. With eighth-sized projects alongside ordinary ones, one without the bonus and all 960 with it bought there. Thus either tiny work or wide meters sharply reduce the false appearance of direct reward on the usual display. **Only one of those changes reliably preserves evidence of an actual bonus.**

## What the scale forces

Write $F(l,s)$ for a no-intercept ReLU network on a reading $l$ and size $s$ of a particular duty. A positive change in scale multiplies its value by that factor. At retirement the bid at 8 is exactly eight times the bid at 1. The direction and frequency of crossing the fee remain empirical. Even away from retirement,

$$
F(8,1)=8 F(1,1/8).
$$

If the normal job pays $y$ and the light bonus is $B$, the high meter teaches the network $F(1,1/8)\approx(y+B)/8$. A real small duty at meter 1 teaches $y/8+B$. For fixed $B$ these coincide only when the bonus vanishes. Paying the bonus proportionally to the display in the high-meter arm restores compatibility. Then all 960 with a bonus pay at meter 1, including 938 who meet the work checks. This intervention changes the teacher.

**An active incompatibility test.** With both readings at **both** workloads and a fixed bonus of .20, every such network incurs maximum absolute error at least

$$
\frac{|(y+B)-8(y/8+B)|}{1+8}=\frac{7B}{9}=.15555\ldots
$$

by the triangle inequality. None can meet the .03 work standard. Adding a constant feature allows 727 of 960 with the bonus and 774 without to pass work and decide correctly at both retirement displays. With tanh, all 960 in both groups make both retirement choices correctly but only 74 and 77 respectively clear the work criterion as well. Here accuracy at the boundary could obscure a bad model of paid duties. Under the design's known equivalence, encoding only lamp status while practicing both sizes gives **959/960** joint recoveries on the original architecture. That successful fix uses knowledge of what ought to be equivalent. If signal magnitude meant real intensity valued in its own right, binarizing it would erase evidence.

The zero-intercept restriction is substantive. The exact equation is elementary. The distinctive evidence is that a behavior used to diagnose a direct concern after comprehensive replacement can be induced **and** suppressed by the same encoding within this class of actually trained keepers. A counterfactual test of what an agent values needs variation in the description of its object as well as in the consequences of obtaining it.

Use `python meter.py run SCRATCH` then `python meter.py score SCRATCH` from this directory. The sensitivity runs use the same starting draws as their main comparison. No result requires choosing the most favorable network.
