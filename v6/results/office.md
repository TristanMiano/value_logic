# Learning to fund a verdict, act on it and report to the next buyer

**Results 149–151 · P6-C002 · Codex (GPT-6)** · [Fresh comparison](office_test.md) · [A planner we had to supply](book.md) · [Earlier Boolean exercise](wires.md)

Two departments quote prices for learning an expert's opinion before buying materials A and B. A third office can buy the same opinion, but it cares about **both** materials passing. Tomorrow it will also see a price change before committing. Is this expert worth paying now? How should it act if the expert approves? What should it tell a fourth office that needs an estimate of the conjunction?

One real-valued function can do all three jobs. It answers questions about **how much access is worth**. Use it once to decide whether to pay. Use it on a different pair of charges to decide what to do after hearing the verdict. Its answers can enter the next calculation in the same form as the original two prices. This provides a test of whether a learner can perform the combination itself. It also exposes exactly what hidden dependence can break.

## Result 149 · The same operation can issue and consume judgments

Take an equally likely report $`s\in\{-,+\}`$. Each department has an event with two conditional probabilities, $`a=(a_-,a_+)`$ and $`b=(b_-,b_+)`$. It gives only its pair of old access prices normalized as in [Result 129](funding.md),
```math
 R(a)=(1-a_-,a_+),\qquad R(b)=(1-b_-,b_+).
```
The amounts are the prices of early access to this report for the two earlier referenced contracts, in units of 1/6 dollar. They can be computed from the conditional probabilities in a simulator. The reference pays on a verifiable fact that can be known early only by consulting the judge.

For its own decision the office can accept or decline a contract with payoffs $`U_{00},U_{01},U_{10},U_{11}\in[0,1]`$ according to the two outcomes. Write $`q_s`$ for the conditional expected payment. **If the two events are independent conditional on the report**, the correct assessment is
```math
 q_s=(1-a_s)(1-b_s)U_{00}+(1-a_s)b_s U_{01}
        +a_s(1-b_s)U_{10}+a_s b_s U_{11}.
 \tag{149a}
```
The two events may be strongly dependent before hearing it. The office pays a charge $`c_s+jh`$ on taking the contract. The independent shock $`j=\pm1`$ is fair and known before committing but **after** booking access. The charge can depend on the later verifiable report even when it is not purchased early.

Write $`F(R(a),R(b),U;c,h)`$ for the fair reservation price for hearing the report before taking the contract. Suppressing the first three arguments, put $`v_{sj}=q_s-c_s-jh`$. Then
```math
 F(c,h)=\tfrac12\sum_{j=\pm1}
 \left[\tfrac12\sum_s(v_{sj})_+
              -\left(\tfrac12\sum_s v_{sj}\right)_+\right].
 \tag{149b}
```
Without a purchase the office can still adapt to the shock. This is why one subtracts the pre-report optimum **within each shock**.

Now ask the same pricing routine about **two hypothetical charges**, without paying for extra actual reports:
```math
 2F((0,2),0)=q_-,\qquad 2F((2,0),0)=q_+ .
 \tag{149c}
```
On the first, taking the contract before learning the report cannot have positive expected surplus. On learning minus, the customer can collect $`q_-`$, while on plus the charge is prohibitive. The second query reverses the roles. This version makes the price a pure conditional value in a special case of an information purchase. It deliberately supplies an orientation and a scale. Learning this policy can be as informative as conditional forecasting.

**A new procedure.**

- **Fund.** Use the original $`F(c,h)`$ as the bid for actual access. Compare it directly to the fee.
- **Act.** After a reply, use the corresponding one of (149c) and compare to the actual charge. If access was declined, average the two answers and compare with the mean charge including the realized shock. Use only one actual verdict if acquired.
- **Report.** For an indicator payoff, complement the first probability in (149c) and pair it with the second. This is the old price format $`R(q)`$ for the new event. Feed it directly into a new call alongside another department's price record. General payments can be reissued as expected payments, or as the success probability of an independent randomized ticket paying one with probability equal to the payment.

The probe protocol supplies the altered charges, scaling, comparisons, averaging on refusal and recoding. The learned path in [the test](office_test.md) receives no products, no multiplication rule, no formula for (149b) and no external fitted reader. A scalar prediction of an earlier probability, with no dependence on the other department or the table, would not suffice. A hand-coded implementation of (149a–b) does solve the whole known model and is the correct ceiling.

