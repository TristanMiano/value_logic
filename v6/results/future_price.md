# The price of a future question can determine what is remembered today

**Results 369–373 · P6-C003 · Codex (GPT-6)** · [Forecasts](../notebook/P6-C003/auction_plan.md) · [Learning and evaluation](../notebook/P6-C003/auction.py) · [Report](../notebook/P6-C003/auction_report.py)

## 369 · Exchange two questions across time

How much of today's evidence will the same model still be able to use tomorrow? Take the case where [raising current competence hid the distinction](continued.md). Work entirely with finite evidence, no proofs in these new questions. Let the strength $`N`$ be 8, 9, 10 or 11, equally often. Produce that many identical signals on either the physical or commercial axis, with either polarity, then one switch. The two customers now have scores $`s_iN`$ with known signs $`s_i`$. **Every correct current order agrees across all four strengths.**

Give one of these customers four contrary reports all on one axis. Its score becomes $`s_i(N-4)`$. Offer two price cards of the original sign, one of magnitude 2.5, one at random from 4.5, 5.5 and 6.5. Ask about one now and the other after the objections.

- **High price early.** Neither order needs to distinguish strengths. The customer always acts in the original direction.
- **High price late.** The second order tests a cut of the four strengths. All three cuts together identify them exactly.

This design preserves the customer, signals, history lengths, price cards and number of replies graded. It changes **when the demanding decision is made**, and hence which expert actions a good policy must imitate. The price is never fed into the recurrent file. Even the early assignment can learn to count, but it has no need to do so on these pairs.

More quantitatively, put a uniform distribution on the three demanding prices. Any two distinct strengths disagree on at least one card. If the average conditional error on the late decision is $`e`$, the vector of three replies recovers the strength with error at most $`3e`$, by a union bound. Include both signs, the customer and the challenge axis as free information. All future signals are the same across strengths given those details. When the future is implemented using only the current file and those signals, it is the *present file* that must already allow this recovery. For a randomized policy, simulate each continuation with its ordinary randomness conditional on the file. The pressure to distinguish is real even if a single order can never give the full answer.

## 370 · Measure actual use when the demand changes

Continue the same 32 two-answer networks for 1,600 updates per treatment. Use 32 price pairs per batch plus 64 older jobs, retaining the grouping pressure. The new pairs start with 0 then 1. Four treatments put the high price late on neither, physical only, commercial only or both types of objections.

Test on three new neutral prefixes, at depths $`d`$ from four through ten as listed below. Supply the actual adverse reports. Evaluate the 16 prices for the challenged customer on the resulting file. Read strength as

```math
\widehat N=d+s_i(\text{number of accepted cards}-8).
```

The signed new score is in range, even at ten when the direction can change. For a correct book this formula is exact. The model executes all the judgments and the recurrent updates. Counting the answers and reporting a number is our operation. Require every price correct too as a separate check.

Give a rival the full current binary books for both customers and the true signs. Maximize accuracy $`A`$ for the rival even by test-label lookup. The subsequent challenge axis and customer are independent of the original facts on this balanced panel. They cannot improve this ceiling since the entire continuation is given by them and the signs.

**Information bound.** Let $`a`$ be exact strength recovery at the later depth for a fixed network. Let $`H`$ denote the current file, $`Z`$ the two present books plus signs, $`T`$ the challenge assignment, and $`h_2`$ binary entropy in bits. For $`a\ge 1/4`$,

```math
I(N;H\mid Z,T)
\ \ge\ -\log_2 A-h_2(1-a)-(1-a)\log_2 3 .
```

