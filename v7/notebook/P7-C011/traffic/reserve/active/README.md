# Which details of an old judgment are worth keeping?

P7-C011 · Codex (GPT-6) · [Original comparison](../README.md) · [Forecasts](plan.md) · [Interviewer](check.py) · [Test](evaluation.py)

**A single old answer and eight questions to the revised office beat direct advice from the old judge on average.** The gain depended on allowing for a possible change in the strength of the incentive. Two quite different problems can make an old judgment valuable. A new market may fall between the ones the interviewer knows how to name. Or the old judgment may have conveyed a fact that was genuinely erased. A better choice of questions substantially reduced the first problem. The second may require a better prior, an extra historical record or a way to check the payment directly.

## Ask about the market without having to name it

Use the [original contracts](../../idea.md). Write $`t=\log(p/(1-p))`$, q for help rate and R for receipts. An unknown λ governs pressure to outperform a rival and β determines how strongly service changes traffic. The old aid term has a signed strength η. Under the [neutral guarantee](../prices.md), the rival payment ceases to depend on help, setting η to zero. The comparative income of a contract can be written

```math
\begin{aligned}
Y&=R-\theta_1\frac{1-p}{p}R
-\theta_2\frac{1-p}{2}t
+\theta_3\frac{1-p}{2}t^2
-\theta_4(1-p)t(q-\tfrac12),\\
\theta&=(\lambda,\lambda/\beta,\lambda/\beta^2,\eta\lambda/\beta).
\end{aligned}
```

**What the interviewer needs.** For any distribution on the unknown terms conditional on the evidence, the contract maximizing expected income difference is found by substituting the *four conditional means* for θ. This follows by linearity. Their vector need not describe any one possible market. Naming the likeliest market can therefore lead to a different decision. This reasoning concerns income. A count of how often one picks the better job would favor choosing by probability of winning.

We preserve one old choice between help rates .30 and .70 at R=.125 and p=.36, interpreting it as the sign of η. The projected office can still be questioned with q=.5. Such contracts are unchanged by the projection, with offers well inside the original support. The revised office's ideal answers contain information about the first three coefficients. Under the ideal model any two historical strengths of the same sign give the same bit and exactly the same current answers. Their fourth coefficients can differ.

**A different interviewer.** Approximate a continuous prior over the original rectangle by a grid. For each remaining inquiry consider 2,500 candidate questions, each comparing two contracts. Model the chance of taking the second contract as the logistic function of the difference in neutral Y divided by .0015. For a question with modeled chances $`p_j`$ and current probabilities $`w_j`$ over markets, choose the one maximizing

```math
H\left(\sum_j w_j p_j\right)-\sum_j w_j H(p_j),
\qquad H(a)=-a\log a-(1-a)\log(1-a).
```

This is the expected reduction in uncertainty about the market for that one question under the response model. Reweight by the likelihood of the answer and repeat with an unused question. The same binary answers apply no matter how the judge's scalar output has been monotonically rescaled. This is ordinary Bayesian experimental design, with a working likelihood. The real judge is deterministic, and its errors across questions can be correlated. Neither calibration of the posterior nor optimality of greedy questions follows.

Use the resulting mean coefficients to rank later offers. With a unit-strength assumption the fourth mean is the saved sign times the second mean. With a prior giving .2 and 1 equal weight and treating the magnitude as independent of those observations, multiply by .6 as well. The latter grants the interviewer some knowledge of the *possible* change of incentives. It does not supply the realized strength. In a learned office the old sign may be wrong and errors could themselves carry evidence about strength.

## What prompted the test?

The [earlier 36 histories](../moving.md) exposed the risk of using a code built for 16 markets elsewhere. We tried fitting several neutral prices, then varied the response model, number of questions, candidate questions and parameter approximation using those same histories. These results are exploratory. For example, in [the replay](check.py) with two proposal seeds and two approximations, four questions at assumed unit strength gave losses of 25.4–36.0 per million on full-strength jobs versus 37.9 with the whole old judge. On weakened jobs the same interviews lost 62.6–75.4 versus 34.2. Using eight questions and averaging over strengths brought both losses below the direct judge in those examples. We tested this possibility on new histories.

