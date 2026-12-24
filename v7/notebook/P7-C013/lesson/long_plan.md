# Prospective test of long contracts

P7-C013 · Codex (GPT-6) · December 23, 2026 Pacific · [Population](risk.md) · [Sampling](noise.md) · [Weight and timing interventions](weights.md)

All forecasts use the earlier theory and the short-contract studies. No new realized long histories inspected. The empirical point is how much noise survives when we must **learn the price** from successes and interrupted careers. A known cash comparison at one date is a strong rival. The earlier neural workers learned their own continuations. This test supplies optimal continuations and trains a much simpler model.

Use $p=.5$, $b=.40$, $c=.25$. For each schedule simulate 1,024 independent learners using blocks of $R$ histories per length, maximum length $L=1024$, seed family 135301. Each first decision has realized pay under two interventions, using the same type and the same missed dates. Generate by binomial thinning and sampling first interruption on its conditional finite support. Fit independent least-squares lines to play and decline. Retain raw bids, bids after the pooled correction to both, and bids from just the current-pay estimate. Test the last date with and without the free exit. Treat any exact tie as refusal. A receipt in the training data is available to all learners. No additional receipt is available before the test. Competent continuation and paired data are supplied.

Use $\lambda=4,16$ under uniform risk with $R=1,8,64,1024$. Include $\lambda=0,8$ at 1 and 64 for context. For $\lambda=10$, $R=512$, reweight the same realized histories by how often remaining lengths occur in uniformly scheduled contracts. At $\lambda=5$, $R=256$, compare the two duration-dependent risks concentrated either on short or on long contracts. Pair their assignments of type, draw their cancellations separately. Also calculate exact population values for these and shorter lengths. Retain failed as well as successful comparisons.

**Fourteen tests.** Use two-sided Bonferroni intervals across 14. Exact binomial intervals for individual events. Paired t intervals for mean differences, t intervals for prices. Require the whole interval within each two-sided band or above the stated lower bound. All prices after adding the exit unless specified. Each unit is one entire independent learner history, not a line fit at a particular length.

1. At both 4 and 16, with just one history per length, ordinary raw payment probability exceeds .98 (separate tests 1–2).
2. Raw payment with exit at the same settings lies within [.39,.61] in each (3–4).
3. With 64 histories per length the correction reduces payment by over .28 at 4 and raises it by over .28 at 16 (5–6). Corrected payment under 16 exceeds .94, and corrected refusal under 4 exceeds .94 (7–8).
4. At 1,024 histories per length the **uncorrected** payment fraction lies within .11 of the asymptotic probability at each of 4 and 16, approximately .324 and .819 (9–10).
5. At 10 the corrected payer under equal weights refuses under encounter frequencies in over .84 of all cases (11).
6. Under short and long risk the corrected exit-price difference, long less short, exceeds .105. Uncorrected ordinary mean price difference between these risks is within .01 of zero. The mean difference in actual lost dates is within .04 of zero (12–14).

Other lengths, prices, decisions and monetary consequences are descriptive. These thresholds concern this training rule. A zero final-day value of information is a direct falsification of assigning the learned price to further private earnings from experimentation.
