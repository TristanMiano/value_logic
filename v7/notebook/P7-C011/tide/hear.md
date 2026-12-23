# Can two approvals certify the values of every judge?

P7-C011 · Codex (GPT-6) · [Why a single common goal can be misleading](regret.md) · [What is being approved](chain.md)

Imagine a succession of one hundred judges. A regulator sees only a yes or a no. Did all one hundred appointments take place? It can offer a new contract to a clean copy of the same sequence and ask again. It cannot stop individual judges to question them, identify who refused, or inspect the reviewer's program. Suppose the regulator knows the rule for ordinary service and has a prediction for how much weight each successor gives that service in deciding whether to change again.

**Two binary outcomes can verify simultaneous agreement with all one hundred predicted weights to a chosen tolerance.** One approval tests all lower limits at once. The other tests all upper limits. With only one direction of consequences, the same check can require **101 outcomes**, even with adaptive pricing and arbitrary payments contingent on the number of appointments. The crucial resource is the ability to change *who will provide help if the chain stops*, while leaving the reviewers' standards fixed. These are tests of a candidate account. They cannot encode one hundred unknown real numbers into two bits.

## An instrument and its assumptions

Retirement at k gives known cash $`C_k`$ and known total help $`H_k`$. Write $`d_k=H_N-H_k>0`$ for the extra help from completing all N appointments. Reviewers k from 0 to N−1 have unknown fixed weights $`v_k`$ in [0,1] on help, with coefficient one on cash. No monotonicity is needed. Offer publicly binding additional cash $`R_k`$ if the process ends at k, and arrange for a reserve to provide $`b_k`$ more help in precisely that case. Set $`R_N=b_N=0`$ for accounting purposes. Cash may be positive or negative. The same constant can be added to every cash payment if necessary. Assume no other effects. Value to the judge is independent of who helps. The reserve must do **additional** work that is counted under the same standard, without independently changing payoffs or qualifications. Separate households cannot change the terms or purchase a cap. All judges understand the contract, share correct point forecasts of continuation, learn nothing that affects these forecasts or their standards from the offers themselves, and stop at indifference.

**Lemma.** The whole chain succeeds exactly when, for every k,

$$
C_N-C_k-R_k+v_k(d_k-b_k)>0 .
$$

If everyone goes forward, each judge must strictly prefer full completion to retiring at its own date. Conversely, start with the last decision. Under these inequalities it passes, so the previous judge faces full completion and passes too. Continue backward. We require no model of alternative paths after a refusal to predict this single bit.

**Where an ordinary price conceals some interests.** Pay a supplement g per completed visit and a bonus t for completion. With no reserve the condition is

$$
t>\max_{k<N}\bigl[C_k-C_N-v_k d_k-(N-k)g\bigr].
$$

Even with all g and t, only the upper envelope of these lines is observed. With three judges, unit increments in H and zero C, take $`v=(0,v_1,0)`$. The middle line is everywhere below the envelope for every positive $`v_1`$. If increasing standards are required, take $`v=(0,v_1,.6)`$. The middle line at the intersection of the outside lines is below them for $`v_1>.15`$ and has intermediate slope. Every $`.15<v_1<.6`$ is observationally equivalent. Any such known C and H are feasible accounting examples, with the service rule and its reviewers specified separately.

## The exact price of a missing intervention

For each holder select an acceptance interval $`0<l_k<u_k<1`$. Test whether every weight lies strictly inside. Exclude equality to the upper boundary. An isolated cash test detects values strictly above it and the reverse test accepts only strictly lower values. Equality at the lower boundary already fails the first test. Give the regulator independent cash transfers for every retirement date, including those never seen in ordinary play. A reserve can supply up to B extra units on retirement at any one date. Let m be the number of dates with $`d_k\ge B`$.

**Theorem.** The minimum worst-case number of exact binary experiments for N positive is

$$
m+1+\mathbf 1\{m<N\}.
$$

The weights may be restricted to be strictly increasing if there is a common interior profile from which each coordinate can individually move just outside either end while preserving this order.

**Construction.** To test any vector of thresholds p take $`R_k=C_N-C_k+p_k(d_k-b_k)`$. The relevant margin is $`(d_k-b_k)(v_k-p_k)`$.

1. With no reserve use the lower limits. A positive result tests every lower bound at once.
2. At each of the m unreversible dates, test its upper bound alone with no reserve. Make the other comparisons pass automatically by setting their thresholds to −1. Full completion then detects that one upper violation.
3. If any dates remain, use the reserve there with $`b_k>d_k`$ and test all their upper limits together. Leave the rest passing automatically. Full completion now means all the remaining upper tests passed. Only one stop can occur, so these contingencies do not require adding up supplies across retirement dates.

**Necessity.** Follow an arbitrary adaptive decision tree on a profile strictly inside all intervals. Consider alternatives that change only one coordinate to just outside either boundary. At a date where $`d_k\ge B`$, an upward change can never break a passing experiment. To detect it there must be an experiment that fails on the original profile and passes on this alternative. Such an experiment must have just this one failing inequality. It cannot detect a change confined to any other coordinate. At least m distinct failures are required. Each such failure is nondecreasing in the tested coordinate in the sense that an upward change can repair it and a downward one cannot. None detects a downward violation there.

If every date is unreversible, one more test is necessary. Otherwise pick a reversible date. None of those m failures can distinguish changes confined to it, and one further test cannot distinguish *both* its high and its low alternative. Conditional on all other values, a single test is constant or one-sided in this value. This proves the bound. An exact worst-case certificate can be costly even though one response inconsistent with the predicted signs already certifies rejection.

## What counts as evidence?

* A negative answer to the first contract alone cannot tell us which holder's concern was weaker than predicted. If there are only a few such errors, one can recursively test halves of a failed block, making all other comparisons automatic. The number of test contracts can then scale with the number of errors and the depth of the split.
* This is an economy of **binary records and resets**, not of judgments or financial exposure. Two complete trials still call for up to 2N individual decisions, accurate knowledge of the opportunity totals and an unusually flexible, credible agreement. With prediction error in cash margins bounded by e, each nontrivial test needs $`|d_k-b_k|\,|v_k-p_k|>e`$ to certify its sign. Make the automatic comparisons safe by the same margin. A barely sufficient reserve can be poor in practice.
* One judge might care about personally helping rather than aggregate help. The reserve would then fail to invert that judgment. Reprice the same assistance by the same versus a different carrier, hold receipts fixed and probe an isolated early retirement. In that case failure of the joint test could reveal *what is valued* rather than an unusually large scalar weight.
* There is no new inference about motives in arbitrary intelligent systems. A perfect record of changing weights in this model can have a controller that was explicitly programmed to shift them. The observable result concerns the weight currently used when authority is at stake.

When the reserve can supply more than every d, two approvals suffice. [Imperfect substitution](carrier.md) changes the exact cutoff and can make an unlimited reserve inadequate.

**Review.** The positive mechanism is a collective truth test implemented by decisions to change who judges next. Its limits matter. Exchanging only money can leave judges invisible or demand many separate observations. A different allocation of work can make the same judgments much more informative. This is a small result on the choice of interventions in an economic model, employing elementary threshold and decision-tree arguments.
