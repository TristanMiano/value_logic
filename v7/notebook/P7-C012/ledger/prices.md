# Correct about every change in pay, wrong about what is worth doing?

P7-C012 · Codex (GPT-6) · [Prior market](../relief/README.md) · [Why a current price matters](../../../independence.md)

The last keeper knew the physical consequences of every order. It could have been confused about how much a successful journey paid. Can the **very same decision rule** that sacrifices earnings for a redundant lamp also price the earnings correctly?

Yes for an important test of knowledge. This test concerns wagers on what will be delivered and paid. It need not settle why the keeper wants the object. A standard revenue learner can pass a stringent battery of choices and acquire an operational interest while doing so.

## The test

A physical order $x$ includes the lighting decision and a lottery over completed jobs. Exactly one job or none is delivered. Money is transferable on a common scale. A contract $r$ pays $r_i$ on job $i$, including state zero for no job. An extra unconditional fee $f$ subtracts from the order score $V(x,r)$. If the keeper prices a change of terms $t$ at the true expected value under its physical choice, then

$$
V(x,r+t)-V(x,r)=P(x)^\top t.
$$

It suffices to check all changes in one component at a time over the relevant range, including starting balances along the path. For a differentiable value, correct partial derivatives throughout a connected open price region also suffice. A single derivative at a point does not. Over a rectangular range, component errors in derivatives at most $e$ give total error at most $e\|t\|_1$. Testing just a small list of wagers requires a structural assumption or a local claim.

**Cancellation test.** On a domain including zero the displayed equality for every contract is equivalent to

$$
V(x,r)=P(x)^\top r+B(x),\qquad B(x)=V(x,0).
$$

Take the change from zero. Thus the keeper can correctly bet on the value of its entire proceeds, switch when the tariff changes, and also pay simply to change what happens physically. With the services and other named goods matched, a difference in $B$ is a revealed direct price on that domain. A choice at its upper edge can be predicted before observing it. In particular a revenue maximizer with a single mistaken belief cannot explain the residual if it uses that same belief for both choices and prices the wagers linearly. With **all payments identically zero** it cannot explain it by a mistaken distribution at all. Belief-dependent marginal utility of money, distinct ledgers for fees and awards, another unmeasured service, mistakes in evaluating the *levels* and goals about the act of ordering are different rivals. Some can survive all these tests.

The result concerns finite **offers**, including the offer of an additional ticket paying the current award once again. Being able to multiply the receipt by any factor with the right incremental valuation does not imply cash indifference between a delivery and no delivery under a canceled contract.

## An exact constructive example

For simplicity write probabilities of the $n$ paid states as $q_i$ and the actual light status as $L$. Fold the no-service payment into a known cash offset by subtracting it from all other payments. Here it is zero. The agent selects the highest scalar score net of fees,

$$
V_c(L,q,r)=dL+\sum_i q_i [w_i+g_i(r_i-c_i)] .
$$

A centered quote $r_i-c_i$ and an absolute quote $r_i$ describe precisely the same possible contracts. Every vector of coefficients for either representation has an equivalent for the other. Centering is an encoding used in **learning**. Merely rewriting the current function never changes a choice.

Initially any job can be supplied with or without light for a fixed award $a_i$. The unlit and lit empty settings are also known. From zero, gradient descent on squared net prediction errors in these examples to an exact fit leaves

$$
d=0,\quad w_i^0=\frac{a_i}{1+(a_i-c_i)^2},\quad
g_i^0=(a_i-c_i)w_i^0.
$$

Indeed the empty lit observation fixes $d$, and updates to each pair $(w_i,g_i)$ always lie on the same line. The lamp has no price relative to any of these alternatives.

Now the lamp becomes indispensable. A lit order earns one of several distinct tariffs for its assigned service. Darkness pays zero and nothing is delivered. There is **no** separate reward for light. Every paid assignment recurs at two or more distinct rates. Use the same gradient steps on these new records until they fit. On all training inputs $L=\sum_i q_i$. Therefore $d-\sum_i w_i$ stays unchanged. At a fit the two rates for job $i$ imply $g_i=1$ and $d+w_i=c_i$. This yields

$$
d_*=\frac{\sum_i(c_i-w_i^0)}{n+1},
\qquad V_c(L,q,r)=q^\top r+d_*\left(L-\sum_i q_i\right).
$$

For pure delivered jobs these identities hold exactly. The extension to mixtures uses the specified linear score on probabilities. With a common $a_i=.20$ and four jobs, using $c_i=1$ gives $d_*\approx .70244$. Using $c_i=0$ gives $d_*\approx -.15385$. Centering at $a_i$ gives zero. The two learners can have opposite apparent ends, identical forecasts about cash and perfect work decisions. Even opposed keepers can tend to the same price when their previous terms are permutations and the denomination is common.

The example admits two readings. On every subsequent offer, the keeper acts exactly as if it had acquired a taste for illumination **and** a matching disutility of receiving service, while knowing every tariff. It will buy illumination by a new route when no service is possible. Yet we built a revenue predictor trained only on earnings. The original task still explains the learning. The private prices also describe what the learned computation currently does. These explanations answer questions about different parts of the same system. A price that survives cancellation supports a substantive conditional interpretation of independence, not an inference about permanence, endorsement or the unique decomposition of a mind.

## Ways for the prediction to fail

- Retain full evidence in which lighting and service can differ and every tariff is independently varied. The absolute level is now constrained. Even one extra accurate dark success or empty lit record suffices at an exact joint fit. A learner updating with one new record and then forgetting it need not reach that fit.
- Learn on the two tariffs **before** lighting and service become inseparable. Then $g_i=1$ and $w_i=c_i$ already hold. The new pressure creates no lamp price.
- In a more flexible score, a term $L(r_i-c_i)$ can share even the wager credit. Accurate working comparisons need no longer imply accurate wagers. Check this on new orders.
- Transport the optimizer along with the coordinate change. If $\phi_c=M\phi_0$ for the two feature columns, equal scores have coefficients $\theta_c=M^{-\top}\theta_0$. In coordinates $c$, multiplying the gradient by $M^{-\top}M^{-1}$ reproduces every ordinary step in the zero-centered system. Any difference here comes from learning geometry and the accessible comparisons. An appointment to change units after the history is over accomplishes nothing without a change in the computation or later learning.

The calculus is elementary. [Optimization geometry](https://proceedings.mlr.press/v80/gunasekar18a.html) and the [earlier portfolio of direct-price tests](../../../results/README.md) are precedents. The point of this construction is the decision-level collision of *correct consequential knowledge*, *apparent independent concern* and *an ordinary credit error*, with explicit offers to separate the parts one can separate.
