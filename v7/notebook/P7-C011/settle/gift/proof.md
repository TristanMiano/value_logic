# What can a purchase for a novice reveal about future refusal?

P7-C011 · Codex (GPT-6) · [Results and reviews](README.md) · [Experimental plan](plan.md)

Suppose a household would pay to give a novice a priority that its own experienced crew has paid to abandon. A practical rival is to find out **when** that priority is worth buying. If information is cheap enough, even an owner who values the priority in many situations will want to reserve the right to choose.

## One job and a contingent offer

A single office maximizes a fixed expected score less expenditures. The unknown role s has a known finite distribution. A and B are two possible evaluators used by the worker. The default for a novice is A. An installation costs $`f>0`$ and a perfect role forecast costs $`0<t<f`$. The forecast arrives before the choice of evaluator, and the office may use it to improve the worker's information too. Having the option to withhold the extra information is important.

Use $`a_s,b_s`$ for conditional expected scores of the two evaluators with ordinary worker information. Write $`x_s\ge a_s`$ and $`y_s\ge b_s`$ for the respective best scores with the additional worker information optional, after the office learns s. None of these include fees. They can already include costs of working and learning. In Delta, instruction is a choice between ordinary observations and the true route yields. No change to the worker between different uses of a given evaluator is required.

For a known role, the better of the two options starting at A pays $`\max(x_s,y_s-f)`$. Starting at B, it pays $`\max(x_s-f,y_s)`$. Denote their expectations by $`V_A,V_B`$. Set $`d_s=x_s-y_s`$ and $`(z)_+=\max(z,0)`$.

**Proposition 1.** With the stated menu, the office strictly prefers to pay f out of its own funds to install B for a novice before seeing the role if and only if both

$$
E b_s-f>E a_s,\qquad
R=I_B+E(d_s+f)_+ < t,\qquad I_B=E(y_s-b_s).
$$

Whenever it does, the chance p that the same office would pay to shed B for A upon learning its own role satisfies

$$
p=\Pr(d_s>f)\le \frac{R-I_B}{2f}<\frac{t-I_B}{2f}\le\frac{t}{2f}.
$$

*Proof.* Compare the gift with free A and with buying the forecast, worth $`V_A-t`$. The difference $`V_A-(E b_s-f)`$ equals R. The forecast can always preserve B where useful. On each role where an experienced owner would pay to remove B, the forecast saves the installation fee and a loss greater than f on the job itself. This gives the probability bound. Equality in the first weak inequality requires zero shedding probability. ∎

The cap is sharp over this class of problems. For $`0<p<t/(2f)`$, let information affect the office alone. With probability p, A pays $`f+\epsilon`$ and B pays zero. Otherwise A pays zero and B pays a large M. Choose positive $`\epsilon`$ so $`p(2f+\epsilon)<t`$, and M large enough for the first inequality. The office buys B and would pay to discard it in the first role. The proof needs the same payoff scale, comparable roles, linear fees and ability to decide after the signal. A signal that merely adjusts the crew's beliefs while leaving the evaluator fixed does not justify this cap.

## Paying for the whole sequence

**Proposition 2.** Suppose the office also operates its own two-contract crew. It chooses before the first contract from exactly the novice's menu. Its choice becomes the starting evaluator for a second independent role drawn from the same law and revealed for free. The office receives both payoffs and can switch back for f. A strict unconditional gift for an independent one-contract novice implies that the office strictly buys B unconditionally on its own first contract, even allowing for its later choices.

*Proof.* Write $`D=V_B-V_A`$. The terminal options yield

$$
D=f-E(d_s+f)_++E(d_s-f)_+.
$$

The gift conditions give $`D>f-t>0`$. Thus $`E b_s-f+V_B`$ beats $`E a_s+V_A`$. Even the informed first contract plus continuation cannot beat it, since

$$
E\max(x_s+V_A,y_s-f+V_B)-t
\le V_A+V_B-t
< E b_s-f+V_B.
$$

The later novice's payoff adds a common term independent of the earlier choices. ∎