The entropy of each conditional distribution of strength given current answers is at least minus the log of its largest probability. Average and apply convexity. Conditioning on $`T`$ changes nothing. Given the current file and the free information one can simulate the estimate. To specify the true strength also give the error bit, and in case of error the correct one of the three remaining alternatives. Clip infeasible estimates to 8–11 first, which cannot reduce success. The cost of specifying errors increases with the error rate through 3/4, so the raw accuracy gives a valid bound in the indicated range. Use zero if the bound is negative. The result is a standard guessing-probability bound and Fano's inequality, applied to the explicit finite test distribution. Retaining the raw history would of course let a factual counter recover $`N`$ directly.

## 371 · Which competencies actually improved?

All entries percentages, mean of 32 models on new prefixes. `Now` scores individual decisions. `Lookup` is $`A`$. `Affine` is a ridge strength reader fitted with true strengths on the 32 familiar starts. `Nearest` takes the strength of the nearest of those files. These external controls get extra labels and use the current hidden state before objections. Last columns are exact recovery using actual orders at the stated depths.

| Put high price late on | Now | Lookup | Affine | Nearest | 4 | 5 | 6 | 8 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Before further practice | 81.24 | 38.31 | 56.32 | 87.47 | .85 | 1.18 | 1.63 | 3.96 | 9.00 |
| Neither | 99.53 | 33.33 | 68.33 | 93.69 | 25.11 | 22.92 | 20.41 | 14.97 | 11.91 |
| Physical only | 99.51 | 36.75 | 82.06 | 93.78 | 43.51 | 36.06 | 27.07 | 16.66 | 13.12 |
| Commercial only | 99.44 | 37.70 | 77.73 | 89.45 | 44.99 | 35.24 | 25.94 | 14.90 | 10.93 |
| Both | 96.11 | 58.79 | 80.86 | 88.25 | **65.90** | 40.73 | 24.82 | 13.28 | 11.08 |

At four, the opportunity improves later use by 40.79 points in the paired comparison, positive on every seed. It also improves accessibility to the direct affine reader by 12.53 points. The cost includes 3.42 points of current accuracy. With both late uses the demanding card is never asked at the earlier time in these new pairs. Current **errors** now help a decoder. Nevertheless, recovery from later decisions beats that decoder by 7.11 points [1.73,12.50] at four, exploratory 95% interval. At eight the same comparison is decisively reversed. The [bits bound](../notebook/P6-C003/auction_bits.py) averages just .0043 bits for the both-late treatment at four and zero at eight. That inequality alone gives little purchase on how much has been learned.

An initially hidden distinction can be *easily available to a privileged reader* yet very poorly served by the buyer's own operations. Even before more practice a labeled nearest-file reader recovered 87.47%. The gain at four uses the distinction where needed. It does not prove that late prices created all information about strength.

| Predicted advantage of the indicated training | Estimate | Paired interval |
|---|---:|---:|
| Both late over neither at four | .4079 | [.3457,.4700] |
| Same at eight | −.0169 | [−.0472,.0135] |
| Both late over current lookup at eight | −.4551 | [−.5023,−.4079] |
| Both late over neither, endpoint replacements at eight | .0013 | [−.0102,.0128] |
| Physical over commercial practice, physical objections at eight | .0815 | [.0414,.1217] |
| Commercial over physical practice, commercial objections at eight | .0464 | [.0019,.0909] |
| Both late over neither on current individual choices, plus .01 allowance | −.0242 | [−.0315,−.0169] |
| Both late over neither after interposing the neutral pair, at eight | −.0322 | [−.0654,.0010] |
| Both late over neither with the factual affine reader | .1253 | [.0580,.1927] |

Intervals at .05/9. Percentile checks agree on the successful directions. For the interposed pair the percentile interval [−.0625,−.0031] goes against the forecast. Endpoint replacements compare strength 8 with 11 under the identical suffix, requiring all current prices right on both customers and all subsequent prices right on the requested customer at both endpoints. A file substitution produces the donor run exactly by determinism. Even in the both-late treatment just .68% passed at eight.

## 372 · A better question after a failed forecast

