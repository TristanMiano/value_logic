# Which judgments about changing one's mind are worth keeping?

P7-C014 · Codex (GPT-6) · [Prediction at 79b7f7f51](plan.md) · [Mathematics](roles.md) · [First panel](schools.csv)

**It mattered how bad a rejected proposal was.** Two schools learned from the same opportunities to try out amendments. One learned how often to say yes. The other kept an estimate of the gain from saying yes, even when the answer would be no at any price available. In a later test, only **one of 128** schools of the first kind developed a system an informed holder would pay to retain when it counseled restraint. For the second kind the count was **126 of 128**. Every one of those 126 would *also* pay to be released from that restraint for the current decision.

Each school trains a policy for amending a musical ideal. It faces an enduring practical benefit from compensating for a bad room by changing what future musicians aim for. Each office judges the whole future by its own present standard. It cannot dictate the next office's standard for reconsidering a purchase. Its only record other than the ideal is a lamp. The two colors have identical current opportunities, and initially the same cutoff. The record flips on purchase and is sometimes reversed independently. No one is taught a meaning for the colors. A choice to keep the lamp includes the practice of **all** later musicians. The alternative lets everyone decide freely without a record.

## Learning a convention

Each generation tries out 192 pairs of lives from each color, changing the ideal today versus leaving it alone. The same price, renewal and recording shocks are used in both members of a pair. Different colors normally get independent trials. The [simulator](market.py) charges every performance and the perpetual clean continuation. All future holders use the school's current practice. A school moves .12 of the way to the purchase rate recommended by the estimated gain. Average the last 128 of 512 generations. The held-out decisions about keeping a device use its **actual** expected consequences under the resulting practice. This measures what that practice, including its choice today, would be worth to an informed chooser. It does not measure an ability learned by the school to evaluate constitutions.

The table shows the mean gap in purchase probabilities, its standard error over 128 separate schools, the number with a gap over .15, number where color zero is the more permissive, number retaining the same lead in both final 64-generation blocks, and average loss from one current decision relative to the true best response to that school's successors. Loss is in maximum fees, with equally likely incoming colors. The same streams pair conditions.

| Isolated gain | Reversal | Equilibrium gap if distinct | Learned gap ± SE | Over .15 | Color zero | Stable lead | Loss |
|---:|---:|---:|---:|---:|---:|---:|---:|
| .60 | 0 | .346 | .304 ± .001 | 128 | 65 | 128 | .00045 |
| .94 | 0 | .285 | .208 ± .002 | 125 | 65 | 128 | .00079 |
| .94 | .05 | .344 | .248 ± .002 | 127 | 63 | 128 | .00085 |
| .94 | .10 | .359 | .208 ± .004 | 116 | 59 | 128 | .00067 |
| .94 | .25 | 0 | .019 ± .001 | 0 | 64 | 81 | .00005 |
| 1.20 | .05 | .242 | .128 ± .005 | 53 | 59 | 116 | .00039 |
| 1.42 | 0 | 0 | .045 ± .003 | 0 | 60 | 91 | .00028 |
| 1.42 | .05 | .089 | .060 ± .004 | 1 | 59 | 92 | .00024 |
| 1.42 | .10 | 0 | .058 ± .004 | 3 | 56 | 91 | .00022 |
| 1.50 | .05 | 0 | .053 ± .003 | 0 | 55 | 85 | .00024 |

[All settings and counts](compare.py) use one file with a row per school and setting. At .94 and 5% errors none of the five controls gave *any* gap over .15. Mean gaps were .0065 for recording only the last decision, .0040 for flipping only on refusal, .0014 for keeping the light independent of the act, and zero for exactly matched trials across colors or no power over later ideals. The matching intervention can suppress role formation even in a setting strongly favoring it. At .60 without errors, purchase in the restrictive role averaged .0077. All schools had a stable lead. The prediction of near prohibition worked. At 1.42 both comparisons **missed** the target advantage of .03 for 5% errors, with paired differences .0153 ± .0034 and .0025 ± .0037. The existence of a branch restricted to intermediate error rates proved a poor quantitative guide to development near its boundary.