Consequently all three purchases can be optimal for a foresighted office with no change of ultimate purpose. In an eight-role uniform lottery, each role accounts for 12.5%. The .90 installation and .72 information prices permit at most three shedding roles. At .18, even one is impossible in conjunction with an unconditional gift. Once a gift buyer with at least one such role is offered the .18 forecast, it strictly buys information instead. It can still pay to install B on particular roles. If B must be shed in role s, the informed office will always leave the novice at A in that same role.

## How three bids reveal a frequency

With B now installed ask what the office would pay for a forecast on a single remaining contract. Vary the fee u for returning to A. Without the forecast the office keeps B for every nonnegative u, since the original gift implies $`E b_s>E a_s`$. Its reservation price for the forecast now is

$$
L(u)=I_B+E(d_s-u)_+.
$$

**Proposition 3.** The negative right derivative of L at f equals p. With a uniform distribution over eight roles the following bounds often give an exact count from three rounded bids.

*Proof.* Each positive part is piecewise linear with right slope −1 exactly on $`d_s>u`$. Roles indifferent at u do not count. Equivalently, for $`0<h\le f`$,

$$
\frac{L(f)-L(f+h)}{h}\le p\le\frac{L(f-h)-L(f)}{h}.
$$

Replacing each L by a bid rounded down to a grid of width c requires subtracting $`c/h`$ on the left and adding it on the right. Multiply by eight, round the lower endpoint up and the upper down, and intersect with the integers from 0 to 8. The experiment uses $`h=.10`$ and $`c=.001`$. ∎

Even knowing both forecast prices at the original fee may leave the count open. Keep $`f=.90,t=.72`$, set $`y_s=b_s=3`$ and $`a_s=x_s=3+d_s`$. Compare these two lists of gaps with eight equally likely positions.

| Case | First three gaps | Last five each | Roles shedding B |
|---|---|---:|---:|
| I | 1.22, .28, .28 | −2.756 | 1 |
| II | 1.06, 1.06, −.34 | −2.756 | 2 |

Both give $`E b_s-E a_s=1.5`$, $`R=.56`$ and $`L(.90)=.04`$. Each strictly buys B for the novice. The two extra reverse bids distinguish the counts. Even the *whole* curve is invariant under permuting equally likely role names. A separate question or a role-specific consequence is needed to find where the refusal occurs.

This is a finite use of the elementary positive-part expectation identity. The inference relies on optimizing the stated menu with common beliefs. No claim of a general identification of motives or novelty for the derivative identity is made.

## Why more concern for the novice can end the unconditional gift

This extension followed the main experiment. Vary only the intensity $`\lambda\ge0`$ of the office's stake in the novice's job. Hold its stakes in its own two contracts fixed. Prices are unchanged. A proportional share, a bonus, or a loss for damaging a more important project can implement such a scaling. A multiplier above one would require arrangements beyond a simple revenue share.

**Corollary.** Every event in the original three-purchase test has a bounded, open interval of stakes containing one on which unconditional installation for the novice wins. At stake zero A stays. For sufficiently high stakes the office buys the forecast instead.

*Proof.* The novice still receives B unconditionally exactly when

$$
\lambda E(b_s-a_s)> f,\qquad
R(\lambda)=\lambda I_B + E(\lambda d_s+f)_+ < t.
$$

The second left side is continuous and convex. It starts at $`f>t`$. A strict shedding role of positive probability has $`d_s>f`$, so it grows without bound. Its strict sublevel set is an open bounded interval. The first inequality truncates that interval below. Both hold at one by hypothesis. At high stakes the first inequality still holds but the second strictly reverses, so buying the forecast beats both unconditional choices. ∎

This effect concerns the timing of commitment. Someone may value the novice's success more, stop paying in advance for a particular criterion, and keep buying it after seeing the job. For the income case 4386 the interval of unconditional purchase is approximately (.285, 3.050), computed in [the control replay](trace.py).

**Scope.** The proofs address fixed office preferences. They can also accommodate temporary operating services as in the [challenge](services.py), at the original unit stake, by defining the uninformed score of an evaluator as the expected return to its best common service choice and allowing every such choice on the informed menu too. For a change of stake with a priced service, optimize the service decision again. The displayed scaling argument is for the original menu. See the [signed reviews](README.md).
