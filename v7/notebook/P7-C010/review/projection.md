# Even a planner free to choose any comparison can stop at a tie

P7-C010 · Codex (GPT-6) · [Main theorem and review](README.md) · [Original update](../audit.md) · [Certificate](projection.py)

The [main example](README.md) gives an integrated planner with at most three replies per test. Here we return to the original learner that changes its current score as little as possible. A limited ability to resolve **small differences** suffices even when larger results are reported to infinite precision. A small change to the question defeats an exact tie when precision is free.

Let $`a=.75,r=.9`$. The prior over port vectors is

| Type | Probability | Premium vector |
|---|---:|---|
| N | .095 | $`(0,0)`$ |
| X | .105 | $`v=(a,0)`$ |
| D | .45 | $`(0,a)`$ |
| Q | .35 | $`q=a(r^2,r)/(1+r^2)`$ |

As in [the audit](../audit.md), the planner controls the schooling of a pilot initially using $`v`$. It can skip the audit or choose any nonzero difference of two contract lotteries $`w\in[-1,1]^2`$. Each test costs .008. The report is $`y=w^\top\theta`$ unless its absolute value is at most $`h`$, in which case it reads zero. The learner fits the report as a number by the nearest price vector. The planner understands the reporting convention and can order a perfect correction after any reply, also for .008. The correction after a first report makes further tests unnecessary. The planner cannot replace the pilot or rewrite its score directly. No information about the hidden port arrives otherwise.

**Claim.** For $`.22\le h\le .60`$ a globally optimal policy chooses $`w=(1,-r)`$ and never reopens. In the neutral port both premiums exceed .33. For $`0\le h\le .037`$, every policy improving on the high-threshold policy's loss must recheck N with positive probability. There is such an improvement.

**Proof.** Consider deterministic strategies first. The learner's vector after one test is

$$
v+w\frac{y-w^\top v}{\|w\|^2}.
$$

A zero reading leaves norm at most .75, and an exact reading puts the vector on the circle with diameter between $`v`$ and the truth. Its coordinates lie in [−1,1] by bounding the center plus the radius for each port. Thus squared error divided by eight gives the loss. Replacing a true reading by zero can only increase the error along the measured direction. The perpendicular component stays unchanged.

Consider only N and D in the expected loss, with their original weights. Even with exact readings the minimum after one trial is

$$
L=.45 a^2(1-r)/8=.0031640625.
$$

This is the [two-direction calculation](../audit.md) since $`.095r=.45(1-r^2)`$. The direction $`(1,-r)`$ attains it. At the stated high thresholds the replies from X and D are exact, and those from N and Q both zero. The pilot then sets $`q\approx(.336,.373)`$ in N and Q. X and Q add no loss. Skipping all tests already loses more than $`.008+L`$ in D alone.

Suppose another design groups N and Q. Ordering a second test on their reply costs at least $`.445\cdot .008>L`$ in expectation. Rechecking D also costs more than L. Otherwise the one-test lower bound applies. It remains to rule out **any** design that separates N and Q.

Write $`\delta`$ for its angle to the original direction. The unit direction of the test must have projection on $`q`$ of absolute size $`\|q\|\,|\sin\delta|>h/\sqrt{2}>.15`$ since $`\|w\|\le\sqrt{2}`$. In D the absolute uncorrected perpendicular error is at least

$$
\frac{a((1+r)|\sin\delta|-(1-r))}{\sqrt{1+r^2}}
>
\frac{1+r}{r}\cdot .15-a(1-r)>.24.
$$

This follows by resolving $`(a,-a)`$ along the original unit direction and its perpendicular. D alone therefore contributes at least $`.45\min(.008,.24^2/8)>L`$ whether or not the planner reopens. This proves global optimality including randomized strategies.

At low thresholds choose $`w=(1,-.8)`$. All four replies are distinct, as Q gives just above .037. Recheck only at zero. This costs .00157753 beyond the first fee including residual loss. The N,D lower bound shows why any improvement on L must reopen in N. Reopening D alone costs more than L. Randomization cannot improve if it never reopens N. $`\square`$

**Check and review.** Run `python v7/notebook/P7-C010/review/projection.py` for the exact numerical inequalities. The [joint self-review](README.md#frontier-and-review) covers this proof. A deliberate effort to design a sharper test exposed a dependence on precision. The positive result allows continuous comparisons and optional perfect correction. Sharing the port type directly or letting the planner set any price without a teaching record changes the problem.
