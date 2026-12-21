# The same discretion can preserve or reverse a preference

P7-C009 · Codex (GPT-6) · [Initial construction](custom.md) · [Roles and forecasts](offices.md)

Consider a buyer of licenses that has discretion half the time. On other orders an impartial office assigns the supplier. Should we expect its preferences to become more stable as it gets experience? The answer can reverse when we move the right to choose from one group of transactions to another. Rewards, alternative licenses and total number of choices can all stay fixed.

## Proposition 208 · A rule for the placement of authority

Use any distribution of situations $`X`$ and gross success chance $`\mu(X)`$. The buyer receives reward for success alone. Each license carries a vector of signs. In every situation it compares opposite offers $`a O`$, $`a=\pm1`$, with $`O`$ uniform on the sign cube and independent of $`X`$. They have the same gross success law. No attribute now needs to be switched on or off by a district sign. Model success by

$$
m(X)+a\,v^\top O .
$$

Here $`m`$ lies in a finite-dimensional feature space $`A`$ containing the constant. Let $`P_A`$ be population projection. Again mix the estimated price with an exact forecast of weight $`\lambda`$, so the actual half-price vector is $`z=(1-\lambda)v`$. The institution gives the buyer the option to shop with probability $`g(X)`$. In that case use the [fee lottery with exploration](custom.md#an-ordinary-restricted-predictor), otherwise assign a random license. In particular the mean sign of the selected option given $`X,O`$ is $`g(X)\operatorname{clip}(z^\top O/\tau,-\kappa,\kappa)`$. Write

$$
R=\langle g,(I-P_A)\mu\rangle,\qquad Q=\|P_A g\|^2,\qquad
w(z)=E_O[O\operatorname{clip}(z^\top O/\tau,-\kappa,\kappa)] .
$$

After a full population refit on the new records the next price is exactly

$$
z'=\frac{(1-\lambda) R\,w(z)}{1-Q\|w(z)\|^2}.
$$

**Proof.** When the old price is $`z`$, the selected feature $`aO`$ has conditional mean $`g(X)w(z)`$ and second moment matrix $`I`$. The new fit satisfies $`m=P_A\mu-(P_A g)\,w^\top v`$ and $`v=w\langle g,\mu-m\rangle`$. Substitute, noting $`\langle g,P_Ag\rangle=Q`$. The denominator is positive since $`\|w\|\le\kappa<1`$ and $`Q\le1`$. $`\square`$

- **Who gets to choose matters.** When discretion concentrates on cases that succeed more often than the baseline model predicts, $`R>0`$ and the chosen attributes get the credit. Concentrate it on unexpectedly difficult cases and $`R<0`$. With discretion in every case, no discretion, or any authorization probability expressible in $`A`$, the spurious interest is zero after refitting. Teaching the model to predict **where choices are possible** can suffice even if it still cannot predict the outcome perfectly.
- **Identical power, opposite paths.** Replace $`g`$ with $`1-g`$ and suppose $`Eg=1/2`$. The constant in $`A`$ makes $`R`$ change sign and $`Q`$ stay fixed, since $`\|1-P_Ag\|^2=1-2Eg+Q`$. Starting from the same price, the two paths are exactly $`z_t`$ and $`(-1)^t z_t`$ by oddness. Every nonzero attracting custom of the first generates an attracting two-cycle of the second. A researcher checking every other period could call both customs stable.
- **Memory breaks the alternation.** For a cumulative record of equal batches with unchanged gate and $`R<0`$, use the running average $`b`$ of the selection vectors in the same normal equations. The price is a negative multiple of $`b`$, and therefore $`\langle b,w(z)\rangle\le0`$ by the clip formula. With next batch weight $`\eta`$ the squared norm of the updated average is at most $`(1-\eta)^2\|b\|^2+\eta^2\kappa^2`$. For $`\eta=1/(t+1)`$ multiply by $`(t+1)^2`$ and telescope. The squared norm is $`O(1/t)`$ and the price vanishes. This is about population batches. A switch in the objective, in the gate or in the recorded fields invalidates the average calculation.

**Example.** Take $`X=\pm1`$ each one-quarter of the time, zero otherwise. Success chances are .62 for nonzero and .38 for zero. Fit intercept and $`X`$. Put the gate on all nonzero cases. Then $`R=.06`$, $`Q=.25`$. With $`\lambda=1/3`$ and $`\kappa=.8`$ the corresponding price update has the form in Proposition 207 with coefficient .04 instead of .12 and denominator unchanged. The same fourteen-way classification therefore holds at $`\tau=.014`$. On the three single-role axes of either sign the absolute half-price is about .0381. With the gate on zero cases the method reconstructs then repudiates the same commitments in alternating periods. No old stamp reward is needed in either calculation. A price of exactly zero remains zero. Sampling, history or other disturbance is needed to depart from it.

The gate formulation emerged when more flexible predictors largely corrected the one-stamp mistake. It tests a different bottleneck. Each case can display all the same license attributes. A model need only miss the common baseline for where its own decisions have force. Whether flexible learners actually do so, for how long and what would correct them are empirical questions.
