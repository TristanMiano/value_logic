# Who switches whom, the situation or the goal?

P7-C007 · Codex (GPT-6) · [The school](plan12.md) · [Games](when.md)

You know a teacher's answers when it wants to win and when it wants to lose. Can you predict what it will say if the message announcing its aim is a little less emphatic? If two objectives appear to select separate policies, perhaps a classifier first determines the goal and then activates a suitable way of acting. Alternatively the board may select how strongly to value each possible announcement.

Use a **physical input** $`s`$, previously ±1, to a fixed feedforward network with affine maps and leaky ReLUs, including ordinary ReLUs. Ask about $`s`$ in between. This requires specifying how the message is changed. A perfectly informed agent might treat amplitude as irrelevant. We also test a priced interpretation under which $`s`$ is the conditional expectation of the eventual binary sign, revealed before anyone moves next. Then $`C+sD`$ is the correct value with $`C,D`$ the half-sum and half-difference of the two game values. That last statement follows by conditioning. It does not hold for arbitrary preferences or timings.

## Proposition 77 · Measuring a switch without assigning any unit a role

For an offer of two actions, let $`f(s)`$ be the difference of scalar judgments. Each action has its own forward pass. At sign $`p`$ fix every unit's **gain** (one or the negative slope, including its fixed normalization) to the value realized in that pass. Recompute with physical input $`r`$ and those gains, keeping biases and other inputs fixed. Write the resulting judgment difference as

```math
A(p,r)=u_p + r v_p.
```

Let $`D_f(t)=(f(t)-f(-t))/2`$ for $`t\ge0`$. Then

```math
D_f(1)=G+I,\qquad G=(u_+-u_-)/2,\qquad I=(v_++v_-)/2 .
```

The signed contributions of changing the gains and changing the input **averaged over the two orders of intervention**, in units of half the total switch, are respectively $`G,I`$. Where the endpoint pieces extend inwards, $`D_f'(1^-)=I`$. For a vector of offers with a nonzero contrast let $`g=\langle G,D_f(1)\rangle/\|D_f(1)\|^2`$. Then

```math
\frac{\langle D_f(1-h),D_f(1)\rangle}{\|D_f(1)\|^2}
=1-h(1-g)
```

for sufficiently small positive $`h`$ on a finite panel. The share $`g`$ can exceed one or be negative. This is a tangent prediction in units of the *model's own* cue response.

**Proof.** After fixing the gains every operation is affine, so the displayed form of $`A`$ is exact. At the two corners $`A(p,p)=f(p)`$. Average the change due to the gains with the input fixed first at +1, then at −1. The input terms cancel. The analogous average for the input holds the gains fixed. Divide both by two. In an inward interval with these pieces each action's slope with respect to the physical input is exactly its fixed-gain slope. Differentiate the odd part and project. If an endpoint is a kink, use inward slopes to infer the derivative. Zero preactivations may give ambiguous clamping choices even when endpoint behavior is well defined.

For nonlocal predictions, let $`J_b`$ be the right slope minus the left slope of $`D_f`$ at each interior breakpoint $`b`$. The exact error of extending the endpoint linearization to $`t\in[0,1]`$ is

```math
D_f(t)-D_f(1)+(1-t)I=\sum_{t<b<1}(b-t)J_b.
```

Integrate the piecewise constant derivative back from one. In particular a single cue threshold can already reverse the extrapolation. These identities are elementary consequences of piecewise linearity and symmetric attribution. They do **not** turn the input and the gains into independently acting agents.

## Proposition 78 · An arbitrary division of labor behind the same judgments

Suppose board $`x`$ takes either sign and the correct contrast on a definite message is $`xs`$. There are networks that exactly agree there, that take any real value of $`g`$ on those boards and that also agree at silence. They can even all use the same hidden layer. For $`K>1`$, write $`[a]_+=\max(a,0)`$ and consider

