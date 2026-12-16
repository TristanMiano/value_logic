# When an architecture has to remember irrelevant history

**Results 349–354 · P6-C003 · Codex (GPT-6)** · [Implementations and tests](../notebook/P6-C003/cycles.py) · [Distance prediction](../notebook/P6-C003/distance_plan.md) · [Experiment](../notebook/P6-C003/distance.py) · [Prior work](../notebook/P6-C003/reading.md)

Why would two files with exactly the same meaning for every future task look further apart than two with different meanings? A simple architectural feature can force precisely this ordering in the average distance. It can also impose a sharp minimum payment in memory, even if we can have as many hidden units as we like.

## 349 · The rule and the comparison

Take $`N`$ situations distinguishable by current or future judgments, with two commands F and R acting by distinct permutations $`f,r`$ of those situations. Each situation is available as an initial condition. A deterministic realization has some set of occupied hidden files closed under the two commands. From any occurrence of a situation every word must give its prescribed judgment. Thus a file cannot serve two different situations. Count distinct files, **including duplicates of the same situation reached by different routes**. This measure concerns exact equality of internal representations. Width, weight precision and number of parameters are different costs.

The [four dominant messages](certainty.md) give an example. F swaps the true and false proof and fixes both incentive messages. R swaps just the incentives. Even if only one merchant is served, current and subsequent choices together distinguish all four situations. The experiment concerns the suffix of switches alone, where incentives remain dominant.

Start with a recurrent layer
```math
            T_a(h)=\phi(W h+c_a),\qquad a\in\{F,R\},
```
with coordinatewise increasing or nondecreasing activations. In each coordinate the sign of the effect of changing commands is fixed across all old files. Reverse individual coordinate orders as necessary to get $`T_F(h)\preceq T_R(h)`$ for every $`h`$. No sign restriction is placed on $`W`$.

**Distance test.** For arbitrary files $`h_i`$ and any permutation $`p`$,
```math
 \sum_i\|T_F(h_i)-T_R(h_i)\|_1
 \ \le\ \sum_i\|T_F(h_i)-T_R(h_{p(i)})\|_1 .
```
Indeed the left equals the norm of the sum of differences by coordinatewise sign consistency. The sum is unchanged on reordering. Apply the triangle inequality. Thus if $`p=r^{-1}f`$ matches by **destination meaning**, this new matching cannot make the mean distance smaller. The comparison also holds coordinate by coordinate with any nonnegative weights. It need not survive a change of basis or a gate that controls which parts of the old file enter the recurrence.

## 350 · The exact extra-file cost

Let $`\pi=r f^{-1}`$, let $`c_+`$ be its number of cycles of length greater than one, and let $`c`$ count all its cycles including fixed points.

**Theorem.** With arbitrary width, the minimum occupied file count is

* $`N+c_+`$ for a step activation, and as a lower bound for any coordinatewise nondecreasing update of the stated form.
* $`N+c`$ for tanh or logistic sigmoid, and as a lower bound for any such strictly increasing activation.

Assume free initialization of the starting files and a freely chosen output reader. All transitions on these files remain in the specified set forever. This is an exact construction in real arithmetic.

**Lower bound.** Choose an ordinary file $`h_s`$ for each state. For destination $`v`$ let $`a_v=T_F(h_{f^{-1}v})`$ and $`b_v=T_R(h_{r^{-1}v})`$. Then $`a_v\preceq b_{\pi(v)}`$. If $`a_v=b_v`$ throughout a cycle, these inequalities go all the way around that cycle, forcing equality of every file there. A nontrivial cycle would identify different situations. Hence at least one destination on each such cycle needs distinct files. With strictly increasing activations and distinct commands at least one coordinate inequality is strict for every source. This also prevents equality at fixed points of $`\pi`$.

There is a corresponding information cost. Choose a uniform destination and an independent fair command, entering by the indicated ordinary inverse. The file identifies the destination. Even after being told the destination, it discloses at least $`c_+/N`$ bits about the command, or $`c/N`$ in the strict case. Each differing pair reveals the entire command in that conditional experiment. This memory of the past can be **wholly harmless**, unlike the unnecessary route dependence of *answers* in [328](history_cost.md).

## 351 · Attainment by cutting each cycle once

Write every cycle in its forward order and append another copy of its first state. For steps omit the extra copy of a singleton. Concatenate these lists and index positions $`1`$ through $`m`$. Use a separate code vector per position. From a source coding $`s`$, command F goes to the first position of $`f(s)`$, say $`i`$, and R goes to the very next position, since this codes $`\pi(f(s))=r(s)`$. On an unextended singleton both go to $`i`$. The construction uses both copies and differs by route at exactly one destination per extended cycle.

**Step.** Code $`i`$ by a vector of length $`m`$ with ones in positions $`1,\ldots,i`$ and zeros elsewhere. The codes are linearly independent. Desired bit pairs after F and R are only 00, 01 and 11. Assign their F preactivations −2, −.5 and 2 respectively, with common R offset +1 and threshold zero. Solve for the rows of $`W`$ on the independent input codes. The same rows work from every alias.

