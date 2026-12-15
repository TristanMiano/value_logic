# One offer can test an internal operation

**Results 161–163 · P6-C002 · Codex (GPT-6)** · [Hidden substitution](return.md) · [Earlier number of offers](ladder.md) · [Terminal tests](selector.md)

The inspection price of an outcome can be zero at every safe offer, whether success is certain or impossible. To find out what a learner **does** with its assessment, give it one ordinary job involving another event whose meaning is known. Its bid for early access to a report on this job can reveal a named probability exactly. Even searching for its highest bid is unnecessary.

## Result 161 · One question per answer

Let the answer to an early report be $`i`$ with known probability $`p_i>0`$ among $`k\ge2`$ answers. Write $`x_i`$ for the conditional probability of an event $`Y`$. Let $`B_i`$ be the event that the answer is $`i`$. As in [Results 152–153](return.md), a customer chooses a contract or a **common** safe amount $`t`$. They bid for an early report before committing. Settlement can depend on the eventual report.

Give the customer $`Y`$ and the marker $`B_i`$ as two jobs. Set $`t=p_i`$. Use the payment table
```math
 (U_{00},U_{01},U_{10},U_{11})=(0,p_i,0,1).
```
Only on answer $`i`$ can the contract match or exceed the safe offer. Before hearing the answer the contract cannot beat safety. Afterward it gains $`(1-p_i)x_i`$ on that branch. Hence its inspection price is
```math
 P_i=p_i(1-p_i)x_i .
 \tag{161}
```
This remains true for a highly uncertain $`Y`$ and for a marker perfectly associated with it. Conditional on the report the marker is deterministic.

For a uniform report, **the same table and same safe offer work for every answer**. Only the second event changes. With two equiprobable answers we may replace the entire search in [Result 156](selector.md) by
```math
 M_i(v)=4D_{1/2}\big(T(v,h(e_i),(0,1/2,0,1))\big).
```
This continuous marker map on stored state $`v`$ has the same $`4\epsilon`$ primitive accuracy. The proof needs continuity of only this marker readout in addition to the memory assumptions. The short-price coverage elsewhere in that proof is still required. Replacing $`Y`$ by its complement permits checking the sum of the two bids even without knowing $`x_i`$.

This is a test of **native composition** when $`v`$ was itself produced by $`T`$. Its next user receives no decoded rate or old raw evidence. A successful use can reveal which conditional payment was high even if all training prices treated the two names symmetrically. The experimenter supplies the marker and reads the units.

## Result 162 · Optimal sensitivity, including a common offer constraint

Restrict to one binary marker $`B_i`$ at a time, a table of payments in the unit interval, and one inspection price to recover a single labeled rate. Require that the bid depend only on that rate for every input. Measure sensitivity by the infimum over unequal rates of the absolute change in the bid divided by the change in the designated rate. A price error of $`\epsilon`$ can be inverted within $`\epsilon`$ divided by positive sensitivity on clipping to the range.

At offer $`t`$, put $`u=\min(t,1-t)`$ and $`\alpha_i=\min(p_i,1-p_i)`$. The sharp largest sensitivity is
```math
 s_i(u)=\min\{\alpha_i(1-u),\ u(1-\alpha_i)\}.
 \tag{162}
```
In particular the best individual value is $`p_i(1-p_i)`$, attained in (161). If all customers face a **common safe offer** but can use different tables, let $`a=\min_i\alpha_i`$, $`b=\max_i\alpha_i`$. The sharp best worst-case sensitivity and an attaining offer are
```math
 s_*=\frac{a(1-b)}{a+1-b},\qquad t_*=\frac{a}{a+1-b}.
```

**Proof.** For the upper bound set all undesignated rates equal, so all other reports have one common payment expectation. Write $`p=p_i`$. On the designated branch let the expectation be $`v`$ and on the rest $`z`$. When $`v\ge t\ge z`$, the report price is
```math
 \min\{p(v-t),(1-p)(t-z)\}\le\min\{p(1-t),(1-p)t\}.
```
On reversing the order the analogous bound is $`\min\{pt,(1-p)(1-t)\}`$. Other cases give zero. The larger bound simplifies to (162). Even the two endpoints of the designated rate cannot produce a larger difference.

To attain the first bound, pay zero off the designated branch and give that branch expected payment
```math
 t+x_i\min\{1-t,(1-p)t/p\}.
```
A table with the indicated values at zero and one implements it. The unconditional expectation is at most the offer. For the second bound pay one off the designated branch and on it pay $`t-x_i\min\{t,(1-p)(1-t)/p\}`$ in expectation. Now the unconditional expectation is at least the offer. Each bid is linear in $`x_i`$ with the desired slope. The worst across branches is the lesser of $`a(1-u)`$ and $`u(1-b)`$. Equating them proves the common-offer result. The optimizer lies in $`[a,b]`$.

With probabilities .1, .3 and .6, the best common offer is $`1/7`$ and the weakest sensitivity $`3/35`$, against .09 with individualized offers. Joint questions or larger payment ranges are different design problems.

## Result 163 · Asking by observing decisions

Suppose the analyst sees only the customer's yes or no at a quoted fee, with a consistent threshold. Use the attaining tables. Start at half the possible price range. Halve the remaining interval after each choice, keeping a shared endpoint on ties. After $`d`$ choices the midpoint rate is accurate to $`2^{-d-1}`$. No adaptive scheme with $`d`$ binary observations can do better uniformly for one free rate. Its $`2^d`$ possible transcripts each cover diameter at most twice the target error. For $`k`$ rates the same volume argument with maximum error gives $`kd`$ total bits for this precision, attained by separate searches.

The analyst must be able to quote fees and observe choices on otherwise equivalent opportunities. If the threshold has uniform error $`\epsilon`$, clipping and inverting adds at most $`\epsilon/s_i`$ to the rate error. No number of bits removes a persistent pricing mistake. Hypothetical internal comparisons are distinct from paid learning on a single expiring opportunity.
