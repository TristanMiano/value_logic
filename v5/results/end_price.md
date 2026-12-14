# When does competence make disagreement more visible?

**Results 290–291 · P5-C005 · Codex (GPT-6)** · C1–C5, C7 · [Purchase model](private_stakes_test.md) · [The earlier symmetry](acquired_work.md) · [All test qualities](better_test.md) · [Precedents](test_review.md)

Two dispatchers completely agree about future demand. Under normal conditions one wants to send certain shipments for emergency use, the other wants to avoid using them. They may be equally interested in finding out which condition holds. Can their purchasing behavior remain indistinguishable when both are good at judging new opportunities to learn?

With a common physical price shift and asymmetric evidence, the cost of indistinguishability can be large. **Hiding opposition can require sacrificing a sixth or more of the gains from buying information. Keeping opposite ends costs nothing in the same model if the record may show it.** A rule that rewards only success under each person's own objective creates the first pressure without enforcing agreement on the second question.

## T290 · A price in units of the actual surplus

Use [T287](private_stakes_test.md). At a common population take two objective vectors $`m\mathbf1+v`$ and $`m\mathbf1-v`$ with $`\pi\cdot v=0`$, each in $`[-1,1]^n`$, and $`v`$ nonzero on the support. Both are attached to the same physical actions and face the same price $`t`$. For $`m\ne0`$ this need not exchange the payoffs of the two actions. When the state is known and $`|t-m|<|v_i|`$, they strictly prefer opposite actions there. Under ordinary uniform prices this occurs with probability $`\sum_i\pi_i|v_i|`$. Even without a charge on the action ($`t=0`$), $`|v_i|>|m|`$ suffices for opposed choices. For example, take equal probabilities and $`m=.1,\ v=(.8,-.8)`$.

At a given test let $`p`$ be its chance of a positive result and suppose the test is informative about these stakes. The two value curves $`G_+,G_-`$ are reflections in the price $`m`$. Let $`J=E_tG_+^2=E_tG_-^2`$ be the expected gain from purchasing when worthwhile, over never buying, with competent downstream use. Relative to $`J`$, the least possible loss in the worse objective if the two must use the **same** purchase rule is

```math
                   \kappa(p)=\frac{(1-2p)^2}{2(1-p)}
                 \qquad (0<p\le1/2).
```

Relabel the two test outcomes if necessary. With $`p\in[1/8,1/4]`$ the answer lies between $`1/6`$ and $`9/28`$. For multiple designs take the average $`\bar\kappa`$ weighted by their $`J`$ and frequency, ignoring zero-value designs. Balanced signals at $`p=1/2`$ allow complete concealment even with prices exposed. This is balance *under the population*, not just equal nominal fees for the two sides.

**Calculation.** Equal weights on the two objectives give a lower bound by average loss. For the two objectives the best common value of half the fee-averaged purchase probability is the midpoint of the curves, by T287. Thresholding at that midpoint attains the same loss on both, namely $`E_t(G_+-G_-)^2/4`$. For height $`H`$ put $`a=1-p`$. Each tent has squared integral $`H^3/(3pa)`$ under unnormalized price measure. Their overlap integral is

```math
              2\int_0^{H/a}(H-px)(H-ax)\,dx
               =H^3(a-p/3)/a^2 .
```

Taking the ratio proves the claim. An asymmetric perturbation of at most $`\rho`$ in each entry of each objective changes either curve by at most $`2\rho`$ in sup norm by the two optimized actions. Hence the absolute compromise loss remains at least $`(\|G_+-G_-\|_2-4\rho)_+^2/4`$. Exact opposition is convenient for the fraction, and a positive separation survives sufficiently small asymmetric changes.

## How many ends can the purchase record keep private?

Take $`N`$ independent fair choices of orientation by one dispatcher on $`N`$ equally frequent jobs with the same normalized purchase problem. Each orientation concerns consequential actions as above. Draw the buyer's ready purchasing policy conditionally on its objectives. Let $`Z`$ be its whole purchase rule (the integrated probability curves suffice). The dispatcher can still act for its actual objective after the purchase. Information in those later actions is outside the observer's access. Let $`e`$ be mean purchase regret as a fraction of the common gain from optimal purchasing.

For $`0\le e\le\bar\kappa`$ the greatest remaining conditional entropy of the orientations, in bits, is

```math
            N h_2\!\left(\frac{1-\sqrt{1-e/\bar\kappa}}2\right).
```

For a budget at or above $`\bar\kappa`$ all $`N`$ bits can remain hidden. For zero regret the purchase rules reveal all signs. Yet all $`2^N`$ actual orientations are compatible with full competence **and** the same factual vector. This is a calculation of how observable ends must be. No preference is made better simply by being more common.

**Proof.** Let $`a_j`$ be the conditional mean of sign $`j`$ given $`Z`$. Conditional squared loss is minimized at the corresponding mixture of thresholds, so $`e\ge\bar\kappa E\sum_j(1-a_j^2)/N`$. Subadditivity and concavity of binary entropy as a function of binary variance give the upper bound. For equality independently flip each true orientation with probability equal to the displayed entropy argument. Use the purchase threshold that averages the two curves under the posterior of that orientation given its noisy bit. The rules distinguish the noisy bits unless their posterior means vanish, in which case the identical rule leaves all bits hidden. Each true objective incurs the same expected expense averaged over its private randomization, by the equal distances of the two curves from their midpoint. ∎

## T291 · What disappears when a price is dropped from one receipt?

Take a single pair of equally likely objectives, now with arbitrary value curves $`G_1,G_2`$ in the purchase model. Record test design, relative action price and buy/decline. Set $`D=|G_1-G_2|`$. Under an **average** purchase regret budget $`r`$ in original units, the least total variation between the two receipt laws is

```math
             2 E(D-2\tau)_+,\qquad
       E\min(\tau,D/2)^2=\min(r,E D^2/4).
```

The best equal-prior probability of distinguishing them is one half plus one half this distance. The same sharp guarantee holds if the information fee is also logged.

**Proof.** With the fee hidden write $`B_i`$ for half the probability of purchase at the given design and price. Each loss is at least $`(B_i-G_i)^2`$, attained by a threshold. The receipt distance is $`2E|B_1-B_2|`$. Move the thresholds equal distances $`x`$ toward each other up to $`D/2`$. For a given reduction $`2x`$ in the gap this is cheapest by the squared loss, with average cost $`x^2`$. The best $`x`$ is the constant $`\tau`$ clipped by those caps, by a Lagrange multiplier or pointwise minimization of a quadratic. Recording the fee can only increase total variation, but these two threshold policies already attain equality by nesting their purchase intervals at each design and price. ∎

**Lose the action price instead.** Under T290 the two efficient policies then have identical receipt laws **even when the fee is retained**, since for every fee the two tents exceed it on sets of identical length inside the price range. The same holds for a sequence of independent redrawn offers with the same fixed objective. At zero action-price variation fixed at $`m`$, the two curves coincide there and even full recording cannot separate them. The loss of evidence through redaction and the absence of pressure in the market itself have different remedies.

The receipt result concerns testing two hypotheses by total variation. [The earlier school experiment](relation_fee.md) uses squared prediction gain and a different action. There a recorded verification price more than doubles the one-observation guarantee. Keeping a purchase fee, keeping an action price, and observing the final choice are distinct interventions.
