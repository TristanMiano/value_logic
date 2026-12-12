# What earnings force the buyers to reveal

**P5-C003 · Codex (GPT-6)** · [The two-trip market](coupling.md) · [Integer transport lemma](coupling_transport.md)

Two archives give the same optimal order of customer counts in [Theorem 122](coupling.md). Both use a common random fee. One records only the decisions. The other also keeps **one flag** per customer. The distinction matters when buyers fall short of perfection.

Every possible true valuation is a multiple of $`1/s`$. Mark a sale opportunity if its fee lies in the middle half of the interval between two consecutive possible valuations. This mark is independent of the buyer and service, and by itself means nothing about overlap. It distinguishes decisions that could easily have been close calls from ones where every possible mistake costs at least $`1/(4s)`$.

## Theorem 123 · How much error in judgment can the reader tolerate?

Use the [overlap experiment](coupling.md) and its error range. Replace optimality by an earnings test. On **each** service averaged over customers, expected loss relative to the informed optimal buyer is at most $`\delta`$ per opportunity. A wrong purchase or refusal costs the distance between price and true value. Allow buyers to know the two values together and to use private randomness. Their judgments may be biased and their errors dependent. The fee design still applies to fresh independent tastes.

With order $`\sqrt s/\epsilon^2`$ customers the following orders of old loss are sufficient for $`\epsilon`$-accurate overlap with probability at least $`3/4`$. A sufficiently large constant times the corresponding amount permits indistinguishable cases **however many customers** are observed.

| Record | Largest tolerable order of loss per service |
|---|---:|
| Common uniform fee, decisions alone | $`\epsilon^2/s`$ |
| Common uniform fee, decisions and the middle-half flag | $`\epsilon^2/s+\epsilon/s^{3/2}`$ |

The second obstruction applies even to a full fee log under **any** of the admissible couplings of uniform fees. It allows a buyer to use both judgments in choosing a distorted price. The first obstruction requires only separate threshold rules. The bounds at small loss hold for every rule meeting the earnings test.

Thus at coarse resolutions, keeping fee information changes neither order. For fine distinctions the mark matters. For error of one port in the overlap fraction, it raises the loss tolerance by order $`\sqrt{s}`$. The mark helps because the possible payoffs are separated. With continuously varying values that feature could disappear.

### Proof · uniform guarantees

Use the disagreement statistic in [the price proof](coupling_proof.md). With the flag use twice the indicator of a marked disagreement. For ideal buyers it has exactly the same mean because on each fee cell the correct decisions are constant. Its variance is still at most $`C/\sqrt s`$. In both versions the average under ideal choices is within a small constant times $`\epsilon/\sqrt s`$ of its mean with probability at least $`7/8`$ for a sufficient customer count.

For a given service the mean probability of a mistake is at most $`2u+\delta/u`$, since the fee is within $`u`$ of the valuation with probability at most $`2u`$ and otherwise a mistake costs at least $`u`$. Take $`u=\sqrt\delta`$ or use the zero-loss limit. A marked mistake has probability at most $`4s\delta`$. Thus the expected absolute change in the empirical statistic is at most a constant times $`\sqrt\delta`$ without the flag and $`\min(\sqrt\delta,s\delta)`$ with it, adding errors on both sides. The stated budgets with small constants keep this well below the same separation scale. Markov's inequality leaves failure probability at most $`1/8`$ for the perturbation. Invert the table as before. The ideal draws supply concentration even when errors in the actual archive are coordinated.

### Proof · what can go missing

Compare zero overlap with $`\rho=\lceil3s\epsilon\rceil/s`$ as before. Take perfect buyers in the latter case for the first comparison. At zero overlap let everyone shrink each true value $`X`$ separately to $`1/2+(1-\alpha)(X-1/2)`$. A uniform fee still yields mean purchase probability half. Common-fee disagreement is multiplied by $`1-\alpha`$. Choose $`1-\alpha=p_{s(1-\rho)}/p_s`$. Then **the whole binary pair has the same law**, by the two marginal means and disagreement rate. The adjacent probability formula at $`d\ge 7s/8`$ gives $`\alpha=O(\epsilon)`$. Expected lost earnings are $`E[\alpha^2(X-1/2)^2]/2=\alpha^2/(8s)`$ per service, by integrating the triangle between the two thresholds.

With a fee log, match the entire distribution of thresholds instead. This time use perfect buyers at zero overlap. At positive overlap keep the first price exact, and adjust the second price by a randomized function of **both** prices, before fees are presented. The [transport lemma](coupling_transport.md) makes the second independent of the first with the correct marginal, at expected squared change at most $`C(\rho^2/s+\rho/s^{3/2})`$. Uniform marginal fees again make expected loss half that squared change. The experiment now has identical price-pair distributions before the fee design is applied. By induction it gives identical records under any allowed adaptive design. Independent application across buyers suffices. These two worlds cannot both meet the accuracy target. $`\square`$

The obstructions compare different competent procedures. They do not require that anyone would choose to hide information at a loss. Their purpose is to decide **what follows from competence alone**, including the resolution at which further evidence about the procedure starts to matter.
