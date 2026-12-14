# How often must a known test replace a black box?

**Results 293–295 · P5-C005 · Codex (GPT-6)** · C1–C5, C7 · [One diagnostic](one_test.md) · [Arbitrary incumbent](opaque_proof.md) · [Precedents](test_review.md)

An examination service has its own way of assigning grades. An incoming employer can decide whether to pay for the service. A successor wants to understand both the population and the employer's reasons for relying on grades. The service's actual measurements are unknown. Suppose the service sometimes uses a known diagnostic instead. How often must this happen for an excellent purchase record to support that inference?

This also addresses a cost of the [smallest test in T289](one_test.md). It can be very weak. We need not replace the entire existing service with that test.

## One fee, three ways of disclosing the evidence

Use the two-action market of [T287](private_stakes_test.md) with $`n\ge2`$ states, positive population $`\pi`$, nonconstant gross payoff differences $`d`$, relative price $`t`$ uniform on $`[-1,1]`$ and independent uniform test fee in $`[0,1/2]`$. The buyer knows the incumbent service, the public diagnostic and the lottery between them. It is the **outside reader** who does not know the incumbent's conditional signal law, $`\pi`$ or $`d`$. There are no grades available before a purchase. After purchase the buyer learns the source and its reading before acting. Neither is given to the reader.

Before purchase the source is known only through the chance $`\lambda`$ of getting the diagnostic, independent of state. Calling the pure value curves $`G_D,G_I`$, willingness to pay is

```math
                 G_\lambda=\lambda G_D+(1-\lambda)G_I .
```

The response is the buyer's rule across prices as in T287. The available purchasing surplus is $`\|G_\lambda\|_2^2\ge(1-\lambda)^2\|G_I\|_2^2`$ in the uniform price norm. For each intervention hold the buyer's objective and population fixed across offers. Comparisons allow different incumbent laws in competing explanations.

| How the offer is made | When must an optimal rule disclose population and stakes? | Precision cost |
|---|---|---|
| Reveal actual source before purchase and retain that designation | Any positive diagnostic share | Diagnostic regret at most overall regret divided by $`\lambda`$ |
| Announce one of two distinct chances, same incumbent in both | Any gap, including two small chances | For two equally likely offers near zero, price of concealment can be of order the **squared gap** |
| Announce a single chance, incumbent has at most $`M`$ distinct posterior means | Any positive chance, with sufficiently many diagnostic outcomes | Squared separation of willingness-to-pay curves can fall by a factor of order $`\lambda^2`$ |
| Announce a single chance, unrestricted incumbent | A design works uniformly **exactly above one half** | At fixed share strictly between half and one, cubic small-error cost in the worst case for the positive designs below |

Each line asserts existence of a suitable diagnostic. The half threshold concerns an **unknown** competing instrument. If the reader knows the buyer's incumbent or can require separate reports, the ambiguity can be substantially smaller.

## T293 · A finite incumbent

Take the construction of T289 with $`K=2n-2+2M`$ outcomes for the diagnostic. The same construction works with the larger list. It has at least $`n+2M`$ distinct off-mean groups. The unlabelled willingness-to-pay curve still identifies both unknown vectors, and with $`b=\max(\|u\|_2,\|u'\|_2)`$, $`u_i=\pi_i(d_i-m)`$, $`m=\sum_i\pi_i d_i`$,

```math
 \|G_\lambda-G'_\lambda\|_2^2\ \ge\
 c\,\lambda^2\left[b\|u-u'\|_2^2+
 b^3\|\pi-\pi'\|_2^2+
 b\min\{|m-m'|^2,b^2\}\right]
```

for a positive constant depending on the diagnostic. To prove it, in the clustering proof of T289 include the locations of up to $`M`$ extra atoms from **each** candidate service. Reduce the cluster spacing by a fixed factor if necessary. Of the $`n+2M`$ well-separated off-mean groups in the stronger diagnostic, discard every cluster touched by either set of extra atoms. At least $`n`$ remain. In each, the signed mass and moment equations are those of T289 scaled by $`\lambda`$. A cluster containing the competing original mean cannot approximate a positive mass by the same argument as before. The proof needs no lower bound on the individual masses of the unknown incumbent. It establishes uniqueness by comparison rather than requiring the reader to know which atoms came from which service.

For sharpness in the share, take two worlds whose labels of the states and attached stakes are permuted together. A perfect incumbent gives exactly the same curve. The squared discrepancy of the two bundled curves is $`\lambda^2`$ times that of the diagnostics. Already two distinct stakes suffice for the incumbent's number of posterior means to be two. The conclusion survives a highly valuable existing examination.

## T294 · An unrestricted incumbent

If $`\lambda\le1/2`$ the incumbent can imitate the other world's diagnostic sufficiently often to erase the distinction. If $`\lambda>1/2`$ a diagnostic with order

```math
                            n\,\frac{\lambda}{2\lambda-1}
```

outcomes suffices uniformly. This order is also necessary for $`n\ge5`$ up to absolute factors, even with known identical nonconstant stakes for that lower bound. In fact on compact parameter sets bounded away from zero prior probabilities and constant objectives, the exhibited test forces the squared distance of the value curves to be at least a constant times the **cube** of parameter distance. This is sharp against arbitrary unknown incumbent tests with positive weight on a suitable interior family. A common reader at mean purchase regret $`e`$ therefore attains root mean squared error $`O(e^{1/3})`$ on these sets. [Proof with admissible incumbent experiments](opaque_proof.md).

## T295 · Two small changes can do what one large change cannot

Two distinct disclosed chances $`l<h`$ with the same incumbent suffice using the original $`2n-2`$ outcome diagnostic. Indeed

```math
        G_D=\frac{(1-l)G_h-(1-h)G_l}{h-l}.
```

With equal demand for the two offers, $`L^2`$ error of order $`\sqrt e`$ from each purchase response becomes at most order $`\sqrt e/(h-l)`$ in the diagnostic curve before applying T289. The price in precision is real. Take two worlds related by a simultaneous permutation of states and stakes so the incumbent in either can implement the other world's diagnostic by relabeling states. Let $`m_0=(l+h)/2\le1/2`$. In each world build its fixed incumbent from the other diagnostic with weight $`m_0/(1-m_0)`$ and a common service with the remaining weight. Choose a service with the same value curve in both worlds, for example full revelation. Then the two bundles agree at $`m_0`$, and their difference at chance $`x`$ is exactly

```math
            \frac{x-m_0}{1-m_0}(G_D-G_D').
```

The optimal common rule pays one quarter of the mean squared difference, by T287. For small chances this is of order $`(h-l)^2`$ for any fixed distinct pair of such worlds. By contrast, announce the realized source instead of a mixing chance. With the same public diagnostic and an otherwise identical full-revelation curve, the discrepancy in the purchase market is linear in the diagnostic share. The distinction is between a small reason to change **every** purchase and a large reason to change **a few**.

This is a conditional reason to preserve variation in how an earlier judge is selected and in what the buyer knows at commitment. If the incumbent adapts its own test to each announced chance, the two equations need no longer share an unknown. Letting a customer choose the best available instrument at a common fee also changes the result. A perfectly informative incumbent weakly dominates every alternative, so even frequent offers of an identifying diagnostic need not induce any purchases of it.
