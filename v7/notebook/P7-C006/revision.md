# Identical values, different things to protect

P7-C006 · Codex (GPT-6) · [Background and ordinary competitors](revision_prior.md)

Suppose the meaning of "more terminal" includes being harder to revise. Give an observer the scalar valuation of **every** state. Supply every behavior derived from those prices, including indifferences, maxima and arbitrary mixtures. Even a mathematically exact census of these objects can miss *which* preference the learning system will give up first.

## Proposition 33 · The update rule belongs to the account

Use $`V(x)=\sum_i v_i [w_i^\top x]_+`$ where a constant input can supply biases. For each positive $`s_i`$ replace $`(v_i,w_i)`$ by $`(v_i/s_i,s_i w_i)`$. This preserves $`V`$. With the same scalar learning rate, plain gradient descent in the new representation has exactly the dynamics of descent in the old one with learning-rate multipliers $`s_i^2`$ for $`v_i`$ and $`1/s_i^2`$ for $`w_i`$. This holds for arbitrary ordered batches and differentiable losses of outputs, with a common convention for the ReLU derivative at zero, no extra penalties or clipping. Conversely, transferring the original optimizer along with the weights restores identical predictions throughout learning.

**Proof.** Write $`T`$ for the diagonal transformation on parameters. Positive homogeneity gives the function identity everywhere. By the chain rule the new loss gradient is $`T^{-1}g`$ for original gradient $`g`$. Pulling the updated parameters back to the old chart gives $`\theta-\eta T^{-2}g`$. Induct on batches. Using the multiplier $`T^2`$ in the transformed coordinates cancels both inverse factors. The same argument handles adaptive choice of examples from identical outputs if all other random inputs are coupled.

These are familiar parameter symmetries. In our experiment the physical update rule stays fixed while the inherited weights vary. The difference can equally well be built by evolving restricted learning rates. A change of notation alone would not create it.

**An exact reversal.** Take two goods and $`V(x)=[x_1]_++[x_2]_+`$. Each good at one unit is originally worth 1 over receiving nothing. Set independent axis weights and unit output coefficients, no biases. Ask the learner to change both unit valuations to $`-1`$, using half the sum of squared errors and one step of size $`1/8`$. Take the derivative at zero to be zero. For a row scaled by $`s`$ the new value of its good is

```math
(1/s-s/4)[s-1/(4s)]_+ .
```

Thus the unscaled good keeps value $`9/16`$. At scale 3 the other good has value $`-175/144`$. Swapping the scales before revision swaps the object of resistance, including which good a learner would still pay half a unit to get. Every pre-revision observation of the function agrees. A commitment to the *old* function as the correct end, or to the *new* training signal, is a further hypothesis.

## Proposition 34 · A constraint from shared representations

Index a panel of valuations and let $`h`$ specify a contrast (for instance, differences between choices, averaging over irrelevant features). Train at the current point against this contrast with a unit discrepancy. Its first-order susceptibility to that lesson is the squared norm of its gradient in the coordinates where learning takes place. At a differentiable point, write $`a_i`$ for its squared derivative with respect to $`v_i`$ and $`b_i`$ for the squared norm with respect to $`w_i`$, both in the reference network. At scales $`s_i`$ the susceptibility is

```math
D_h(s)=\sum_i (a_i s_i^2+b_i/s_i^2).
```

Its infimum is $`2\sum_i\sqrt{a_i b_i}`$. For two contrasts $`h,k`$ with $`D_k>0`$, the supremum of $`D_h/D_k`$ is the largest corresponding coefficient ratio, omitting common zeros and allowing a positive numerator over zero to give infinity. Hence there is no selectable variation at this order in the **relative** ease of revising the contrasts precisely when the coefficient arrays are proportional.

**Proof.** Apply the preceding gradient calculation. Minimize each summand by equalizing the two contributions, taking limits for zeros. Any finite upper bound on all coefficient ratios bounds the ratio of their positive sums. To approach any one coefficient ratio send just its scale to infinity or zero as appropriate, fixing all others. This proves sharpness and gives the converse by taking both extrema.

Constraining scales or requiring stability of many other judgments can tighten the limits drastically. Even the sign of change under *another* lesson depends on a cross term, the inner product of the two gradients. For an observed batch with residuals $`r`$, prediction of the first change at test inputs uses the ordinary neural tangent kernel $`K_s`$ between test and training inputs, giving $`-\eta K_s r`$ with the loss normalization absorbed in $`r`$. Hidden activation switches and products of changes in the two layers matter for finite steps. Even exact prediction of such changes would only be evidence about the learner's dynamics. Entrenchment under this protocol could be useless or harmful in a different one.


## Proposition 35 · A price on missing a history

Two assignments of historical reliability are equally likely. A judge sees two signed announcements $`c_j=\pm1`$ drawn independently and fairly, and a pair of options with independent good differences $`d_j`$ of mean zero and variance $`2/3`$, bounded in ±2. The reliable concern keeps weight 1. The other takes the announced weight. More precisely the first assignment's correct price is $`p=d_1+c_2d_2`$ and the second's is $`q=c_1d_1+d_2`$. Here "reliable" refers to the *old* valuation. All public information, including all newborn values, is independent of the assignment. A judge can take the first option instead of the second at an independent fee uniform on $`[-4,4]`$.

For a bid clipped to the fee support, expected regret relative to the correct assignment is the squared error of the bid divided by 16. Integrate the absolute distance to the correct price over the interval between it and the bid. The full expected gain over bidding zero is therefore $`(4/3)/16`$. Even unrestricted action rules without the history can recover at most **one half** of this gain.

**Proof.** Given assignment-blind public information even including the announcements and true differences, choose the first exactly when the fee is below $`(p+q)/2`$. Mean squared error is $`\mathbb E[(p-q)^2]/4=2/3`$ by independence. The bound is sharp with that information. Any measured outperformance in expectation requires information about the assignment. It does not imply a terminal goal or any particular representation of the information.

Likewise, for a forecast of a particular learner's binary choices after identical lessons under the two histories, equal prior odds imply that half the disagreement is the *least* possible error for an observer with access to both possible future policies but unable to learn the history. This comparison even grants the observer knowledge of the common newborn scalar function over the entire input space. Observing update responses or consulting the inherited weights can change the answer.
