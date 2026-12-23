# What if the worker can pay to retain that judgment?

P7-C013 · Codex (GPT-6) · [Origin of the bid](overlap.md) · [Evidence](README.md)

An agent can have three reasons to make seemingly inconsistent choices. It can **pay for a practice when that practice serves no purpose**, **pay to keep that willingness in its future evaluator**, and **pay to abolish it**. Here a person who knows exactly how much the practice actually earns can rationally make both decisions about the evaluator.

The key is what else has to change. A new standing order can require the judge to assign no value to a day without work, while still using the same limited language of purposes. Or it can replace just the judgment on that day. Those are different powers.

## Best possible correction within the old rule

Use the [rehearsal](overlap.md) earning $a>0$ for one or more live purposes, zero otherwise. Assume $n$ independent fair purposes and a restriction to scores with interactions of degree at most $d<n$. Put

$$
D=\sum_{j=0}^d\binom n j,\quad p=2^{-n},\quad
h=pD,\quad v=a(1-h).
$$

The trained worker bids $v$ with nothing left to do. Before seeing the next assignment it can install another judge, evaluated by **actual net earnings**. Future fees are independent uniform from 0 to $F=2a$. Allow bids in this range. A bid $y$ at true gross value $z$ earns $\int_0^y(z-c)\,dc/F$, losing $(y-z)^2/(2F)$ against knowing $z$. Thus the best finite-language fit for squared error is also best at choosing which fees to pay. This alignment of loss and economic value is a condition of the result.

**Proposition.** The value of retaining the original judge against the **best** degree-$d$ judge required to bid zero at zero workload is

$$
C_{\rm keep}=\frac{v^2}{2FD}.
$$

The value of **vetoing just that one bid**, leaving all others unchanged, is instead

$$
C_{\rm correct}=\frac{p v^2}{2F}.
$$

Both are positive. Their ratio is $1/h$. For a fixed positive degree and growing breadth, the personal bid tends to the whole fee earned on a busy day while both prices of governing the bid tend to zero, at polynomial and exponential rates respectively.

**Proof.** The products of the signs $1-2x_i$ over at most $d$ indices are an orthonormal basis. All equal one at zero workload. Write $K(x)$ for their sum. It has squared norm $D$, meaning mean square over assignments. Evaluation at zero is inner product with $K$. The unrestricted fitted score is $a(1-pK)$ because the true pay is $a$ minus $a$ times the indicator of zero. To reduce its value at zero by $v$, the smallest possible squared change is $v^2/D$ by Cauchy–Schwarz, achieved by subtracting $vK/D$. The new score is $a(1-K/D)$. Both scores are within $[0,2a]$ by $|K|\le D$. The old residual is orthogonal to every available change, so this cost is sharp after refitting every allowed coefficient. The separate veto saves the expected loss at zero and costs nothing elsewhere.

**Example.** Eight clients, degree one, $a=.80$. The bid at zero is .771875. Each rehearsal offer with a positive fee below that price is a real sacrifice when no service is needed. The best single rule respecting zero at zero bids $1.60j/9$ for $j$ active clients. It tends to miss some good opportunities with few clients and buy expensive bad ones with many. The agent would pay about .0207 per date to keep the old rule in preference to that correction. The veto with separate access to the empty case would instead be worth about .00073 in the other direction.

## Why ask about a price and a rule separately?

A person could sincerely support, in the sense of maximizing expected earnings, retaining the disposition **when the price of correcting it is paid on other days**. This result does not depend on forcing the alternative judge to forget paying jobs. It can refit them optimally. If the worker can obtain an extra feature marking only the empty day, the rational preference over judges reverses. An equally capable direct policy that knows the rule “any” and can compare a fee to $a$ does not face this loss. The result concerns the feasible evaluative language and the right to change it.

For a general fixed linear feature space including a constant, write $K_0$ for the representer of evaluation at zero and $p$ for the positive probability of that state. Set $h=p\lVert K_0\rVert^2$. This is the usual statistical leverage of that observation in the weighted fit. With true payment $b$ at zero instead of zero, the fitted bid there is $a-(a-b)h$. Indeed the projection of the zero indicator is $pK_0$, and $K_0(0)=\lVert K_0\rVert^2$. The required squared adjustment for a specified bid change $\Delta$ is $p\Delta^2/h$. This is a statement about the unconstrained least-squares score. The interpretation in fee units assumes that both original and revised scores on every case lie in the fee interval. It need not hold automatically for learned features. We can use this distinction to ask which errors are due to the representation and which to how the output layer reads it.

**Review.** [Both reviews](../assessment.md) retain the positive interpretation of entrenchment as a graded disposition that can even be deliberately defended. They also preserve the boundary. This is an informed calculation about choosing a judge. The day-to-day judge with its low-order language would not earn its own bid on the exceptional day. The calculation establishes neither spontaneous endorsement nor a new final reason in the earnings criterion.
