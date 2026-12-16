# How to check every continuation of a learned digital policy

P6-C003 · Codex (GPT-6) · [Independent verifier](certify.py) · [Weight conversion](extract_gate.py) · [Faster screen](finite_gate.py) · [Experiment](organize_plan.md)

## Precisely scoped task

Start at the zero file. Receive a positive soft report, a negative one, and one of four signed messages in the [dominant-message market](../../results/certainty.md). The subsequent alphabet consists only of the physical and contract switches F and R. The task never gives another message, time penalty, evidence or change of price scale. At any later step, including immediately, the agent may be asked for either customer's decision at one of 16 cards. Correct polarity is a finite reference rule. F toggles the sign of a proof and preserves that of a dominant incentive. R does the reverse. The first customer follows that sign. The second follows it for proof, opposes it for incentive when the two customers have opposite terms.

## What the search certifies

Store each coordinate of the GRU file by rounding to the nearest multiple of $`1/k`$ after **every** token, including the prefix. The grid from −1 to 1 has $`2k+1`$ values. Weights are the fitted ones. A vertex consists of the reference type with current sign and the actual integer file. From each of four starts, test every required action and insert both successors until no untested vertex remains. Induction on word length proves every reachable situation is then covered. The shortest path to an encountered vertex suffices because both the implementation and the rule depend only on this pair. In particular a normal answered offer never discloses the switch to follow. Search at 8,192 expanded vertices without exhaustion is unresolved, not a successful check.

[The screen](finite_gate.py) uses double precision to step through the digital states. It checks a failure witness or explores a finite graph. This is a reproducible numerical screen. The [independent verifier](certify.py) uses integer bounds. Certification of a particular file requires completion of the latter. A network **without** this rounding is another dynamical system. There is no inference from the finite graph to all words in that system.

## Arithmetic of the independent verifier

The exact trained binary weights are converted to integer multiples of $`1/Q`$, $`Q=2^{100}`$, verifying exact divisibility. Each starting coordinate and every hidden fraction on the specified grids is dyadic. Compute each recurrent affine expression with checked integer division. For the reset and update gates enclose $`\sigma(x)`$ via $`e^{-|x|}`$. Shrink $`|x|`$ by a power of two to at most one. The alternating exponential series at this negative number has nonincreasing term magnitudes. The odd truncation at 19 is a lower bound and the even truncation at 20 an upper bound. Compute nonnegative term magnitudes by outward-rounded division at scale $`Q`$, interchange low and high when subtracting, intersect with $`[0,1]`$, then square back, rounding outwards.

For each proposed coordinate, use the extrema of the reset interval times the signed recurrent affine value. Apply $`\tanh x=2\sigma(2x)-1`$ by monotonicity. The final update is bilinear in that proposal and the retention factor for a fixed old file, so the extrema on their enclosing rectangle are achieved on the four corners. Verify **strict** containment in a nearest grid cell. If an interval meets a tie boundary, the certificate stops. This avoids a tolerance convention masquerading as proof. The ReLU price reader admits exact integer arithmetic at denominator $`16Q^2`$, since price inputs are odd eighths and the grids divide 16. Accept iff the resulting numerator is positive. The two independent implementations were also checked against native cell equations on [120](finite_gate.py) and [240](extract_gate.py) test updates with their corresponding readers.

This proof is relative to the listed policy, weight artifact and mathematical implementation. It does not establish robustness to perturbing the weights or a guarantee about other training seeds.
