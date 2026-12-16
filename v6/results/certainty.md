# Was it a proof or an overwhelming incentive?

**Results 337–340 · P6-C003 · Codex (GPT-6)** · [The failed prediction](dual_buyer.md) · [New test](other_customer.md) · [Earlier work](../notebook/P6-C003/reading.md)

A decisive message directs a merchant to accept every offer. The merchant obeys. Now reverse the event being bet on. Should the bet be refused? It depends on what the message meant.

## 337 · Four readings of the same certainty

In the [price task](reversal.md), work on bounded histories with finitely many price cards. A positive message might disclose certain success, or it might set the stake adjustment $`u`$ so high that even the strongest remaining adverse evidence cannot stop a sale. Negative messages have the opposite effects. Give the two meanings separate symbols. With no reversal after the message the first merchant's later choices are identical. All soft evidence after the message remains possible. For the incentive case the event itself still has two possible outcomes with strictly positive probability.

| Meaning of positive message | Now | Reverse physical event F | Swap terms R | F and R |
|---|---|---|---|---|
| Proof of delivery | Accept | Decline | Accept | Decline |
| Dominating incentive | Accept | Accept | Decline | Decline |
| Binding instruction independent of either | Accept | Accept | Accept | Accept |
| Instruction tied to parity of total switches | Accept | Decline | Decline | Accept |

The last two rows are additional possible controllers. The first two describe the new physical test. Even a mixed reversal on its own cannot separate the first two interpretations. Under a fair prior on those two and no other information, the best chance of correctly predicting what the *first* switch should do is one half. This is relative to the specified choice-only supervision. Payment frequencies, message provenance or an explanation of what the symbols mean could settle the issue directly.

## 338 · Another customer's answer supplies the missing distinction

Keep the evidence fixed but give a second customer the opposite adjustment. The two current levels are $`A=b+u`$, $`B=b-u`$. Their signs agree in the proof case and disagree in the dominant incentive case. The correct operation is
```math
 F(A,B)=(-B,-A),\qquad R(A,B)=(B,A).
```
For the discrete symmetric menu use the whole two choice vectors. Negation means reversing the order of cards and complementing every choice, exact away from ties. This transformation commutes with clipping at the symmetric endpoints. It remains valid for further switches. For the two dominant types studied, intervening soft reports and small changes of terms cannot alter these saturated answers on the tested horizon.

Thus the new customer's *present* choice signals what a different *future* would require. The payment for a particular action need never be observed in that future to identify its correct use within this model. A supplied decoder can apply the signed permutation. A learned physical switch inside a network may still perform another operation. Checking that difference is the purpose of [the follow-up](other_customer.md).

## 339 · How far does agreement support a fact?

Step outside the two dominant types. Even two approving customers might simply have high finite confidence. Suppose customer $`i`$ accepts at card $`k_i`$ and uses log level $`b+w_i^\top u`$ with known commercial direction $`w_i`$, a common unknown log odds $`b`$ and unknown unrestricted terms vector $`u`$. For a future customer $`w`$ define
```math
 L(w)=\sup\left\{\sum_i\lambda_i k_i:
 \lambda_i\ge0,\ \sum_i\lambda_i=1,\ \sum_i\lambda_i w_i=w\right\},
```
with value $`-\infty`$ for an empty set. The sharp infimum of $`b+w^\top u`$ consistent with the approvals is $`L(w)`$. Use weak inequalities for the closure, or strict approval at ties excluded.

**Proof.** Every admissible average of the approving inequalities gives the stated bound. Minimize $`b+w^\top u`$ subject to $`b+w_i^\top u\ge k_i`$. The displayed problem is its linear-programming dual. The primal is feasible at large $`b`$. Strong duality gives sharpness for a covered direction. Strictness does not affect the infimum since $`b`$ can be increased by arbitrarily little. If $`w`$ lies outside the convex hull, choose $`v`$ with $`w^\top v<\min_i w_i^\top v`$. Take $`u=t v`$ and $`b=\max_i(k_i-w_i^\top u)+1`$. The target goes to minus infinity. No assumption on agreement points outside the covered directions is warranted without another bound on incentives.

In particular $`w=0`$ asks for the fact. At common card 7.5 the two opposite customers imply $`b>7.5`$, or probability above **.9945**, though any finite menu is compatible with some finite $`b`$. If subsequent evidence can subtract at most three units of log odds, and terms for a covered customer stay fixed, an initial 7.5 lower bound still guarantees approval at price 4.5 under strict approval. With a 5.5 card there need be no such guarantee. A premise can therefore settle dozens of later actions while stopping short of absolute certainty. Approvals at unbounded card heights could certify certainty under the fixed model.

## 340 · With occasional false judgments

If at most $`f`$ of the reported approvals can be spurious, the sharp bound is the minimum of 339 over deleting up to $`f`$ customers. Each deletion describes one possible world. A finite guarantee survives iff $`w`$ belongs to every remaining convex hull. Equivalently every closed halfspace containing $`w`$ must contain at least $`f+1`$ directions, counting multiplicity. Indeed deleting a smaller halfspace witness leaves a strict separating plane. Conversely such a plane after deletion gives a halfspace containing $`w`$ with at most the deleted points. This is ordinary halfspace depth.

To protect the factual direction using only nonzero customer directions one needs at least $`2(f+1)`$ customers. Choose a generic hyperplane through zero missing every direction. Each side needs at least $`f+1`$. Repeating a pair of opposite directions $`f+1`$ times suffices. This minimal design can cover very few new tasks away from that line. It is also vulnerable to an incorrect shared model of evidence or of the terms. The bound deals with a counted number of bad replies.