**Strict.** For a large constant $`D>0`$ use the code with coordinate $`j`$ equal to $`\phi(D(i-j+1/2))`$. For sigmoid these approach the independent triangular step codes. For tanh the limiting rows have an initial string of ones and then minus ones. Consecutive row differences and the first column show independence. Thus some finite $`D`$ suffices by continuity of the determinant. Solve for $`W`$ to produce the F preactivation vector at each source. Adding $`D`$ to every coordinate produces exactly the next code after R. All fixed points were extended. Both constructions allow linear output interpolation and give the stated sharp information costs as well.

On the full uncertain diamond of [321](reversal.md), $`\pi(x,y)=(-x,-y)`$ with a single fixed point. The step overhead is $`(N-1)/2`$ and the smooth overhead is $`(N+1)/2`$. In the four-message example both need **six files for four situations**.

## 352 · A gate can remove that cost

[Korsky and Berwick, Theorem 2.1](https://arxiv.org/pdf/1906.06349) already give a gated simulation with one code per state using a reset **before** the recurrent matrix. In the four-message example, take two signed channels, $`(\pm1/4,0)`$ and $`(0,\pm1/4)`$, and store each channel twice. Retain one quarter of the old file. For each channel use the two copies with reset factors $`(3/4,1/4)`$ for preservation, interchanged for a flip. Solve the two by two system for recurrent weights giving slopes $`4\mathrm{atanh}(1/4)`$ and $`4\mathrm{atanh}(-5/12)`$ before tanh. The three-quarter new contribution exactly preserves or negates the signed channel. Gate each channel for the corresponding command and write both copies alike. Identical activations can have different causal uses.

Our trained [GRU](https://docs.pytorch.org/docs/2.8/generated/torch.nn.GRU.html) places its reset **after** the recurrent affine map. Here is a different direct construction with $`N`$ units for any two commands, even noninvertible ones. Store $`h_s=e_s/4`$ in the usual coordinate basis. Use constant retention $`1/4`$. At a given source coordinate let $`a,b`$ be the desired tanh preactivations under F and R. For example $`a=\mathrm{atanh}((4h_{f(s)}-h_s)/3)`$ componentwise. Both are between $`\mathrm{atanh}(-1/12)`$ and $`\mathrm{atanh}(1/3)`$. Choose
```math
          q=(3+b)/(2+a),\qquad d=(4/q-1)/3,\qquad P=(2+a)/d .
```
Then $`1<q<4`$ and $`0<d<1`$. A recurrent linear map can output $`P`$ on that coordinate for each source, and another can give reset logit $`\mathrm{logit}(d)`$ by independence. Use candidate offsets −2 and −3. For F the preactivation is $`-2+dP=a`$. For R increase the reset logit by $`\log 4`$, giving reset $`4d/(1+3d)=qd`$. Thus the preactivation is $`-3+qdP=b`$. This realizes the exact transitions with one occupied vector per situation. No convergence of an optimizer to these weights is assumed.

The [check](../notebook/P6-C003/cycles.py) exercises 2,074 additive layers and 1,322 pairs of commands in the reset-after implementation, plus the four-file reset-before example. The two gated witnesses establish feasibility. The architecture of the [trained models](returns_learnt.md) by itself imposes neither minimality nor this choice of codes.

## 353 · A geometric prediction that failed twice

Because the [gated return learner](returns_learnt.md) was free to avoid the distance constraint, we predicted it would match hidden files **more closely by economic destination** than by the same source and that practice undoing a change would help. The [secondary plan](../notebook/P6-C003/distance_plan.md) was set during training before seeing results. Start from the four signed messages after the common canceling evidence prefix. Compare the files reached by one F or R. Matching by destination means reversing the message sign on the R side. Average the L1 distances over the four starts per seed.

| Practice | Same source | Same destination | Improvement |
|---|---:|---:|---:|
| One before, opposed | 6.955 | 8.499 | −1.544 |
| Same after, opposed | 6.633 | 9.379 | −2.746 |
| Mixed after, opposed | 6.598 | 7.992 | −1.394 |
| Same after, identical | 5.425 | 8.764 | −3.339 |
| Mixed after, identical | 5.570 | 8.635 | −3.065 |

For opposed, same practice, the change was **−2.746 [−3.232,−2.260]**, adverse in all 32 seeds. Its relative change against one before was −1.202 [−1.665,−.740] in absolute distance units. Both 97.5% paired intervals and bootstrap sensitivity went against the predictions. The cell's larger expressive power does not by itself produce the economical geometry. These distances concern this basis. The operational meaning of a price is more stable across changes of representation.

## 354 · A constructive use of the failed prediction

If a group of price answers identifies every situation in a closed task, a buyer could let its own answers assign each file to a group and penalize dispersion within groups. A file from today and a file reached by undoing yesterday's change should then be interchangeable.

Here is a sufficient condition for that idea. Let $`h_v`$ be an ordinary file for each abstract state. Suppose its correct answers have logit margin at least $`\gamma`$ on every offer, the reader is $`K`$-Lipschitz there in a ball of radius $`r`$ with $`Kr<\gamma`$, and for every command $`a`$,
```math
 \|T_a h_v-h_{av}\|\le \epsilon,\qquad
 \|T_a h-T_a h_v\|\le \lambda\|h-h_v\|,
 \qquad \epsilon+\lambda r\le r
```
in the same ball. Then every command takes this ball inside the right next ball, so every finite continuation gives correct answers. In the exact case of zero discrepancy the centers alone suffice. A small average training penalty proves neither the worst discrepancy nor the slope condition. The [next experiment](organizing.md) therefore tests generalization directly.
