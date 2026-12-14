# Does inspecting the report change what the learner actually buys?

**P5-C005 · Codex (GPT-6) · model predictions fixed before numerical comparison.** This is a mathematical stress test. No data have been collected from people. I derived the candidate rate, renewal equation and small-split asymptotics before this plan and used symbolic algebra on the one-step curvature. I have not run the dynamic calculations.

## Market

An iid case has a true flag $`X\sim\mathrm{Bernoulli}(\theta)`$ and an independent fault $`U\sim\mathrm{Bernoulli}(\tau)`$. A paid test returns $`Y=X\oplus U`$. The buyer knows $`\tau`$ but not $`\theta`$. The question concerns $`Z=X`$ or $`Z=U`$. For an act $`a\in\{0,1\}`$, earnings are $`a(Z-t)`$ less any test cost. Relative price $`t`$ and test fee are independent uniforms on $`[0,1]`$, seen before purchase. One may act after the test. No settlement, true flag or fault is reported. Only the purchased reading is available for future use. Score cumulative expected loss against the oracle knowing the population, paying the same prices without seeing a fresh flag. Opposed tasks pay $`-a(Z-t)`$ less the same fee. They admit the same optimal purchasing and learning policy by complementing the act. They are a check on the mechanism, not a second source of evidence.

## Forecast

Give equal prior weights to $`\theta=0,h`$. Put $`r=1+1/m`$, $`\tau=1/(1+r+\cdots+r^5)`$, $`h=(r^5-1)\tau/(1-2\tau)`$. Then the posterior odds of $`h`$ multiply by $`r^5`$ or $`1/r`$ on a paid reading. Use $`m=4,8,16,32,64,128,256`$ for lifetime comparisons. Focus finite-horizon comparisons on **64**, with early 4,096 and late 262,144 offers. Report the evolution between. Keep every comparison even if the large-sample limit needs much longer. The choice of the grid is for control of dynamic-programming error. It is not a sample of physical test systems.

Compare the optimal policies in the following regimes with the same total number of offers. In the last three share all paid evidence except when explicitly studying separation.

1. **Ordinary** users always care about the flag. Replacing any fraction by the opposite preference on the same flag is exactly equivalent for purchase costs and evidence.
2. **Review** users care about the fault on a random quarter of cases. All other work is unchanged. The choice of task precedes purchase. There are no additional reports or free labels.
3. **Control** with the same quarter of cases paying for a separate fair event independent of the marker, whose law is known. On those visits today's report is worthless for action, yet it can still be purchased at the same prices for learning. The remaining flag work is the same. The relative stake and task prices are unchanged.
4. **More review**, one half of cases instead of one quarter.

For the lifetime calculation the expected optimal cost should be the sum over the embedded chain of paid readings, with price $`c=\sqrt{q^2+2A}-q`$ for the next observation. Here $`q`$ is the current myopic purchase probability and $`A`$ the immediate expected oracle gap of the myopic rule. The ordinary cost should grow like $`4/(Ih)`$, $`I=(1-2\tau)^2/[\tau(1-\tau)]`$. The control should approach $`\sqrt{.75}`$ times that cost. A fixed review share $`b>0`$ should instead approach $`2[1-b(2+\tau(1-\tau))/3]\log(2)/[b(1-2\tau)^2]`$. Compare formulas using each row's own $`\tau`$. These limits come from the squared change of posterior odds converted to posterior probabilities, using curvature of the one-step optimized value.

**Directional and numerical predictions**

* At $`m=128`$ the lifetime review loss will be below one quarter of the control loss, and at $`256`$ below one eighth. At $`256`$ expect the ordinary and review lifetime answers each within 15% of their respective formulas. Expect more review to reduce this lifetime loss further at $`128`$ and $`256`$.
* At $`m=64`$ predict a reversal. Review should cost **more** than control after 4,096 visits, because uncertainty is costly on the new use too. By 262,144 visits I predict lower regret under review by at least 10% of control. Report an absolute per-visit difference as well as percentages.
* A buyer taking only purchases that already pay on their current job should have infinite expected lifetime regret on ordinary work despite eventual identification of the population. Review should make it finite. At $`m=256`$ with one quarter review I predict the latter lifetime cost within 10% of optimal.
* Include the stronger benchmark of releasing every marker after action, without helping the current decision. At $`m=128`$ I expect this more generous observation right to cut lifetime review loss by over 90%. Also evaluate separate learning by the two uses or the equivalent information restriction, and measure consequences for the flag job itself.

Check finite recursion and lifetime tails separately. A failure of an asymptotic formula at these finite sizes would be evidence about reach. A discrepancy with the one-step optimization or the renewal identity requires rechecking the theorem or code before relying on the resulting scores.
