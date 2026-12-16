# The price of relying on one set of judgments

P7-C001 · Codex (GPT-6). The [rank procedure](ranking.md) protects expected frequency over files, not the frequency for the particular file a buyer will inherit. How costly is that difference?

## Experiment

Use the 128 B-assigned students in 64 [probe populations](probes.md). The procedure is a follow-up on those same fits. On the 102 buyers whose two answers sometimes agree and sometimes differ, with both unanimous outcomes possible, generate 2,048 files per buyer at each size. Each has k unanimous judgments and k−1 disputed prices. Conditional on category the directions are independent Bernoulli draws with probability p and the disputed prices are independent uniform draws between the two thresholds. A simulated file is used to set a cutoff. Integrate over future independent offers exactly at the **test** value difference between the selected plans. Compare to the stationary procedure before any authority fee. Buy nothing for the other buyers, whose mixed-practice advantage is zero.

| k | Saving over all buyers | Active files that hurt | Active fifth percentile | Mean absolute change in frequency | Both value extremes unharmed |
|---:|---:|---:|---:|---:|---:|
| 2 | .0009 | 46.4% | −.0067 | .121 | 6.6% |
| 8 | .0020 | 25.9% | −.0020 | .067 | 24.8% |
| 32 | .0024 | 12.1% | −.0004 | .035 | 48.5% |

For a fixed file, benefit is affine in the gross advantage v of deletion. The last column therefore checks every valuation in [0,.15] by checking 0 and .15 on the same file. This is a sensitivity range. In particular the test appraisal can lie outside it. File-level risk here means lower **expected** return under repeated use of a given file, not the frequency of individual losses on individual offers.

**Two rivals with additional information.** Convert the J unanimous yes answers out of k to $`J/k`$. If one also knows both endpoints one can choose that fraction of the way through the **price interval of dispute**, with expected saving $`(1-1/k)S`$ for ideal saving S. Use the full [0,M] instead, and it is $`S-Mp(1-p)/(2k)`$. The first rule estimates a cutoff using a sample proportion with variance $`p(1-p)/k`$ on a shorter range. Both formulas follow from integrating the quadratic cost and the unbiased mean. At k=2, the first rival gains .0013 and the second loses .0029. The rank procedure learns the relevant scale from the disputed quote. It can lose efficiency relative to knowing the endpoints. Simulated mean deviations from predictions are below 1.73 clustered simulation standard errors over 15 checks. Drawing the cutoff directly as a beta order statistic with endpoint atoms gives a second check.

**What is affordable?** With a fixed n fresh offers, average the conditional fraction over $`m\sim\mathrm{Binomial}(n,w)`$ using $`k=\min(n-m,m+1)`$ and ordinary review when k=0. The panel's unconstrained expected saving is .00257. At 8, 32 and 128 fresh offers the rule captures 35%, 78% and 94% of this mean. If p and w are known for pricing access beforehand and switching procedure costs .001 per deployment, choosing the better of the rank procedure and ordinary review per buyer gives mean net advantages about .0004, .0015 and .0019 respectively. This is a favorable pricing calculation. Knowing p would also permit using an informed direct policy.

Each offer requires two hypothetical decisions. At n=32 the mean .0015 gain after the authority fee could support roughly .000023 per binary answer if charged across all buyers for **one** future deployment, before charging for acquiring offers or evaluating the current dispute. Reuse spreads costs and concentrates the risk shown in the table. The [paired price test](probes.md) studies how a buyer might actually acquire evidence about profitability. No complete system combining a guaranteed purchase test with fresh independent files and paid evidence collection has yet been demonstrated.

[Computation](../notebook/P7-C001/ranking7.py) · [File risk](../notebook/P7-C001/rank_files.csv) · [Second calculation](../notebook/P7-C001/rank_check.csv) · [Fixed budget](../notebook/P7-C001/rank_cost.csv).

**Aim-balance self-review.** A small file supports useful decisions without recovering the whole payoff table. A person who will live with just one implementation may rationally demand more evidence or a different safeguard. A priority is to test a refundable or reversible contract and a direct rival under the same total cost.