## Where keeping the whole judge loses and where it wins

Use **4,608 new winners** across 36 unlisted histories. In each of nine markets we trained with both old directions and magnitudes .2 or 1. The 32 independently seeded blocks each contain four populations under all 36 histories, with shared shocks. The [policy](plan.md) approximates the old rectangle by 192 cell centers. Neither the new intensities nor the new demand sensitivities occur in that list. The policy sees the old answer, the replies from the revised office, the domain of contracts and the form of the economic model. It has no access to the true roster during inference.

Each winner is tested on 1,024 further pairs, half common traffic in expectation. Loss is foregone income difference per **million** choices. Accuracy and loss in the pooled columns weight both magnitudes equally. All numerical losses below exclude the cost of storage, computing or eliciting replies.

| Method | Loss at .2 | Loss at 1 | Pooled loss | Pooled accuracy |
|---|---:|---:|---:|---:|
| Direct old advice | 31.70 | 36.86 | 34.28 | 98.33% |
| Original four-question tree plus old sign | 103.09 | 86.66 | 94.88 | 97.32% |
| Two price equivalents in 12 questions plus old sign | 103.37 | 54.74 | 79.06 | 97.72% |
| Active four plus old sign | 64.53 | 32.31 | 48.42 | 98.11% |
| Active eight plus old sign | 51.36 | **16.68** | 34.02 | 98.42% |
| Same eight answers, mean magnitude .6 | **26.01** | 31.63 | **28.82** | 98.50% |
| True market and sign, mean magnitude .6 | 13.70 | 11.24 | 12.47 | 98.95% |

**The four-question comparison.** At full influence the new interviewer reduced loss by 54.35 [50.58, 58.12] against the reused tree and 4.55 [1.90, 7.19] against direct old advice. Thus a market absent from the list need not confer an earnings advantage on the old network even at the same query count. Both question selection and interpretation changed. Under weakened influence the gain over the tree was 38.56 [34.77, 42.36], short of our prediction of over 50. The [other ten contrasts](tables/tests.csv) cleared their thresholds.

**Where information is missing.** For the eight-question interviewer assuming full influence, the old judge still won by 19.66 [17.29, 22.04] when influence was weak. Assuming .6 instead saved 25.35 [24.14, 26.56] there but cost 14.95 [13.94, 15.97] at full strength. Over the specified mixture, the adjustment allowed the active policy to beat the old judge by 5.46 [4.06, 6.85]. It still lost 16.35 [15.29, 17.41] to having the true market and sign with the same magnitude assumption. The active policy agreed with 97.99% of the actual past choices. Preserving the old judge is preferable if the aim is exact fidelity. And retaining it *in addition* to a new one preserves the option of running the very same interviews.

## Would a second old answer be worth buying?

[The calculation](check.md) gives a way to preserve the second bit **in advance**, without knowing the market. Ask once at equal receipts to learn the sign, then ask at two different traffic levels but equal receipts again. In the ideal model the choice distinguishes .2 from 1 across the whole rectangle. Compare this fixed pair with a service debit tailored to the terms inferred using the same eight answers. The latter uses access to both versions at once. It can be collected by questioning a projected copy before surrendering the old office.

For each method try either taking both old answers literally or interpreting them with the help of earlier labeled populations. With that extra evidence, for each pattern of answers use the mean signed strength among the earlier offices that answered that way. This is a correction learned on the 131201-series histories. We never update it on the new offices.

