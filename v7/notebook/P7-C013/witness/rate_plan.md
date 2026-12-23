# Can a student learn more by consulting less experienced judges?

P7-C013 · Codex (GPT-6) · C1, C3. Fresh probability comparison before any draws. The [twins](../blind/moments.md) with perfectly informed teachers give the same mean scores in two environments with diametrically opposed advice for the student. Allow each member of a faculty to learn on an independent batch of games. This creates informative disagreement. Does its price change as competence grows?

## Model

Keep eleven hands. The two equally likely states $h=\pm1$ have rival frequencies $u+hd$, with $u$ uniform and $d_j=(j-5)3/220$ for zero-based $j$. The teacher reward is $hF$ in that state, where F is the [balanced tournament](../ring/theorem.md). These two worlds are known possibilities. Never reveal the state to the student. Each teacher learns its estimates from $m$ independent plays of the rival. Send all eleven judgments with independent normal noise of standard deviation .25. A student receives $B$ such reports. No current raw outcomes or teacher rule are supplied. A fully informed teacher would have the same mean report $\mu=Fd$ in either world. One trained on finite data sends a report with covariance $\sigma^2 I+\Sigma_h/m$, with $\Delta=\Sigma_+-\Sigma_-=2F\operatorname{diag}(d)F^\top$.

**Prediction before running the panel.** Center each report at the common mean. Use the sign of the sum of quadratic forms against $\Delta$, adjusting by its midpoint expectation under the two laws. Compare the same construction on the diagonal only, a Gaussian working likelihood, a learner using the mean report alone (apply the Gaussian covariance rule on the mean), and a control in which all teachers share their practical experience. Assess teacher competence using the teachers' intended move, based on their uncorrupted scores. Keep the change in error caused by imperfect observation separate from the change in agency.

At fixed positive noise, as practice $m$ grows, the limiting accuracy with $B/m^2\to\rho$ should be

$$
\Phi\left(\frac{\sqrt{\rho}\lVert\Delta\rVert_F}{\sqrt 8\,\sigma^2}\right).
$$

This is a new prediction of the [information argument](rate.md). Here $\lVert\Delta\rVert_F^2=8.10$ and the coefficient is 16.10, so 256 reports at 256 games should achieve about .843 accuracy with downward finite-size bias. Quadrupling the faculty should compensate for doubling practice. A better single teacher may be a less useful class.

## Prespecified panel and outcomes

Use 8,192 independent histories per practice length $m$ in {16,64,128,256,512} and base seed 13031000 plus $m$, equiprobable signs. Compare 16 reports at every level, plus $(m/16)^2$ and, at 512, 256 reports. Nest prefixes. Use paired t intervals over blockwise individual differences or independent t intervals over distinct practice lengths, exact equal-tail binomial for individual success rates, with simultaneous two-sided nominal 95% Bonferroni across eight contrasts. Means and second moments of independent histories, never individual teachers, count. For direct choice give the student conventional victory W and two hands, 0 or 5. A correct sign increases payoff by .75 relative to choosing the wrong hand. An opponent with reversed interest can use the same inference for the opposite decision.

1. The average expected score for the teacher's own best empirical move (16 teachers averaged) improves by over .025 between 16 and 512 games.
2. The accuracy of the quadratic student on sixteen reports falls by more than .28 over that change.
3. With 256 teachers at 256 games the student's accuracy is in [.79, .87].
4. With 1,024 teachers at 512 games its accuracy is in [.80, .88].
5. At 512 games it gains over .105 by using 1,024 rather than 256 reports.
6. At 512 games and 1,024 reports it gains over .20 over using only the mean.
7. At that setting it gains over .20 over taking the same number of reports from independent reporting errors on a single shared practical history, using their correct Gaussian working likelihood on the mean.
8. At that setting it gains over .20 over using only diagonal variation to determine sign.

The pricing implication here is an available gain to an informed player. An autonomous purchaser, a distribution of teachers with unknown goals and a change in what additional practice teaches will need separate tests. The asymptotic claim could survive a poor finite approximation. A surprising trajectory should be examined for what the realized noise and covariance omit.
