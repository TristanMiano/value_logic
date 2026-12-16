# The judgment a future buyer needs

**Results 246–249 · P6-C003 · Codex (GPT-6)** · [Index](README.md) · [Test design](../notebook/P6-C003/routes_plan.md) · [Mathematical comparison with earlier work](../notebook/P6-C003/reading.md)

A dealer has formed a file of judgments about a proposed change of supplier. After one exchange of goods, some customers might buy. Suppose the dealer learns to price their orders. One day there are two exchanges before the sale. Which *earlier* judgments did that final order require the dealer to learn?

Take four goods. Customer 1 likes goods 0, 2 and 3 and dislikes good 1. Trade 3 sends good 2 to good 1 and good 1 to good 2, and swaps 0 with 3. To satisfy customer 1 **after** this trade, the dealer needed customer **2**'s judgment **before** it. A training history rich in sales to customer 1 can be exactly the wrong preparation. We can predict a particular rerouting of trade that should switch which of two equally competent dealers is better prepared.

## 246 · Exact use in fresh chains

Let $`z(x)\in\mathbb R^n`$ list independent practical questions on evidence $`x`$. Here independence means the attainable vectors affinely span the space. A trade $`a`$ maps the vector to $`P_a z`$ with $`P_a`$ orthogonal. A later customer asks for $`u^\top z`$. After $`a`$ this requires the **previous** question $`P_a^\top u`$.

Give the learner a file $`h=E(x)`$, one reader $`D`$ returning the vector of bids and a reusable transition $`T_a`$ per trade. It prices every bare question correctly, $`D E(x)=z(x)`$. For each $`a`$, let $`U_a`$ be the linear span of customer directions it prices correctly after that one trade. It suffices to have observations on a spanning set, all $`x`$. In stating the converse take $`U_a`$ to specify requirements, so other bids may be right by accident. Assume each scalar identity
```math
 u^\top D T_a(h) = (P_a^\top u)^\top D(h),\qquad u\in U_a
```
on primitive files also holds on the intermediate files reached in the proposed chain. This *extension* is a real restriction. A sufficient condition is that $`D`$ and every $`D T_a`$ are affine and the primitive files affinely span the space in which intermediate files lie. In particular, with file width $`n`$, affine reader and affine transitions, correct bare questions suffice for this full span. Alternatively all intermediate files could be primitive files with some possible evidence. There is no training on long chains in this result.

Given $`a_1,\ldots,a_L`$ and customer $`u_L`$, work backwards by $`u_{i-1}=P_{a_i}^\top u_i`$. Correct pricing is guaranteed for every such learner exactly when
```math
                    u_i\in U_{a_i}\quad(1\le i\le L).
```
The necessity is for the guarantee within the class permitting the linear example below. It holds even allowing repeated occurrences of a trade.

**Proof.** Substitute the scalar identities from last to first. For the converse give the learner the correct vector itself and the identity reader. Use $`T_a=\Pi_{U_a}P_a`$ with orthogonal projection. In the backwards calculation the first missed projection reduces the norm strictly. All remaining steps are contractions. The resulting linear form differs from the correct one, which retains its norm. Some attainable file distinguishes them. These maps satisfy every specified one-trade requirement and the extension condition. This also shows that checking only whether the entire question set separates all goods can miss the difficulty.

**What this earns.** Even if no current customer asks how likely some particular good is, several judgments can collectively encode its advantage and become premises. The test concerns the *same learned calculation* on longer chains. An agent given the physical law and all the facts can run a different calculation. Observation of a single shift on one named customer even identifies the entire trade if it is known to be an XOR shift. The guarantee above assumes no such knowledge in the learner. The mathematical ingredients include observability, the backwards action on tests and value equivalence. The selective guarantee and the paired learning intervention use them together.

## 247 · How much of the space of future uses is guaranteed?

Let goods form a finite group under XOR. Each trade sends physical good $`i`$ to $`i\oplus a`$. Each customer dislikes its own index and otherwise likes the goods, with the same absolute weights. For four goods this makes an orthogonal basis after scaling. In bid coordinates each $`P_a`$ is itself the corresponding permutation. With $`m_a`$ trained customers per trade and uniform independent trades and final customer, single-use coverage generally does not multiply unless there is regularity.