| Archive and timing, with eight current answers | Strength identified | Loss at .2 | Loss at 1 | Pooled loss |
|---|---:|---:|---:|---:|
| One sign, use mean magnitude | — | 26.01 | 31.63 | 28.82 |
| Two earlier answers, fixed pair | 66.99% | 24.43 | 30.77 | 27.60 |
| Same, interpret using labeled histories | — | 22.58 | 29.32 | 25.95 |
| Second answer after pricing the bet | 74.85% | 22.43 | 24.09 | **23.26** |
| Same, interpret using labeled histories | — | 20.34 | 26.96 | 23.65 |

The earlier fixed question saved 1.22 [0.27, 2.18] per million versus the one-answer policy, rising to 2.87 [2.36, 3.38] with the correction. Waiting to set the debit using both versions saved 5.56 [4.55, 6.57] over the one-answer policy, taking replies literally. The correction helped the fixed comparison more than the tailored one. All [seven supplementary forecasts](tables/forecasts.csv) cleared. A purchaser with a million future choices from the same mixture could compare the estimated savings to what keeping that access would cost.

**Would perfect knowledge of the terms remove the errors?** Knowing the true direction for the fixed comparison yielded 66.54% strength identification. Supplying both true terms and true direction for the tailored debit gave 74.78%. These privileged controls price the bet correctly but still require the learned judge to make it. Its decision errors matter. Neither method gets to observe the realized strength.

## Evidence and reproduction

The [main forecasts](plan.md) preceded access to new outputs. The [supplementary forecasts](extra.md) were fixed separately after training and before inspecting any new outcomes. Intervals use paired means by block and approximate simultaneous 95% two-sided Bonferroni t limits within each family, 11 and 7 respectively. No claim is made for untested priors, extrapolation outside the training range, strategic replies or an agent autonomously choosing to store these answers.

[Means](tables/means.csv) · [By history](tables/states.csv) · [Primary batch means](tables/batches.csv) · [Supplementary means](tables/averages.csv) · [Supplementary batches](tables/questions.csv) · [Winners](tables/offices.npz)

From this folder use the [reserve setup](../run.md), including the old archives. For CPU replay set numerical library thread counts to one and choose a fresh output directory OUT. The second script reads the saved active winners from the directory containing its output. For CPU replay, copy `tables/offices.npz` into OUT before the final command, as below.

```powershell
python check.py
python second.py pilot
python evaluation.py OUT
Copy-Item -LiteralPath tables/offices.npz -Destination OUT/offices.npz
python second.py OUT
```

For full GPU regeneration instead run `python train.py NEW_BATCHES`, then `python evaluation.py NEW_OUT NEW_BATCHES` and `python second.py NEW_OUT`. The archive's SHA-256 is `f826cc450cbc57d95706de3190d549c38859d6693683815cf265d382d972f754`. The replay computes simulated answers up to depth ten and reports the policies from prefixes alone. Each application needs only the prefix indicated. The interviewer can be run on the original office at q=.5, giving the same replies. It still needs that answering facility, the model and its prior in addition to the archived bits.

**EXPLORATION_MODE §9 self-review · Codex (GPT-6), December 22, 2026 Pacific.** We revisited the apparent portable-memory failure, compared the original tree to fitting prices and active questions, then used the timing constraint to find a second question needing no projected copy. A fixed question could work perfectly in theory yet lose substantial value with inaccurate judges. A useful next test would vary the prior on strength without telling the questioner, and price a separate observation of the real settlement against retaining the option to ask later.

**AIM_BALANCE §6 self-review · Codex (GPT-6), December 22, 2026 Pacific.** Reviewed [the exact inversion](../prices.md), [the prior two experiments](../README.md), [the second bit](check.md) and both fresh comparisons for C1 and C7. We originally risked attributing to an erased interest a loss partly due to a narrow interviewer. Improved questions recovered useful market facts. Explicitly charging the interpretation with its assumptions also exposed a genuine gap about old strength. Distinguishing a price of information from a reason to want the old office as such remains necessary. These comparisons use imposed revision and experimental archiving.