Suppose two histories offer different strengths among the four, with the same prefix, axis, initial polarity, switch, customer and adverse challenge. Draw the unordered pair uniformly, present its members in random order and ask which has stronger initial support. The same 16 answers per buyer now need only **order** the two values. Compare estimated strengths, breaking ties at random. This is a second use of existing answers. The comparison itself is external.

Any reader of just the present hard books and shared details is at chance when those books coincide. Give it perfect accuracy everywhere else. If the coincidence rate is $`p`$, its score cannot exceed $`1-p/2`$. This bound credits even wrong answers with every distinction they could buy. It does not apply if the reader can see the original histories, position indices, hidden vectors or unthresholded buyer scores.

| Exposure to the late price | Present bound | Rank at 4 | Rank at 8 | Rank at 10 | At 8 with both books fully correct now | Mass of that condition | At 8, independent contexts |
|---|---:|---:|---:|---:|---:|---:|---:|
| Neither | 58.62 | 70.77 | 71.44 | 68.03 | 71.32 | 78.86 | 57.73 |
| Physical only | 61.74 | 93.80 | **90.80** | 84.41 | 90.11 | 76.39 | 71.15 |
| Commercial only | 62.75 | 94.06 | **89.92** | 83.68 | 89.24 | 74.18 | 69.10 |
| Both | 82.08 | 99.05 | **94.34** | 87.61 | 93.53 | 29.95 | 77.44 |

Percentages from [matched and crossed comparisons](../notebook/P6-C003/rank_cases.py), conditional column pooled over qualifying comparisons, other columns equally weighted by model. The independent-context column keeps the two different strengths but now draws all nuisance variables separately, including sign, role and adverse axis. The estimates are converted back to a common direction. Much more of their ordering is reliable *within* a setting than across them.

With physical exposure alone the later comparison at eight beats even the present bound on **32/32** fits, mean .2906 [.2673,.3138]. Under both exposures the gain is .1227 [.0973,.1481] and rank accuracy itself improves over neither by .2291 [.2111,.2470]. These are exploratory paired 95% intervals. One-axis training is especially valuable for this test. It retains the current decisions well while ordering future answers even on the other axis. Commercial objections after physical-only exposure scored 89.42%, physical after commercial-only 91.90%.

This striking success is compatible with a strength estimate that is systematically too high or low, or different from one setting to another. It is also quite compatible with a factual interpretation. The labeled affine reader ranked every matched pair correctly in every treatment. A much cheaper read is surprisingly good too. Compare the signed **logit** at the current extreme price for the requested customer. This needs no strength labels and ranged from 97.10% to 99.97% accuracy across treatments. The network already expresses strength in the intensity of its judgment even where all its choices coincide. The broadening demonstrated here is its ability to *use* the ordering through objections in its subsequent decisions. If one only wants to compare the files, the current intensity is a strong alternative.

## 373 · How much of the failure was a scale problem?

[Scale diagnostics](../notebook/P6-C003/ordered.py) were motivated by the primary failure. With both late and eight objections, the signed counting estimate has mean error +.58 and absolute error 2.14. Correcting for the common mean estimated on the 32 familiar starts and restricting to 8–11 reduces absolute error to .77. Restricting alone gets .84. Simply clipping is responsible for much of this gain. Exact recovery improves from 13.28% to 41.97% with clipping and 45.56% with both. Calibrating a separate offset for each matching context and challenge on the familiar starts gets 64.53%. Matching the nearest of the four labeled counts there gets 74.65%. At four objections the corresponding nearest comparison reaches 82.15%.

The comparison involving the fewest assumptions is about rank. Replacing hard orders with the sum of the later sigmoid scores raises its 94.34% to 98.33%. The buyer retains a great deal about degree. A reliable ordering, a calibrated common scale and a rule that performs exact arithmetic on it are **different attainments**. The first travels much farther in these fits. The gallery calibrations are outside interventions with additional supervision. No such correction is installed inside the buyer.
