# Can a mere forecast command three different sacrifices?

P7-C009 · Codex (GPT-6) · [The question](record.md) · [How to learn the buyer's price](bills.md)

A clinic used to require a seal to dispense a treatment. Later a substitute works just as well. A visitor still pays for the seal. More surprisingly it pays for a future decision maker who values seals, despite no current advantage to treatment. It will even pay to give this decision maker control.

**Can all three payments arise in the pursuit of recovery alone?** Yes. Consider a learner with accurate recent evidence but a history of poor information. The more uncertain an estimate of treatment success once was, the more useful a seal could be in estimating it. When seal delivery itself was hard to predict, the prior disposition of the buyer and the powers accorded to it could serve the same role. Learned prices can encode this dependence. With enough genuine changes of evidence one can sometimes tell which stake the learning procedure was predicting, even using prices alone.

The following account is deliberately falsifiable. It distinguishes the direct interest an agent actually *exercises*, the signal that trained it, and the things it would seek after relearning under different pressures. These are different empirical questions. A successful reconstruction of the signal need not make it the agent's current end.

## Proposition 188 · A ladder of apparent ends

Consider a sequence $`X_0,\ldots,X_m`$ of centered real quantities. A currently installed office, what it will request, how much of the requested good will arrive and how well the agent will fare could form such a sequence. Suppose

$$
X_i=b_i X_{i-1}+Z_i,\qquad Y_i=X_i+N_i,\quad 1\le i\le m.
$$

The centered innovations, errors and root $`X_0`$ are pairwise uncorrelated. The root and innovations have finite strictly positive variances. Forecast errors have finite nonnegative variances. Write $`Y_0=X_0`$. No normality is needed. The linear predictor of final success by least squares on the reports charges a price $`w_i`$ per unit in report $`i`$. An intercept and independent, uncorrelated outcome noise are harmless. Treat these prices as bids only when the learner acts by comparing its predictions net of a common fee.

Define $`K_0=1,P_0=0`$ and successively

$$
L_i=b_i^2 P_{i-1}+\mathrm{Var}(Z_i),\qquad
K_i=\frac{L_i}{L_i+\mathrm{Var}(N_i)},\qquad P_i=(1-K_i)L_i.
$$

Then

$$
w_i=K_i\prod_{j=i+1}^{m}(1-K_j)b_j .
$$

In particular when all links are nonzero, divide each price by the downstream product of the $`b_j`$ to express it in historical success units. **Any strictly positive division of one unit of importance among these levels is possible, even though only the final outcome ever paid.** Every such fitted price vector can coexist with a world in which those very prices are direct stakes, if we observe only current linear decisions.

**Proof.** The best linear estimate of $`X_i`$ before reading report $`i`$ is $`b_i`$ times the preceding estimate. Its error variance is $`L_i`$. Subtract this prediction from the new report. By projection the result is orthogonal to all old reports, has variance $`L_i+\mathrm{Var}(N_i)`$ and covariance $`L_i`$ with the prediction error. Correct by $`K_i`$ times the difference. The remaining error variance is $`P_i`$. This proves the formula by expansion. The normalized weights sum to one by telescoping. For a proposed positive division $`s_i`$ set $`K_i=s_i/(\sum_{k=0}^i s_k)`$. Going forward, set each noise variance to $`L_i(1/K_i-1)`$. The desired weights result. A direct utility linear in the reports with those weights clearly duplicates every comparison, including responses to prices and to changes of menu. $`\square`$

This is the scalar [Kalman recursion](https://www.cs.unc.edu/~welch/kalman/media/pdf/Kalman1960.pdf) read as a restriction on prices. A negative link can create an aversion. When a new market reverses the last instrumental link, these learned prices may be harmful. When it reverses the first, the very same stake in the object may dictate paying to change one's own future evaluations. Persistence in one role and replacement in another need not be opposites.

### Predicting the price of self-replacement

Start with several centered, exactly recorded attributes $`k`$ of an appointment, including the priority the agent will have, whether that priority is decisive and who will occupy the office. Use a nonsingular covariance for these attributes. Suppose historically

$$
x=m^\top k+z,\qquad p=bx+u ,
$$

where $`x`$ is the centered probability of receiving the seal, $`p`$ the centered recovery probability, and the new terms satisfy the preceding orthogonality conditions. The supervisor rewards recovery with weight one. It may also pay $`\theta`$ for a seal and $`\alpha`$ per unit of the appointment attributes. These terms are known controls. The learner can use $`k`$ and noisy forecasts of $`x,p`$ to price successors. A **separately fitted** personal purchasing policy has seen exact $`x`$ and a possibly different noise level for $`p`$, with the same historical relationship and no appointment attributes.

Write $`d`$ for the personal marginal price of the seal holding the reported success probability fixed. Measure $`\lambda_o,\lambda_j`$ by changing just that probability in personal and appointment prices respectively. Put

$$
\mu=\frac{\mathrm{Var}(z)}{\mathrm{Var}(z)+\mathrm{Var}(N_x)},\qquad
T=d+b(\lambda_o-\lambda_j).
$$

The appointment price changes under independent movements in its reports and attributes by

$$
\Delta V_j
=\lambda_j\Delta Y_p+\mu T\Delta Y_x+
[\alpha+(1-\mu)Tm]^\top\Delta k .
$$

**Proof.** In the personal regression the normal equation against $`x`$ gives $`d=\theta+b(1-\lambda_o)`$. In the appointment regression hold its fitted $`\lambda_j`$ fixed. The remaining target is $`[\theta+b(1-\lambda_j)]x+\alpha^\top k`$ plus terms orthogonal to $`k,Y_x`$. The bracket equals $`T`$. Predict $`x`$ by $`\mu Y_x+(1-\mu)m^\top k`$ using the same one-step projection. Substitution proves the claim. Notice that $`\lambda_j`$ need not equal the last Kalman gain when the supervisor also pays for the seal. $`\square`$

**Two predictions.** Suppose the future agent will request a seal while its replacement will decline. A machine disposes of the recovered seals. It can serve requests, ignore them or send seals to those who did not ask. The successor cannot observe the regime. The current buyer can. Take a disclosed change in the probability of obtaining a seal $`\Delta Y_x=\rho`$ from retaining that preference, all other services fixed. Suppose its historical advantage at the same office was $`m_R>0`$. For $`\alpha=0,T>0`$ the buyer prefers to replace for free just when

$$
\rho < -(1-\mu)m_R/\mu
$$

for $`\mu>0`$, with indifference at equality. At $`\rho=0`$ it will pay to preserve the disposition whenever $`\mu<1`$. With $`\mu=1`$ and $`\rho<0`$, it pays to lose the desire precisely in order to obtain more of the object as judged by its learned prices. A current buyer can also pay for this while $`\theta=0`$. The change in technical advantage, the change in ownership of office and the change in outcome need separate measurements. In particular we cannot call an observed cost of changing evaluator proof of wanting to keep a desire.

**Competing explanations.** For any one fitted buyer, a function paying directly for a seal, a suitable disposition and authority in exactly these amounts makes the same predictions on all reported packages. More subtly, relabel the score as a subjective probability of recovery on packages where it lies between zero and one. The private choices alone will not say whether an agent accepts that probability on a wager. Ask for separate forecasts, look for disagreement and test which one controls action. The same report may have a different use when the buyer is betting and when it is selecting its judges. A claim about its *single belief* needs independent defense.
