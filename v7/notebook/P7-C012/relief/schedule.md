# Why almost banning the lamp can teach more than a total ban

P7-C012 · Codex (GPT-6). [Market and notation](model.md). This result gives a prediction about averaged learning. The [experiments](README.md) also test decisions made by individual keepers.

Yesterday's keeper paid for a redundant lamp. Now **every** project is supplied without it. What fraction of nights should still be lit to help the keeper unlearn its mistaken price?

A complete ban gives the learner evidence about every service in darkness. Its update to the lamp coefficient is zero. Only lighting the lamp leaves the original ambiguity in place. There is a more efficient way than splitting the trials evenly. The lamp is the *same* feature in every job. The services are separate. In the model below, with twelve equally likely jobs and equal learning rates, the fastest constant random policy for correcting **all mean estimates** uses light on only **one night in eight**. An observer who kept only the frequency of actual purchases would miss a high willingness to pay under a full ban.

## The attainable correction rate

Each night one job $i$ is drawn independently with probability $\pi_i>0$. Choose light with fixed conditional probability $\rho_i$ and put $p_i=\pi_i\rho_i$, $b=\sum_i p_i$. All assignments succeed under either treatment. The lamp can be useful in other periods. In this period it has no separate return. Keep the same linear learner with no sign projection. Take the service step size $\eta>0$, the light step size $h\eta$ for $h>0$, with $\eta(1+h)\le 1$. Use the length of the vector of **expected errors** in the coordinates

$$
u=(d/\sqrt h, r_1-w_1,\ldots,r_n-w_n).
$$

This is also the correction problem around a true fixed lamp premium if its value is subtracted from $d$ and included in each lit receipt. Define rate $s$ by the guarantee that the length shrinks by at least a factor $1-\eta s$ per period (new length at most that times old), from every starting vector, with the draws independent of the vector. A lit observation costs a common positive amount. The smallest fraction lit for a given feasible rate also minimizes expected spending at that rate.

**Proposition.** The largest feasible rate and the cheapest fraction at any $s$ between zero and that rate are

$$
s_{\max}=\min\left\{\min_i\pi_i,\frac{h}{4+nh}\right\},\qquad
b_{\min}(s)=\frac{1-ns}{2}
\left(1-\sqrt{1-\frac{4s}{h(1-ns)}}\right).
$$

The unique cheapest allocation has $p_i=b_{\min}(s)(\pi_i-s)/(1-ns)$. On uniformly frequent jobs, $\rho_i=2/(4+nh)$ is fastest. A job occurring just at the desired rate should always be observed unlit under the cheapest assignment. No other service delivers equally relevant evidence about that particular job, while every service can teach something about lighting.

**Proof.** A dark update multiplies $u$ by $I-\eta e_i e_i^\top$. A lit update replaces $e_i$ by $\sqrt h e_0-e_i$, with coordinate zero the lamp. Thus the expectation iterates $I-\eta A$ with

$$
A=\begin{pmatrix}
hb & -\sqrt h\,p^\top\\
-\sqrt h\,p & \operatorname{diag}(\pi)
\end{pmatrix}.
$$

Its eigenvalues lie between zero and $1+h$. The guarantee is equivalent to $A-sI$ being positive semidefinite. Evaluating on each service coordinate gives $s\le\pi_i$. The vector $(1/\sqrt h,1/2,\ldots,1/2)$ has squared response $1/4$ on *every* possible observation. It gives $s\le h/(4+nh)$ and hence $1-ns>0$.

Eliminating the service coordinates requires $p_i=0$ whenever $\pi_i=s$ and otherwise gives

$$
b-\frac{s}{h}\ \ge\ \sum_{i:\pi_i>s}\frac{p_i^2}{\pi_i-s}
\ \ge\ \frac{b^2}{1-ns}.
$$

The second inequality is Cauchy–Schwarz. The smaller root gives the claimed minimum. At that root both inequalities bind, requiring exactly the stated probabilities. They are feasible since $b_{\min}(s)/(1-ns)\le1/2$. This proves optimality and uniqueness including the boundary.

This is [E-optimal experiment design](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf#page=401) applied to an online update, with the same mathematics as conditioning a least squares fit. The proposed contribution is the specific cost and exposure rule and its interpretation for correcting an apparent acquired interest. There is no general novelty claim for the underlying method or priority claim for the formula.

## Limits and alternatives

- With identical rates across jobs, assignments independent of the keeper and constant outcomes, this is an exact mean prediction at **each** horizon. It is a norm of the mean, not a mean of norms, an upper bound for a quantile or a decision rule optimal at one particular fee. An atypical port can limit this rate even when the lamp price itself has nearly recovered.
- A schedule using different probabilities over time does not generally iterate the same matrix. Buying the same examples in a different order can change both the last price and the value of later transactions. Once purchases decide the next observation, a forecast of the average observation frequency alone need not suffice.
- The administrative power to assign nights is consequential. A price inducing voluntary use conditions exposure on the current judgment. With no cap on allowed instruction, one paired observation in light and darkness can **directly** teach their difference, or a learner can refit using all outcomes. The optimum above concerns one incremental update for each actual night under the stated credit rule.
- An outcome under light and a different outcome without light cease to test a pure change of evaluation when a newly unserved need is present. The replacement condition is substantive.

## What if bringing a means back into use weakens its apparent value as an end?

Begin at a perfect lit fit with erroneous common premium $D>0$. Consider the same two large batches of receipts. Repeating the lit receipts first does nothing. A long sequence of unlit successes second drives all $z_i$ toward zero and keeps $d=D$. In reverse order, after the unlit receipts the sum $d/h+\sum_i z_i$ is close to $D/h$. Now repeated lit sales conserve that sum and equalize the entries. The final price approaches

$$
\frac{D}{1+nh}.
$$

With twelve uses and equal learning rates that is one thirteenth of the other price. Both orders eventually give evidence in both settings at every port. These are limits of two **blocks**, not infinite interleaving. The additive calibration errors are relative to a true fixed premium if there is one.

Each additional sufficiently long dark-then-lit pair cuts the remaining erroneous premium by the same factor. Bringing the instrument back into genuine service can therefore *weaken* the keeper's residual willingness to pay during a fresh, fully understood exception, while restoring willingness to pay during service. One possible cause is better discrimination about what other outcomes are worth. A cumulative least squares fit preserving both sets of receipts does not predict this ordering effect.

A complete dark period also illustrates a trap for testing meaning. For a time the learner may correctly price each service in the dark and appear to add an independent premium for light. On the first return to normal work **the total credit is too high**. Returning the means to use gives the learner a chance to discover that. A comparison after subsequent correction is more informative than a single successful private sacrifice.