Write $`K_{ji}=n^{-1}\#\{a\mid j\text{ is served after }a,\ i=j\oplus a\}`$. The fraction of guaranteed words of length $`L`$ is
```math
 n^{-1}\mathbf 1^\top K^L\mathbf 1 .
```
Indeed, one backwards step keeps the current buyer if served and moves its request to the indicated predecessor, else loses it. In the four-good designs below, each buyer is served after exactly $`m`$ of four trades so the answer is $`(m/4)^L`$. This counts guarantees, with uniform future uses. The projection learner in 246 attains exactly this set simultaneously. Where it misses a needed component it bids zero. A learner using correct full permutations can answer every word.

**A scheduling consequence.** Every design keeping buyer marginals uniform at the same total exposure gives the same fraction. Uniform predecessor marginals alone also suffice, by multiplying on the left. Reassignment can nevertheless reverse *which* dealers succeed on each word. If only the total budget $`B`$ of exposed pairs is fixed, there is a different option. Since $`K`$ has $`B`$ entries $`1/n`$ and all others zero, its spectral norm is at most $`\sqrt B/n`$ by the Frobenius bound. Thus the fraction is at most $`(\sqrt B/n)^L`$. For $`B=r^2`$, give all edges between a subset of $`r`$ buyers and their $`r`$ predecessors a place on the schedule. Every edge corresponds to one trade. The exact fraction is $`(r/n)^{L+1}`$, attaining the best exponential rate. For $`n=4,r=2`$, compare $`2^{-(L+1)}`$ with $`4^{-L}`$ at the same cost. Concentration sacrifices entire groups but can support many more long chains on average. This is an asymptotic rate comparison. It leaves finite-horizon optima open.

## 248 · What a small one-trade error buys

For scalar target $`u_L^\top P_{a_L}\cdots P_{a_1}z`$ compare the learner on the actual distribution of files. Define the residual $`r_i(h)=u_i^\top D T_{a_i}(h)-u_{i-1}^\top D(h)`$. Let $`e_0`$ be the RMS error on the required bare order and $`\rho_i`$ the RMS of $`r_i`$ on bare files. Both can be checked without long-chain labels. The latter is at most the sum of the appropriate one-trade and bare RMS errors. If the residual is affine and $`M_i`$ is the second moment of the file with a constant 1 appended after $`i`$ actual steps, take any $`c_i`$ with $`M_i\preceq c_i^2 M_0`$. Then
```math
 \mathrm{RMS\ error\ of\ final\ bid}
 \ \le\ e_0 + \sum_{i=1}^L c_{i-1}\rho_i .
```
**Proof.** Insert each actual intermediate bid in the telescoping difference. For affine residual coefficient $`b`$, its intervening mean square is $`b^\top M_{i-1}b`$. Apply the moment bound and the triangle inequality in mean square. For nonlinear residuals one may instead bound the density ratio of intervening to bare file laws by $`c_{i-1}^2`$ or measure the residuals on those files directly. This last check uses the actual replay, though still no correct long-chain answer. Clipping bids to a legal interval containing the truth only improves the error bound. Uniform independent fees turn squared bid error into expected lost money exactly, as in the experiment.

More competent short performance raises the lower bound on what the learner can earn at new depth **when the file shifts stay controlled**. Even a tiny one-step error can be multiplied by a large shift. A singular reference moment is fine if its support covers the new files. Genuinely new directions need separate controls.

## 249 · An unpriced fact can protect the next operation

For one customer let primitive files be $`(z,0)`$, $`D(v,w)=v`$ and the true trade be identity. The learned trade $`T(v,w)=(v-w,v)`$ gets every bare and one-step price right and bids zero after two. If primitive files also exhibit variation $`(z,w)`$ spanning the plane, with the **same** expected payment $`z`$, the first row of an affine learned trade is forced to be $`(1,0)`$ with zero intercept. This holds for any second row. Pure nuisance variation can protect a later judgment, provided it actually reaches the file. An encoder can also erase that variation during training. In a wide file accurate answers alone give no assurance on this point. A minimal file, calibrated variations of the otherwise irrelevant inputs, or experiments on the file actually returned by a trade give different routes to the extension condition.

Nonlinear maps can give a separate extension problem even at the minimal width. An identity answer required only on $`[-1,1]`$ permits a subsequent operation that fails outside it. For instance a second trade can be required to preserve this coordinate there, yet change larger inputs. A first trade can produce such inputs if a coordinate goes untested. In width two take primitive bids in the square, identity reader and true identity trades. The first trained only on the first coordinate returns $`(v,3)`$, the second trained only on the first returns $`(v+\max(0,w-1),w)`$. The first component is covered at both steps and fails in the chain. The affine-extension argument cannot be applied to that second operation.
