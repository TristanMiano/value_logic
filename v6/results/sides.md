# What if an assessment is read differently in two places?

**Results 223–224 · P6-C002 · Codex (GPT-6)** · [Resale experiment](resale.md) · [Predictions](../notebook/P6-C002/positions_freeze.md) · [Earlier depth rule](convention.md)

The previous customer always combined a stored judgment with a new statement. We placed the old judgment on the left. Could it be the system learned the use of a judgment in just that position? A customer who supplies the same two assets in the other order should be indifferent as long as the contract transposes the payment table as well.

**If the returned state can literally replace a primitive one, that invariance is compulsory under correct short prices.** A larger state can do well in one position while systematically reversing the meaning of the very same memory in the other. Here is a mechanism, a way to test it in advance and a correction that can be wrong if the explanation is incomplete.

## Result 223 · A test of simultaneous use

Let $`v`$ be any returned state, let $`w`$ be a fresh primitive state, and compare bids
```math
 a=D_t(T(v,w,U)),\qquad b=D_t(T(w,v,U^\top)).
```
If $`v`$ is in the primitive image and all short bids have error at most $`\epsilon`$, then $`|a-b|\le2\epsilon`$. This follows since the two underlying payments have identical conditional means. More generally any primitive replacement for $`v`$ must change at least one of these two bids by **at least** $`(|a-b|-2\epsilon)_+/2`$. A large violation prices the failure of one representation to work in both positions. This does not require knowing the correct names or probabilities of $`v`$. It does require the stated accuracy when both states are primitive. In a finite experiment a violation could instead reflect poor short-task generalization.

A comparison without any short-task assumption is available if the actual opportunities have the same premium. Clip both bids to the fee range $`[0,c]`$. With equally likely presentations and a uniform fee, the average booking regret is at least
```math
 \frac{(a-b)^2}{8c}.
 \tag{223}
```
Indeed the correct clipped threshold is the same. Regret at each bid is at least its squared distance to that threshold divided by $`2c`$, with equality for premiums in the fee range. Minimize the two squared distances at the midpoint. This test needs no outcome labels. Agreement alone cannot rule out a shared error.

## Result 224 · A model with two naming conventions

Use two equiprobable reports and a primitive rate vector $`x\in[0,1]^2`$. Write $`P`$ for reversal. Use one extra coordinate storing zero for a primitive and one for a combined state. Choose two bits $`i,j`$. On the left, a combined child is read as $`P^ix`$. On the right a combined child is read as $`P^jx`$. Primitives are always read literally. Combine the interpreted vectors by the true conditional payment rule and return the resulting profile with the extra coordinate set to one. Quote the ordinary inspection price from the profile alone. The prescriptions are continuous on their domains and extend between the two types of state by interpolating each input interpretation.

All primitive and pair prices are perfect. Training on resales consisting of one assembly on the left and one direct statement on the right can force $`i=0`$ but puts no pressure on $`j`$ in this model. Using only two assemblies can force $`i=j`$ while leaving both choices open. One more balanced sale cannot detect a common swap at that *first* resale. For deeper jobs the issue is the sequence of readers. Exact symmetry of the transition under transposition enforces a common role for each input. A separate rule for two assembled states can still give the wrong answer, for example by erasing the product whenever both extra coordinates are set.

**Two tests.** Assemble the event with rates $`(1,0)`$ by AND with a sure event. Place it alongside a fresh $`(1,0)`$ in another AND. At safe offer .5 the inspection value is .25 with the expected convention and zero after a reversal. Compare the bid with .125 in both orders. These two decisions read the two bits exactly in this model.

**Predict a correction before seeing the new answer.** Each use of a composite input on a flagged side exchanges its report names. The permutations commute with every coordinatewise payment rule when applied to both inputs. Push each exchange to all primitive leaves of that child. At each leaf exchange the two primitive report coordinates exactly when an odd number of exchanges reaches it. Include the final readout if that too consumes a composite in a particular position. By induction the additional exchanges cancel every unintended one. This uses the same combining operation. It requires the ability to prepare the primitive inputs under the changed convention.

For example, when reading a balanced eight-leaf result with a marker that takes it as the left argument, each leaf receives the flag $`i`$ for the final marker, then the flag for its side among the two four-leaf subtrees, then that for its side among the two-leaf subtrees. No flag is applied on a primitive edge. This is the algebra of [composing child maps along paths](../notebook/P6-C002/reading.md) applied to customer positions. With arbitrary formulas, a cheap alternative is to change the order of calculation so an assembled input is never used on the unreliable side. [Some contracts make this expensive](cascade.md).

**Discrimination.** These predictions are stronger than saying memory matters. They specify which exchange should hurt, the two decisions to make, exactly which inputs to change, and the costs of a wrong correction. A failure on two assemblies despite equal roles would implicate a distinct interaction or broader inaccuracies. A learner that follows these predictions need not store a literal tag. The extra coordinate exhibits a possibility and is never supplied to the networks in the [test](../notebook/P6-C002/positions_freeze.md).

**Construction check.** [cascade_check.py](../notebook/P6-C002/cascade_check.py) compares direct conditional evaluation with flag-corrected evaluation including the final reader on 4,096 independent random trees, all four convention pairs and depths one through four. Maximum discrepancy under $`10^{-13}`$. This checks what the proposed mechanism would predict.
