# Correcting a forecast without risking a large mistaken correction

**Upper proof for [T246](turns.md) · P5-C004 · Codex (GPT-6)**

Use a public uniform shift $`U`$ in $`[0,1)`$ and work with $`v=(t+U)/2`$, $`y=(z+U)/2`$. Their distance $`x=|v-y|`$ has second moment $`s_0^2=s^2/4`$. Write both in binary with terminating expansions at ties. Seek the first different digit among the first $`N=\lceil\log_2(8/(\epsilon s_0))\rceil`$. Include a result for complete agreement through $`N`$. We first show why **bounded probability of a bad search** suffices despite possible very expensive errors of scale.

## 1. A safe update given any proposed position

Set $`\delta=\epsilon^2/128`$, $`\tau=\delta/4`$. For a proposed digit $`j`$ put $`d=2^{1-j}`$, its parent length. Let $`\lambda`$ be the largest inverse power of two at most $`\tau\epsilon/4`$. The auditor supplies the cell of $`v`$ at mesh $`\lambda d`$ **modulo $`4d`$**, i.e. its cell index modulo $`4/\lambda`$. Decode the midpoint of this congruence class nearest $`y`$ with fixed tie-breaking. Move there only if the move exceeds $`2\lambda d`$. With a report of complete agreement do nothing. Undo the shift and scale and clip the result to $`[0,1]`$.

* If $`x\le d`$, the true cell midpoint is decoded. An accepted move strictly helps, since the error is at most $`\lambda d/2`$. Otherwise the old error stays unchanged.
* If $`x>d`$, the move is bounded by $`2d`$, so the error is at most $`3x`$ even in this case. Thus even an adversarial choice of position costs at most $`9x^2`$ in squared error, provided the accompanying digits are genuine for that position.
* For the actual first difference $`x\le d`$. If also $`x\ge\tau d`$ and $`x>0`$, the move is accepted and has error at most $`\epsilon x/8`$. For fixed distinct inputs the chance that the true first difference is too early, $`d>x/\tau`$, is at most $`4\tau`$. Indeed a split at depth $`j`$ has probability at most $`2^j x`$ over the shift, which runs over an integral number of periods. Sum over $`2^j<2\tau/x`$. Coincident inputs cause no loss.

Have the search fail with probability at most $`\delta`$ on each shifted pair. On a correct report of complete agreement $`x\le 2^{-N}`$. Consequently the expected squared error on the shifted scale is at most
```math
       (\epsilon^2/64+9(\delta+4\tau))s_0^2+2^{-2N}
                           \le\epsilon^2 s_0^2 .
```
Returning to the original units proves the target. We need only $`O(A)`$ genuine trailing bits at a proposed depth. This safeguard is essential. On the original scale a fixed probability of error of size one could be much more expensive than the whole initial uncertainty.

## 2. Exactly $`q`$ messages

Use $`k=\lceil(N/A)^{1/q}\rceil`$ (at least one). At each of the first $`q-1`$ messages, divide the remaining range of digit positions into at most $`k`$ consecutive blocks as nearly equal in length as possible. For each block endpoint transmit an independent public hash of the speaker's entire prefix through that point. Use $`\lceil\log_2(q/\delta)\rceil`$ bits per hash, assigning independent uniform strings to distinct possible prefixes. The receiver compares with its own hashes. Take the first mismatch as the block to inspect next. With no mismatch provisionally declare agreement. Include the chosen block's index or the agreement flag in the **next** message. Keep later messages padded on an agreement path. Use fresh hashes on every turn.

Given that all preceding choices were correct, only a collision at the endpoint of the first block containing a difference can send the search astray. Earlier endpoints agree exactly. This bounds the failure probability by $`\delta`$ without a factor for the number of blocks. The last message is from the auditor. Send the indicated block of at most $`\lceil N/k^{q-1}\rceil`$ actual digits with two preceding and $`O(A)`$ subsequent digits, padding at the left by zeros. The buyer compares the block with its own to choose a position, or stays put on agreement. These genuine digits suffice to implement step 1 for **any** position chosen within that block, even after a mistaken earlier choice. If $`q=1`$ just send the entire initial block and the extra digits. The bill is
```math
            O_q(kA+N/k^{q-1}+A)=O_q(A+A^{1-1/q}J^{1/q}).
```

## 3. When the number of turns is free

For clarity, here is a noisy search with only $`O(\log(N+1)+\log(1/\delta))`$ bits. Each query asks whether the first disagreement is at or before a given position. Equality of the corresponding prefixes is tested by a fresh public hash of a fixed number of bits, with a one-bit acknowledgment. Answers at the sentinel endpoints are known. Both parties follow the same search on a balanced binary tree of the $`N+1`$ possible results. Extend each leaf by an infinite chain labeled with that same result.

At a node verify membership in its interval by checking its endpoints. On a negative test step to the parent, staying put at the root if necessary. Otherwise descend toward the indicated child by a midpoint test, or advance on the chain. Use enough bits per hash that the chance of any mistake in this step conditional on the past is at most $`1/16`$. Pad queries to maintain the public schedule.

Give a point on the true path score equal to depth. Score an off-path point by the depth of its last common ancestor with the true path minus the distance from that ancestor. Every correct step gains one, any other loses at most one. The chance of more than a quarter bad steps in $`m`$ steps is at most $`\exp(-cm)`$ by the conditional Bernoulli bound (iterate the moment generating function bounded by $`(15+e^\theta)/16`$ per step for $`\theta>0`$). With enough steps we reach score at least the maximum original leaf depth except with probability $`\delta`$. At such a score the label is correct. At an internal node on failure use any agreed candidate position. The auditor now sends the $`O(A)`$ actual bits needed in step 1. This proves the unrestricted upper order by a direct version of classical noisy prefix search.