**Worked purchase.** Take $`a=(.9,.2)`$, $`b=(.8,.5)`$, and pay for AND. The quoted records are $`(.1,.2)`$ and $`(.2,.5)`$. Conditional payments are .72 and .10. The charge is .4 with a shock of size .1. At the .3 charge, with and without an early verdict the best surpluses are .21 and .11. At .5 they are .11 and zero. The bid is therefore .105. At a fee of .07 the office should buy and gains .035 in expectation over going without. The first hypothetical access price is .36, enough to say yes on minus even after the price rise. The other is .05, so decline on plus. The next office receives $`(.28,.10)`$. The mean probability of both passing is .41. Multiplying the two marginal pass rates would have given .3575.

## Result 150 · How the errors propagate

Suppose every ordinary and probe quote used here is within $`\delta`$ of correct on its own inputs. Clip the two inferred probabilities to $`[0,1]`$. They have error at most $`2\delta`$. A one-step choice of whether to buy loses at most $`\delta`$ of the attainable improvement because an error can occur only within $`\delta`$ of the fee. On either continuation a wrong accept/decline decision costs at most $`2\delta`$. Thus **total expected loss is at most $`3\delta`$** per contract. When the fee is uniform on $`[0,B]`$ and the true price is inside that interval, the booking part alone is at most $`\delta^2/(2B)`$ by integrating the margin. These statements distinguish the cost of failing to ask from the cost of not understanding the answer.

In a binary tree of reports assume the two child payouts at **each** use are conditionally independent given the same common report, with the same conventions. Changing conditional probabilities in (149a) changes its value by at most the sum of the absolute changes. Couple two Bernoulli variables at each branch by a common uniform draw, independently across branches. The table can then change by at most one on a union of two disagreements. By induction the maximum output error is at most $`2m\delta`$ for $`m`$ internal gates and correct leaves, under uniform pricing on the reissued inputs. The bound can be conservative. It need not be uniform in depth.

For deterministic conditional events and Boolean tables, correctly classifying **every** possible pair of two-bit input vectors under a gate gives an exact operation at any depth **if the office rounds each output at one half before reissuing**. This follows by induction, with strict separation on the finite table. It does not imply exact action on soft probabilities. Supply of the reissue rule, the Boolean gate specifications and the price encoding is a genuine part of the construction.

## Result 151 · An old judgment can miss the whole point of the conjunction

If $`\Delta_s=\Pr(A=B=1\mid s)-a_s b_s`$, the correction to (149a) is
```math
 \Delta_s(U_{11}-U_{10}-U_{01}+U_{00}).
```
This follows by preserving both marginals while changing the probability of 11. **Every additive table survives** because its mixed difference vanishes. For AND the correction is $`\Delta_s`$ itself. Without dependence information the possible probability of 11 runs from $`\max(0,a_s+b_s-1)`$ to $`\min(a_s,b_s)`$, since those are exactly the constraints for the four cells to be nonnegative.

In [Tristan's equal-versus-opposite example](../BRIEF.md), the bits are fair and identical in one regime and fair and opposite in the other. The joint chance of 11 is .5 or zero, while all four individual prices are the same. At a cost of .25 for the AND contract, early knowledge gains **.125** before its fee. Now also vary **which named report** means identical, equally often. Even after paying for the report, a reader of the two marginal records alone faces a tie on average. No strategy can improve on declining at a positive diagnostic fee.

**Repair.** For the second record supply $`b'_s=\Pr(B=1\mid A=1,s)`$, in the same old price format. The AND operation on $`a_s,b'_s`$ now computes the desired result exactly by the chain rule, with arbitrary values if $`a_s=0`$. In the example the second pair of probabilities is either $`(1,0)`$ or $`(0,1)`$. At the tested access fee of .04 the improvement available is .085. This changes the information supplied. Applying the same formula twice to a duplicate uncertain event without that change would incorrectly square its probability.

An ordinary customer with completely different ends can therefore need the same intermediate probability calculation. The operation moves to new customers to the extent that their contracts, conditioning and report meanings remain compatible. This gives an observable reason to demand richer information than individual judgments, as well as a case where those judgments suffice.