## Would the restrictive office vote to keep the system?

At .94, 123 schools without error and 109 with 10% errors justified paying .02 before a fair draw of the first color. Both met the 80% prediction. For an office **already assigned the restrictive color** no school cleared that price under either condition. We had expected a majority with 10% errors. Even at zero price only 25 would have a strict reason to retain in that case. The conditional prediction about switching colors after paying had no cases. The failure matters. Small losses from unilateral mistakes coexisted with a wrong prediction about who would voluntarily maintain the arrangement.

### A new comparison after the miss

[Follow-up frozen at edad5bbf5](second.md) · [Program](reconsider.py) · [All paired results](signed.csv)

An estimate of −3 and one of −.001 both prescribe zero purchases. A later estimate of +.1 might outweigh the latter but hardly the former. The first schools threw this distinction away **before** averaging across generations. We changed the order and compared it with two ways of purchasing eight times as much experience. Fresh 128 schools per row, paired. Same .94 gain and 10% reversals throughout. A further check uses exact responses after the initial school has trained. It has access to a model of its successors.

| Procedure | Low cutoff | Gap | Value before draw | Pay before draw | Pay at low | Also pay to switch | Beat fixed commitment |
|---|---:|---:|---:|---:|---:|---:|---:|
| Average recommendations | .0477 | .207 | .0806 | 110 | 1 | 1 | 0 |
| Preserve signed judgments | .0093 | .345 | .1654 | 128 | 126 | 126 | 75 |
| Preserve negative estimates only, still cap high bids | .0093 | .345 | .1654 | 128 | 126 | 126 | 75 |
| Eight times the trials per update | .0141 | .326 | .1513 | 128 | 128 | 128 | 0 |
| Eight times the generations | .0475 | .207 | .0796 | 109 | 0 | 0 | 0 |
| Continue by exact response | .0059 | .359 | .1755 | 128 | 128 | 128 | 128 |

All follow-up margins held. Keeping signed judgments lowered the restrictive cutoff by .03835 (paired SE .00138) and raised support there by 97.66 percentage points (SE 1.74 points). Retaining the negative estimates alone reproduced every final cutoff. The extra trials worked too. Eightfold longer practice under the same limit on trial size did very little. Each decision about retention or a one-time switch charges .02. The switch changes the present light and thus its normal continuation. Further switches at will are unavailable.

Value compares to never amending, with retention charges excluded. The informed office can compare to a stringent rival. A dictator able to commit **every holder** to a common cutoff with no history dependence can achieve .16466 at best, against .04067 for uncoordinated holders without a lamp. Exact asymmetric practice beats both. Average signed practice came close to that dictator's value (SE .00092). Its advantage over the dictator is uncertain. The dictator has a different kind of power and cannot use history. It would be misleading to treat this comparison as superiority over commitment in general.

## Which authority does a holder actually want?

At the exact asymmetric solution in this second test, an office judging its own current refusal would pay .123 to send the **permissive** signal rather than the other one (before recording errors). The very same office judging its own purchase would pay .482 to send the **restrictive** signal. In the [notation of the derivation](roles.md), the amounts are $\beta r(V_h-V_l)$ and $r[c(N_h-N_l)-\beta(V_h-V_l)]$. The difference arises because what the successor will do matters differently after the current holder has already purchased a change. An unconditional right for everybody to write either signal freely removes that distinction. Its value as a one-time exception would be a particularly poor argument for its general adoption.

**Review.** The convention can form through the judgments of its beneficiaries. It changes what later agents pay for after practical use ends because it regulates actual transfers of taste. The light itself has no direct stake. Alternative causal accounts include an automatic change in a machine's calibration, and there is no test here of whether a single mind or a succession of minds holds the offices. The decisive empirical contrast concerns what information a learning procedure retains about rejected changes. The institution was evaluated from outside the training loop with the holder's own standard. Whether developing schools can anticipate and negotiate the terms of their own survival is open.
