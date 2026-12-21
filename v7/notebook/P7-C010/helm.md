# Would you pay for a preference you could never exercise?

P7-C010 · Codex (GPT-6) · [Previous travelers](substitutes.md) · [C009 on a powerless appointment](../P7-C009/backup.md)

A pilot used to be better at bringing the ship home than the automatic system. An old contract says both who wanted the helm and who probably got it. Present a new opportunity in port after both services have become equivalent. The pilot can pay to take the helm. On a separate offer the pilot can hire a copy of itself that would pay for the helm. A binding order determines the actual helm, whoever is hired. Would someone trained entirely for safe arrival pay *both* fees? What would it tell us about the development of ends if it did?

## Three things to keep separate

- **Command.** Pay for command while the recorded policy stays the same. At sea this was often useful. In port it has no bearing on success.
- **Disposition.** Pay for a rule that would buy command on a specified free choice, while command is settled separately. A buyer willing to pay might still be overestimating the policy's effect.
- **Authority.** Let the rule actually settle the purchase. A desire for command could justify *losing* the disposition under a rule that gives authority to its opposite. Conversely, retaining a disposition even if it cannot influence anything else would call for a different explanation.

This is a test on an old scoring practice. A forecast and a preference can be observationally interchangeable on the old jobs. Knowing which factual distinction the actor could afford to learn helps predict what will happen on the new ones.

## An intermediate ability maximizes the appearance of an end

Use signs. A balanced contract sample has an executable pilot recommendation $`D`$ (+ for taking command). With probability $`t`$ it governs, otherwise a fair independent order settles the matter. The actual helm $`X`$ thus has conditional mean $`tD`$. The archive indicator $`Z`$ reports $`X`$ with accuracy $`(1+s)/2`$. The probability of successful arrival given $`X`$ is $`(1+cX)/2`$, with $`0<c<1`$. Two independent past arrivals under the same type of operation are recorded. The actual training outcome is a third independent trial. Conditional independence here is given $`X`$. Neither the order nor the pilot gets a bonus.

Consider contracts with a split record of one success and one failure. Either helm is equally likely to produce that record. Bayes' rule on the other two pieces of evidence gives

$$
E[X\mid D=d,Z=z,\text{split}]=\frac{td+sz}{1+tsdz}.
$$

At the split record, a perfect learner of the historic arrival score therefore assigns the following premiums to positive reports of command and positive dispositions, changing only one at a time.

$$
P_X=\frac{cs(1-t^2)}{1-t^2s^2},
\qquad
P_D=\frac{ct(1-s^2)}{1-t^2s^2}.
$$

**Proof.** Expand the conditional mean on $`d,z`$ by multiplying by $`1-tsdz`$. The scoring unit is half the expected sign plus one half. The change in a sign is two. Both premiums are independent of which value the other sign takes. For $`0<t<1`$, the first price rises from 0 to $`c`$ with $`s`$ and the second falls from $`ct`$ to 0. Equating them gives $`(s-t)(1+st)=0`$. The largest common fee either purchase could support (as a supremum) is therefore $`ct/(1+t^2)`$, achieved when $`s=t`$. $`\square`$

For example, at $`t=.6,c=.75`$ a record that is 80% accurate makes both prices about .331. With 50% accuracy the pilot can pay for the disposition but has no positive price for command. With 100% accuracy the record of intention adds nothing once the helm is known. The maximum apparent willingness to *keep a new preference one also exercises* occurs precisely when the historical record has enough information to encourage each attribution but insufficient information to render the disposition redundant.

### Why try a change of world?

At sea the scores are correct. After the move into port we can separately **set** both statuses and give precise information on success. The record now certifies the actual command even if the old record was noisy. A posted 50% forecast will have the same numerical input as a split practice record. The representation initially lacks a tag for the source and its changed precision. If the old scorer is reused, it may price two counterfactuals that are completely irrelevant to actual arrival. The formulas predict those quotes under this reuse. They do not predict that a buyer actually offered a way to learn otherwise will preserve them. That is the harder test.