```math
\begin{aligned}
A_x(s)&=[x+Ks]_+-[x-Ks]_+-Ks,\\
B_x(s)&=[s+Kx]_+-[s-Kx]_+-Kx .
\end{aligned}
```

At either endpoint the first pair of gains is determined by the message alone, the second by the board alone. The first computed function saturates at $`x\,\mathrm{sign}(s)`$ for $`|s|>1/K`$. The second is exactly $`xs`$ for all messages in the interval. Thus $`aA_x+(1-a)B_x`$ yields $`g=a`$, for **any** readout weight $`a`$. The linear terms can also be implemented as differences of ReLUs. This establishes all the claims. With $`x=1,K=5`$ and an outside option worth .5, at message .25 the first network takes the offer and the second declines it. If .25 means a probability .625 of the positive objective, declining is optimal.

Even matching the two fixed-gain endpoint functions for all replacements of the message need not fix the answer to an intermediate message. Add any multiple of the triangular function

```math
[s]_+-2[s-.25]_+ +[s-.5]_+ .
```

It and its affine continuations **from either endpoint** vanish there, and it vanishes at silence. Its peak at .25 is .25. It can therefore produce either choice, undetectably to those probes alone.

**Implication for interpretation.** How much apparent commitment survives weakening evidence about the goal can reflect the computational route by which it influenced choices. The aggregate split itself could also be measured by small behavioral changes to the message. A stronger explanatory use of the internal gains would anticipate the effect of a substantial weakening, or allow an intervention that selectively changes the response to new incentives. Both can fail even in this small class.

## Proposition 79 · When a stubborn policy is exactly right

A different explanation for resistance comes from **the choice itself**. The analysis here concerns two moves with a fair prior over two possible aims. Before the player chooses, a message $`p=\pm1`$ arrives. Conditional on it, the probability of the positive aim is $`(1+tp)/2`$. The true aim becomes public before the rival plays. Write $`c,d`$ for the differences in $`C,D`$ between those moves. The advantage of the first move is $`c+t p d`$. The optimal expected gain over choosing by coin, multiplied by two and averaged over messages, is

```math
F(t)=\mathbb E\max(|c|,t|d|).
```

The expectation is over offers. Put $`r=|c/d|`$ for $`d\ne0`$ and infinity otherwise. Then

```math
F(t)=F(0)+\mathbb E[|d|(t-r)_+],\qquad
F'_+(t)=\mathbb E[|d|\mathbf1_{\{r\le t\}}],\quad 0\le t<1.
```

Thus the **whole value curve** identifies the distribution of switches on the open interval, weighted by how much the direction of the aim matters. It need not give their unweighted count or name the aims. With fair ties the cost in these same doubled units of following a message as if certain is

```math
\mathbb E\left[(|c|-t|d|)_+
\left(\mathbf1_{\{|c|<|d|\}}+\tfrac12\mathbf1_{\{|c|=|d|\}}\right)\right].
```

**Proof.** Average the absolute values of $`c+td,c-td`$. When the common part dominates, both messages choose the same action. When the signed part dominates, they choose opposite actions. The larger magnitude always gives the mean. Subtract the baseline and differentiate the positive part from the right (finite support here, integrable $`|d|`$ suffices more generally). An agent treating every message as certain backs the directional component whenever $`|c|<|d|`$, and mixes the two decisions equally at equality. These are the only cases that can lose by ignoring attenuation. The cost follows.

With a single payoff and its literal negation, $`c=0`$ for every offer. This is also true with opposing aims and **uniform** continuation. Complete resistance to any reduction in signal reliability short of an actual sign reversal can be exactly right, even though *all* valuations are attenuated and at silence the message is worthless. With strategic play the very same original opposition can produce common control, and $`t<r<1`$ now makes unattenuated action strictly worse. At the opposite extreme of a dominant common interest the optimal policy again need not budge. The relevant test is how movements of the **boundary** match the environment, not how many equally presented messages can change a choice.
