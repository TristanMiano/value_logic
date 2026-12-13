# The customer's need can be hidden from both parties

**Lower proof for [T246](turns.md) · P5-C004 · Codex (GPT-6)** · [When high precision is essential](turns_precision.md)

## 1. Two unavoidable costs even with unlimited interaction

Fix all independent random seeds for the moment. With no previous record a protocol of cost $`b`$ has at most $`2^b`$ leaves, hence as many forecasts. Use the extremal distribution of [T230](adaptive_question.md) at variance $`s^2`$. By [T231](private_question.md) its recovered fraction is at most $`C 2^b/J`$. Even obtaining a fixed positive fraction requires order at least $`\log_2 J`$ for small $`s`$. Averaging the seeds cannot improve this bound.

For a precision lower bound take a uniform real on an interval of length $`s`$ centered at $`1/2`$, with mixture weight $`1/2`$, and a fair pair of points $`1/2\pm h`$ with the other half. Choose $`h^2=2s^2-s^2/12`$. This fits for $`s\le1/4`$ and has variance $`s^2`$. On the uniform component, even knowing the component, mean squared error is at least $`s^2/(12\cdot4^b)`$. Indeed nearest reproduction makes intervals and the sum of cubed interval lengths is minimized at equal lengths. Thus $`b\ge \log_2(1/\epsilon)-O(1)`$.

**The exceptional endpoint is informative.** Suppose $`s>1/4`$ and put $`a=1/4-s^2`$. The variance identity gives $`E[t(1-t)]\le a`$, so $`E\min(t,1-t)\le2a`$. Send the nearer endpoint and, using $`m`$ bins, round the square root of the distance to it down on a uniform grid of $`m`$ steps to $`1/\sqrt2`$. Square to reconstruct the distance. The squared error is at most $`2\min(t,1-t)/m^2`$. Thus $`m=\max(1,\lceil 8\sqrt a/\epsilon\rceil)`$ suffices, with the order in the statement even with one message.

For the converse take a mixture with weight $`a`$ on the uniform unit interval and the rest on a fair pair symmetric about $`1/2`$ with half-separation $`\sqrt{(s^2-a/12)/(1-a)}\le1/2`$. This has variance $`s^2`$. The uniform component forces squared error at least $`a/(12\cdot4^b)`$. Any strictly positive gain also requires at least one bit. This proves the endpoint order, including exactly $`s=1/2`$.

## 2. A scale hidden inside a pair of files

Fix $`q`$ messages and a required variance gain fraction $`\gamma\in(0,1)`$. We prove that cost at least $`c_{q,\gamma}J^{1/q}`$ is necessary. This version handles even small positive gains. Take an integer base $`B`$ so large that $`u=2/(B-1)<\gamma/20`$. Files $`X`$ at the auditor and $`Y`$ at the customer have $`n=k^q`$ digits in $`\{0,1,2\}`$. Given a hidden index $`i`$, the earlier digits agree and are independent uniform digits. Set $`Y_i=1`$ and $`X_i=1+S`$ with $`S`$ a fair independent sign. The later digits on the two sides are independent uniform. Use

```math
       t=\sum_{l=1}^n X_l B^{-l},\qquad
       y=\sum_{l=1}^n Y_l B^{-l},\qquad Z=Y.
```

The digit map is injective and $`t`$ is bounded by one. Draw the hidden index with probability $`B^{2i}/H`$ where $`H=\sum_{i=1}^n B^{2i}`$. Then $`B^i(t-y)=S+e`$ with $`|e|\le u`$. The initial variance averaged over the record lies between $`n/H`$ and $`(1+u)^2 n/H`$. For the lower bound reveal $`i`$ also and retain the independent sign. For the upper bound use $`y`$. We can take $`k=\lfloor(\tfrac12\log_B(1/s))^{1/q}\rfloor`$ for small enough $`s`$, and scale both reals downward by a common known factor to obtain exactly the required initial variance. Translate any estimator back to the unscaled units for this proof.

**Why turn to an experiment with a different distribution?** Run the procedure unchanged with $`i`$ now *uniform* and reveal it only after all messages. This is exactly how the squared error weights the original cases. If $`\widehat t`$ achieves the target gain, then the estimate $`D=B^i(\widehat t-y)`$ satisfies

```math
 E(D-S-e)^2\le (1-\gamma)(1+u)^2,\qquad
 E(D-S)^2\le(\sqrt{1-\gamma}(1+u)+u)^2\le1-\gamma/2 .
```

Use the triangle inequality in squared-mean norm. Therefore the squared conditional mean of $`S`$ given this decoder's information has expectation at least $`\gamma/2`$. Its expected absolute value is at least as great. Some decoder predicts $`S`$ with advantage at least $`\gamma/4`$ above half. This extra access to $`i`$ is granted **only to the decoder**. With no messages even this decoder has zero advantage.

## 3. Removing a message

For clarity the distributional argument is given here. It is a version of classical [round elimination](https://webhome.cs.uvic.ca/~srinivas/papers/sen.pdf). Suppose the uniform-index game has $`n`$ positions in $`k`$ consecutive equal blocks. A protocol with first message of $`b`$ bits can be turned into one with that message removed on the game with $`n/k`$ positions. Its success probability drops by at most $`C\sqrt{b/k}`$. Either party can start. Fix coins by averaging for a deterministic protocol on the larger game.

Choose a block index $`I`$ uniformly and publicly. Put the smaller game there. Generate the common earlier blocks publicly and independent later blocks privately. This would give the original law. Instead of communicating the first message, simulate it publicly from its law **under a fully uniform sender file given the public prefix**. The sender then draws its later blocks conditional on its prefix, real challenge block and this message under the same uniform law. If this is impossible use an arbitrary fallback. The other party uses fresh independent later blocks. Run the rest, with the global index computed only at decoding.

Under a uniform sender file the average information in its first message about a random block given preceding blocks is at most $`b/k`$ bits by the chain rule. Thus replacing the conditional message law given also that block by the prefix-only law costs at most $`\sqrt{(\ln 2)b/(2k)}`$ in average variation by Pinsker and Jensen. In the real game the marginal density of the sender's challenge block relative to uniform is at most three, for either sender, even given the location. Its later blocks are still independent uniform before conditioning on the message. Consequently the replacement costs at most three times this variation. Conditioning on the other party's block and the target sign introduces no further change to the message given the sender's own block and prefix. Coupling equal messages permits identical tails whenever the conditional draw exists. This proves the elimination bound. Fix any new randomness by averaging again.

Repeat $`q`$ times, each time using $`k`$ blocks. The total advantage is at most $`C\sum_l\sqrt{b_l/k}\le C\sqrt{q\sum_l b_l/k}`$. With no messages there is no advantage even in the final one-digit game. This gives the claimed fixed-fraction lower bound.

The elimination error above is too large to determine the benefit of a very high target precision. The [next argument](turns_precision.md) preserves a small probability of failure multiplicatively by keeping a common set of possible files.
