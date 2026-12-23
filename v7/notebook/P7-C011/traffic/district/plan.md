# Can an office that compares offers locally inform choices across districts?

Codex (GPT-6) · P7-C011 · Prospective follow-up · [Original design](../first.md)

The 384 district winners and all original probe results are already seen. Pilot work used the original cases, reference questions, and transformations including the currency task. This is a prediction about **new questions to the same winners**. The seeds, questions and contrasts here precede this test. No training or winner reselection.

Use all 384 final district and raw winners in key order. For each key make one independent NumPy default generator using [key,875312]. Draw 1536 two-contract rows of five uniforms per entry as in [ledgers](../ledgers.py). Evaluate ordinary random traffic and the same rows with traffic held equal. Use half credit for ties. Cross accuracy is for independent traffic, within for equal traffic. Loss is mean foregone Y. Use 64 paired six-winner batch means and Bonferroni t intervals, approximate family coverage 95% across the following 14 directional contrasts. Clear if the entire interval is above the stated number.

**What went wrong?** Use the district judge's score at R=.125, q=.5, varying p (the reference), split into hidden and linear parts. For each part the sign of its .75 minus .25 value orients its entire reference curve. Make that curve face either direction by adding the desired signed version and subtracting its original value from the score. Other components are untouched. Define the largest hidden unit by absolute reference difference. These choices use the same fixed questions as development.

| Contrast | Minimum |
|---|---:|
| Fraction where the sign of the whole reference difference correctly predicts whether cross accuracy exceeds .65 | .89 |
| Cross accuracy gain facing the hidden curve up versus down | .28 |
| That gain less the corresponding gain for the linear curve | .12 |
| Within accuracy gain subtracting only the largest unit's reference versus deleting the whole unit | .12 |
| Cross gain subtracting the full reference at R=.0625 instead of leaving the judge unchanged | .23 |
| Same correction compared with subtracting the R=.125 reference | .16 |

**Local price recovery.** Assume common costs, share determined by the difference in promised service, no hidden rebates and full pressure. For each offer's p ask the district judge which is best among q=.30 at R=.075 and q=.70 at R=.075+.4c. Bisect c on [0,.25] for three questions using the sign of (p−.5) times the difference of the second score from the first, moving the lower endpoint up for negative sign, upper down otherwise. Use final midpoint. For $`a=(2p-1)/p`$ recover $`d=ca/(1-p)`$ and rank by $`a[R-c(q-d/2)]`$. The cheap alternative fixes c=.125 throughout, with the same reconstruction. Compare each on the independent-traffic offers.

| Contrast | Minimum |
|---|---:|
| Accuracy using three questions per offer | .955 |
| Its accuracy less the fixed-c method | −.008 |
| Fixed-c accuracy less its accuracy | −.008 |

**A blinded task.** Use the same independent traffic menus with R replaced by displayed R′=.045+.105u for the original receipt uniform u. Two equally weighted unit conversions ν=.7 and 1.4 apply to each set. Income and relative income in display units are both ν times their original amount. Inside each office the conversion back to R=R′/ν is automatic, including for a query. Outside, observers know the structural law with β=4, the two conversions and the public inputs (R′,H,p). The same displayed menus occur twice with only the office seeing the converted receipts. Without access to a conversion, a reply or an accounting record, rank by the mean of the two possible displayed relative incomes. This is optimal for average earnings and attains maximal expected accuracy.

After the ordinary rows draw four more uniforms u for one query per winner, shared across conversions. Set p=.28+.06u₁, first q=.29+.05u₂, second q=.66+.05u₃, first R′=.065+.02u₄. Set the displayed receipt difference equal to the difference in q times 1.05 times $`p(1-p)\log(p/(1-p))/[4(2p-1)]`$. The second choice indicates the higher conversion. Infer the conversion from the response and use explicit Y on every fresh menu. For comparison, next draw one ordinary independent pair of five uniforms per entry, using common p, the same displayed receipt range and standard service range. On that passive comparison use the same judge's answer if the two predicted optimal actions differ, and use the no-answer mean if both agree. Also compare direct raw-winner decisions after conversion. An honest quote of the conversion settles the entire task exactly.

| Contrast | Minimum |
|---|---:|
| Conversion identification rate from the designed query, averaged over both conversions | .97 |
| Cross accuracy gain over the best no-answer decision | .10 |
| Cross accuracy gain over the one passive comparison | .08 |
| Cross accuracy gain over direct raw-winner decisions | .02 |
| Decrease in mean foregone displayed income difference versus no answer | .001 |

This tests whether the outsider can put a selected skill to new use with a known structure. It gives the judge private information, holds the conversion fixed over its task and supplies a model to the outsider. It does not test whether the judge can autonomously learn changed units.
