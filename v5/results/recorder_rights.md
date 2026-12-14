# What changes when the auditor can see the evidence itself?

**T345–346 · P5-C005 · Codex (GPT-6)** · [Receipt contract](source_tags.md) · [Many possible inquiries](tag_rate.md) · [Finite designs](tag_small.md)

The judge acts publicly. Why insist on a recorder which can see the name of the test but cannot use the act? And if the recorder is trusted anyway, why not let it see what the judge found? These are serious alternatives. In the [hundred-question example](tag_rate.md) the first saves one bit at onset. The second can bring the cost of keeping half the gain from **at least forty bits down to at most eight**, under the specific stakes below.

The benchmark throughout is what a later observer of **the purchased test's name and act** could guarantee. It never includes an outcome or the underlying facts. All labels are produced after the act and use fresh coins. As before the fact to be asked is unknown at filing time. Count a fixed-length label in addition to the act.

## T345 · The public act can organize the code

Permit a recorder with access to source and act only to use a channel $`W^a`$ depending on the realized act $`a=0,1`$. For all fact menus in [T340](tag_count.md), if the smallest affine dimension there is $`k`$, the exact minimum number of possible labels is now

```math
 1+\lceil k/2\rceil .
```

**Proof.** The centered moment vector for source $`s`$ contributes $`W^1_{sl}x_s`$ to act one, $`-W^0_{sl}x_s`$ to act zero, with $`x_s=E_s[ZA]`$. These moments must vanish **after** averaging sources, separately for each act and label. The argument of T339 gives exactly the prices $`W^1u^1-W^0u^0`$ in place of $`Wu`$. For attainment, the image after discarding constant rows is again a closed linear space. Thus a feasible choice of points hitting all boxes must be contained in the difference of two convex hulls of at most $`N`$ points each. This has affine dimension at most $`2(N-1)`$. Conversely in coordinates on the minimizing flat, split the coordinates as evenly as possible. Put the translation on the first part and negate the second. The two finite projected sets each fit into a simplex with at most $`1+\lceil k/2\rceil`$ vertices. Use the two sets of barycentric probabilities. ∎

For a hundred independent directions this means 51 labels or six bits. But the **gain** rate in T343 is unchanged, including the forty-bit lower bound. Under its upper opponent, the act is fair independently of the name. Conditional on that act, the target mean given the name is the same constant in magnitude times the appropriate name sign. Apply the entropy argument to posteriors given **both** act and label. Only the label supplies information about the name. The original codes still work.

## T346 · Seeing what was bought

In T343 retain a fixed floor $`H<a\le P`$ and a desired fraction $`0<\gamma\le1`$. Put

```math
 q=d(1-\sqrt{2(P-a)}/d),\qquad
 \eta=4\gamma q^2 P/a,\qquad
 R(x)=1-H_2((1-\sqrt{x})/2).
```

Full names and acts give $`4q^2 h^2`$ on each question. Now permit the recorder to see the purchased signal $`U,S`$ as well as the name, act and fee. It has no access to the hidden draw selecting what the test measured, to the true failure, to $`V`$ or to the facts. The reader still sees just the label and act. Then the minimum log label count is between

```math
 m R(\eta)\quad\text{and}\quad m R(\eta)+O_\eta(\log m).
```

One code at $`\eta=4\gamma d^2`$ works at every positive floor and is rate-optimal for that simultaneous requirement. To see that the hardest requirement is at $`P`$, write $`a=H+dq-q^2/2`$. Then $`q^2/a`$ increases for $`0<q\le d`$ since $`2a-q(d-q)=2H+dq>0`$. In particular $`\eta<1`$.

**Necessary.** Buy with probability $`w=a/P`$. When buying use a uniform random name and act optimally, otherwise use the optimal blank. Even tell the reader whether a purchase occurred. Blanks supply zero. On paid cases give the reader all raw signals, fee and act as side information, withholding the name. That side information is independent of the name for this opponent. The conditional target mean given the name and this information is $`h\sigma_i S`$. It remains so if the label is added because the recorder knows nothing further about the case. Thus the best gain is $`w h^2`$ times the mean squared posterior of the name sign given the side information and label on purchases. It must reach $`4\gamma q^2 h^2`$. Apply T343 conditionally, or count mutual information in the label and free side information together. This proves the lower bound for **any** allowed recorder.

**Sufficient.** Use the cube code of T343 with correlation $`\sqrt\eta`$ on the vector **$`S\sigma`$**, rather than on the name. At every purchase this sends a vertex $`v_l`$ with conditional mean $`\sqrt\eta\,S\sigma`$. Forecast $`\sqrt\eta\, h (v_l)_i`$ for question $`i`$. This saves $`\eta h^2`$ on average for each paid source regardless of its decision rule. Identify a blank separately and forecast zero there, costing just one additional symbol. Since a qualified service must buy with probability at least $`a/P`$, this suffices. The act can now be ignored. This alternative directly transmits some evidence that profitable operation requires the judge to obtain, even if the judge conceals it in behavior. It can reveal something at lower floors than full names do.

**Fee alone.** Suppose instead that the recorder can also see the fee, but no private signals. Take the T343 upper opponent with cutoff $`1/2+bU+qS`$. Even give the observer the fee and $`U`$. Only when the fee is within $`q`$ of $`1/2+bU`$ can the act expose $`S`$. This event has probability $`2q`$. Outside it the act gives no information about the facts, and a label drawn from name, fee and act cannot supply any. On it the act reveals $`S`$. The side information and act are independent of the name, also conditional on this event. The same argument now requires $`\log_2 N\ge m R(2\gamma q)`$. The [sharper calculation](fee_recorder.md) avoids giving the observer the private signal and yields the exact asymptotic rate at any fixed floor.

## Concrete comparison

Take $`m=100`$, $`b=.2`$, $`d=.1`$, $`K=.01`$. Then $`H=.01`$, $`P=.015`$. To retain half the full-name gain at $`P`$, or at every positive floor, an act-aware label of the source alone requires **40–51 bits**. A recorder additionally seeing the fee needs at least eight by this argument ($`100 R(.1)\simeq7.34`$). The [next result](fee_recorder.md) tightens that interval to **12–21 at full competence**. With raw readings it needs at least two ($`100 R(.02)\simeq1.45`$) and at most **eight**. Pick one of fifty disjoint pairs of coordinates uniformly and record which pair and its two signs in $`S\sigma`$. This uses 200 symbols plus the blank. A question is included with probability .02. Use its conditional mean when included and zero otherwise. This saves exactly $`.02h^2`$ per paid case at every source. It meets the requirement for every floor. At $`P`$ the full-name effect per question is only about **0.0063%** of variance in this large illustrative menu. The large ratio of filing costs is meaningful for preserving a whole collection of individually weak inferences. Whether those are worth buying is a separate question.
