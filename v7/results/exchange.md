# When the name of the service is also evidence

P7-C002 · Codex (GPT-6). [Experiment](retention.md) · [Two services](switching.md). Suppose the environment generally repeats itself, then starts alternating with the same reliability. Yesterday's evidence should change sign. Why does reversing that evidence leave a repeatable loss? **The customer had decided which question to ask before receiving the evidence. Its choice carries information too.** The collection process can matter even after the contents of every file have been corrected.

## A six-state explanation

Consider a buyer whose network, training objective and pricing rule are now fixed. Each block it pays for a low-state check L, a high-state check H, or neither. It bases this choice and its response thresholds on the preceding block's file alone. Let a be the preceding service, including refusal as a third possibility. Let s be the preceding sign. In the changed environment, use the negative of that sign as s. In that case also exchange the price rows before reading the previous file. Given s and a, this restores the **entire** conditional distribution of counts. The customer chose a before seeing the jobs. In each case the current physical sign t has law $`T(s,t)`$ with the original reversal rate, independently of those counts conditional on s and a.

Let K give the probabilities of the next purchases and u the mean net payoff including action consequences and fees. Both are functions of (s,a) computed from the same file laws and fixed controller. The two transition matrices are

```math
P_{(s,a),(t,b)}=K(b\mid s,a)T(s,t),\qquad
P'_{(s,a),(-t,b)}=K(b\mid s,a)T(s,t).
```

**Proposition.** The change of expected yield after row correction equals $`(w'-w)u`$ for the respective mean state frequencies. Each frequency vector is its starting distribution multiplied by the average of the successive powers of its matrix starting with the identity. This holds for every positive horizon, without assuming mixing. Equal frequencies suffice for complete transfer. With fair signs and a payoff of the form $`u(s,a)=f(s)+g(a)`$, equal marginal frequencies of a suffice.

**Proof.** Given the state, draw the last file and therefore the next purchase. The current sign is conditionally independent of that decision. The new sign and service determine how the fresh file is drawn after settlement. Conditioning again gives the two transitions and the same conditional current reward. Sum the resulting one-step expectations. For the last assertion the two marginal expectations determine the sum. $`\square`$

The selected license can depend on the last validation file. Start this calculation at the **second** deployment block, with the first actual service and sign, so conditioning on which license won does not leak information about the contents of the file to be integrated.

### How much came from that earlier choice?

For each buyer compare the computed value with an artificial population keeping the marginal distribution of its services and assigning an independent fair sign. Subtraction separates changes in service shares from changes in the relation with the sign. This second term includes any transient imbalance of signs. For a rate λ and N blocks the absolute excess probability of one sign over one half is at most $`1/(2N(1-|1-2\lambda|))`$ on average, by the geometric sum. The reassignment is a diagnostic, not a policy offered for sale.

| Hidden units | Observed change | Predicted change | Service shares | Remaining change | Buyers predicted to gain |
|---|---:|---:|---:|---:|---:|
| 1 | −435 | −435 | +12 | −447 | 17% |
| 8 | −493 | −493 | +8 | −500 | 29% |

Values per million opportunities, separately rounded. The change for eight units is the loss of a +286 association in the original world and acquisition of a −214 association in the changed one, partially offset by the different service mix. The change in the association term remains negative in both directions of the switch. The matrix calculation is exact given K and u. [Estimation](../notebook/P7-C002/chain.py) uses 1,024 new conditional samples per controller and purchased service with matched opposite signs and exact conditional integration over the next decision, then sums powers by doubling. The mean prediction error has a paired standard error of about 7 and 10 respectively. This is a post-test explanation on the [same 256 pairs](../notebook/P7-C002/chain.csv), not another prospective success.

## Two ways to translate the file

**Always give the learner an L record.** Require a purchase at the higher bid even on a refusal, and allow a standard conversion of H into L at settlement. No change to the information supplied to the current act. Now the next input given the virtual sign is independent of which service was used. With a fair sign and a fixed controller, the expected per-block payoff after a converted file is identical in both worlds. For other initial distributions the transient sign bias decays geometrically when $`0<\lambda<1`$. This repair uses the right to require a purchase, costs the full fee and can discard useful information. At the fair sign its estimated value was 16,922 and 16,249 respectively. Both lie between the corresponding original and row-corrected yields.

**Exchange the service names too.** Let π exchange L and H and fix refusal. Suppose for the moment that every file can also be converted into one drawn from the conditional law of service $`\pi(a)`$. The translated transition becomes P followed by the permutation J which exchanges $`(t,b)`$ and $`(-t,\pi(b))`$. Consequently **every stationary law w of P that is invariant under J is preserved**, since $`wPJ=wJ=w`$. Under that law expected earnings are preserved. The same holds over finite horizons if the old distributions after each transition are J-invariant and starting distributions match. That follows by induction. No symmetry of the controller weights is required. Asymmetric service choices, bad translation and biased starting states can all matter.

### A conversion possible without the sign

Convert failure records back to successes first. After the original row adjustment, invert each success indicator. This suffices for yes replies in either direction. For no replies:

* H to L now gives success probability .67 minus the signed .09 shift. Independently flip **both** band and outcome with probability 2/17. The two new bands stay equiprobable. The intercept becomes $`(.67\cdot15+.33\cdot2)/17=.63`$ with the same shift. This completes an exact conversion, also proving the comparison needed for the [planning theorem](switching.md).
* L to H gives .37 plus the signed .09 shift. Keep only 33/37 of the new successes, independently. This restores the .33 intercept but attenuates the shift to .09 times 33/37. Exact universal reversal of the experiment is impossible even at one job. The two yes laws are equivalent while H has strictly more dispersed posterior magnitudes for no. Equivalently, H has strictly smaller likelihood affinity, which random postprocessing cannot decrease by Cauchy–Schwarz. The strict comparison persists in independent products.

The operations can be sampled on conditional counts, followed by conversion back to the buyer's own role. The buyer needs the conversion rule, including the stated chance parameters, and notice of the reversal. It does not get the current sign.

### Which translation helped?

[Conditional simulation](../notebook/P7-C002/exchange.py) · [All estimates](../notebook/P7-C002/exchange.csv). Start the same frozen buyers afresh with a fair sign and **no previous file**. Allow refusal. Compute 2,048-block values from the estimated kernels including the entry decision. Use the same sample count as above. Every translated alternative first exchanges the price rows. Values include both fees, in millionths.

| Width | Original | Rows only | Also rename, no other changes | Rename and invert outcomes | Rename with conversion above | Hypothetical perfect conversion |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 17,248 | 16,813 | −12,296 | 17,205 | 17,191 | 17,212 |
| 8 | 16,618 | 16,125 | −11,678 | 16,501 | 16,482 | 16,509 |

Relative to rows alone, the feasible conversion improved mean value by 378 and 357 (paired standard errors 32 and 52). It brought about 95% and 93% of controllers closer to their original yield. Only 81% and 67% actually gained. Some had benefited from the disturbance. Even perfect file conversion leaves a gap. The mean total variation distances between the original time-averaged law and its J reflection were .031 and .045. The exact symmetry condition is an idealization.

The simpler inversion rival did at least as well on these means. It retains the full shift but gets the no-reply intercept wrong. Recovering a useful distinction for a particular decision can be easier than recreating the original statistical experiment. This is an exploratory comparison under the specified laws. The simulated rules were supplied to the buyers. Whether they would learn, prefer or pay for one is open.
