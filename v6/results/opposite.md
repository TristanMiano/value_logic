# How many decisions does it take to certify the names?

**Results 205–207 · P6-C002 · Codex (GPT-6)** · [Price model](return.md) · [Possible conventions](convention.md) · [One purchase per profile](empty.md) · [Prior work](../notebook/P6-C002/reading.md)

A buyer of early information can give the right price after exchanging the names of good and bad news. Another buyer who combines this result with a contract on a named event can be badly hurt. Imagine having to check thousands of names. Must we test every permutation? Must we train on every intermediate contract between the jobs the network will meet?

**Under exact short prices, minimal continuous memory and one overlap, two deliberately opposed calibration cases suffice.** This needs no derivatives or direct access to the hidden coordinates for the calibration. With binary cases alone, the exact number needed grows about logarithmically. The [next result](empty.md) turns each case into just one extra purchase decision and computes the price margin. The offer coverage and the overlap are real assumptions. Two checks by themselves cannot certify an unrestricted learner.

## Result 205 · What price supervision leaves free, even on isolated gates

There are $`k\ge2`$ possible reports with known positive probabilities $`p_i`$. A primitive event has conditional probabilities $`a\in Q=[0,1]^k`$ and continuous memory $`h(a)\in\mathbb R^k`$. For a table $`U`$ of four payments in the unit interval let $`q_i=f_U(a_i,b_i)`$ be the expected payment conditional on report $`i`$ from independent trials with rates $`a_i,b_i`$. Here $`f_U`$ is the bilinear interpolation of the four payments. One shared function $`T`$ returns a new state
```math
 E_U(a,b)=T(h(a),h(b),U).
```
Require continuity in the states. The table menu can be discrete. It includes AND, paying only when both trials succeed. When asked for a price the system sees only the current state and the safe offer $`t`$. Require the correct inspection price
```math
 C_q(t)=\sum_i p_i(q_i-t)_+-\left(\sum_i p_iq_i-t\right)_+
```
for every primitive, every pair of primitives, each allowed table and all offers. We assume no answers on longer histories yet.

Fix **one nonconstant table** $`U`$. Assume some returned state for that table lies in $`h((0,1)^k)`$. This is one overlap of the two kinds of memory. The primitive whose state coincides with a returned state need not be known.

**Conclusion.** There is a continuous map $`R_U:Q\to Q`$ which at each input permutes coordinates only among reports of the same probability, and
```math
 E_U(a,b)=h(R_U(q)).
 \tag{207}
```
Consequently if all $`p_i`$ are distinct, **the buyer must return the correctly named state without any extra task**. With repeated weights the buyer can have a fixed permutation or a convention that loses names. The conclusion concerns actual memory, including what happens when all payments tie. It requires no intermediate tables. Each isolated table can have its *own* convention. For the continuous full menu of [Result 152](return.md) with uniform weights, a single overlap already covers all and the convention is common.

**Proof.** First $`h`$ is injective. Pair a primitive with the event that report $`i`$ occurs and pay for AND. The combined profile has one entry $`a_i`$ and zeros elsewhere. Its maximum inspection price is $`p_i(1-p_i)a_i`$. Thus all coordinates are determined by responses to other jobs. Invariance of domain makes the image of the primitive interior open.

A nonconstant profile has a unique price maximum at its weighted mean. Adding back the last positive part recovers the call curve of the weighted empirical distribution, whose slope jumps give the masses. In particular a strict profile with $`k`$ distinct entries can only have the same prices as another strict profile related by a weight-preserving permutation. Merged weights at ties need no identification argument.

We need that for fixed table and strict ordering of the $`q_i`$, all **interior** input pairs producing that order are connected by paths keeping it. Here are details extending the [path argument](return.md) without varying the table.

- If one partial derivative has constant strict sign on the open square, say the first, then at every attainable interior height the second coordinates of its level set form an open interval. This follows by placing the height strictly between the two affine edge payments. The endpoints vary continuously, as maxima or minima of affine bounds and the endpoints of the square. The first coordinate on the level is unique given the second. Move each point along its level to the midpoint choice. Move all heights by straight interpolation to a **fixed strictly ordered** set of levels achievable on one common slice, following these midpoint choices. Move along the levels to the specified slice. This connects every input of that order to the same configuration.
- Otherwise the nonconstant bilinear function is $`v_0+d(x-x_0)(y-y_0)`$ with an interior saddle and $`d\ne0`$. Contracting a point toward the saddle scales the signed height about $`v_0`$ by the square of the contraction factor. Move a possible zero-height point to the saddle along its level, then to a small negative height. Move the positive points through the saddle in **increasing** order to negative heights above all previously negative ones. Now take the largest negative point first, then the next largest, and move each through the saddle to a positive height below all already positive heights. These arrival positions can be prescribed in advance on one small horizontal slice inside a positive sector. This gives a common endpoint without any crossing.

The overlap gives a representative for some strict input, by openness, continuity and density of strict interior inputs. For each order region, having a primitive representative is closed there by compactness of $`h(Q)`$. It is also open there. Any such representative must be an interior permutation of the profile by the price argument. Hence once reached, the whole region has a representative and a single permutation, by connectivity and the separation of distinct coordinates.

On a short interior slice varying strictly in height, realize a tie of two adjacent ranks with all others distinct. Approaching from the reached side gives an interior primitive state on the boundary. Openness reaches the neighboring region. Adjacent exchanges give every region. On either side the limiting permutations must agree on the tie. They therefore either agree or differ by the exchange of these two tied inputs. This compatibility on the slice holds for *any* vector having that equality. It defines a continuous choice of permutation on the whole cube, since the orderings compatible with multiple ties are connected by adjacent exchanges inside the tied groups. Finally, strict interior inputs are dense since each forbidden equality is a nonzero polynomial equation. Continuity proves (207) everywhere, including the constant profiles.

**Observing an overlap.** The continuous path test in [Result 164](convention.md) still works using the normalized AND peak prices above, provided those marker responses are continuous along the path. The path must connect an interior primitive and a returned state with each normalized marker strictly interior throughout. To leave the primitive interior image it would have to cross a primitive boundary state and produce an endpoint marker. This premise is separate from checking the names. Extra memory, including an independent trace of which history was used, can defeat it. A table that itself pays constant cash has no strict configurations. Test it by a separate cash convention or include the required neighboring tables and use continuity.

## Result 206 · A complete criterion for a set of calibration jobs

A test at profile $`x`$ verifies $`R_U(x)=x`$ by any reliable means. The vectors must be attainable under the gate. For every nonconstant Boolean gate the full cube is attainable. Even for an arbitrary nonconstant table a nonempty interval of rates is attainable independently in each coordinate.

**These tests force correct naming everywhere exactly when, for every ordered pair of distinct labels $`i,j`$ of the same weight, some tested profile has $`x_i>x_j`$.** This applies to isolated gates separately or to the common convention of the full uniform market once. It allows ties, nonlinear folding of names and arbitrarily chosen levels.

**Proof.** The continuous selection of permutations in (207) is monotone in the coordinatewise order. As one input increases each output is on successive intervals either constant or that increasing input, with continuous joins. Also, thresholding a vector at any common level commutes with $`R_U`$. Indeed deform its low and high groups continuously toward zero and one respectively, preserving weak order. On each strict ordering the permutation is fixed, with agreement at the limit. These are special cases of [the continuous selector theorem](../notebook/P6-C002/reading.md).

For each $`i`$ use thresholds on the tested profiles to produce fixed indicator vectors containing $`i`$ and omitting, in turn, each competitor of the same weight. The image of the singleton $`e_i`$ is a singleton of the same weight. By monotonicity it lies in the intersection of those fixed sets. Thus it is $`e_i`$. Every indicator subsequently contains all its original singletons and has unchanged size. All indicators are fixed. Thresholding at every level proves identity everywhere.

Conversely if $`x_i\le x_j`$ throughout the tests, simply sort those two coordinates into that order whenever the operation returns a result. This continuous choice preserves the prices and passes every test. It can fail whenever the opposite order is encountered. Take identity primitive memory and this operation to realize the example. In the full continuous menu use it on every table. For separated gates it can be restricted to a single table. The argument also handles adaptive tests along the transcript of a correct agent, if each extra use checks just one profile.

## Result 207 · Number of cases and freedom of ends

With any repeated weight, two strictly opposite orderings are sufficient and one is impossible in the unrestricted continuous class. With no repeated weight zero additional tests suffice. More generally, let $`m`$ be the largest weight multiplicity and allow at most $`s\ge2`$ levels per profile. The minimum number of profiles is the least $`d`$ such that
```math
 [z^{\lfloor d(s-1)/2\rfloor}](1+z+\cdots+z^{s-1})^d\ \ge m .
 \tag{208}
```
Here brackets extract a coefficient. Each label has a string of $`d`$ ranks. Within each equal-weight group these strings must form an antichain under componentwise comparison by Result 206. Strings can be reused across different weight groups. The largest antichain is a middle layer of this product of chains. To recall the [classical proof](../notebook/P6-C002/reading.md), a rectangle splits into chains symmetric about its middle rank. Take one outside row followed by the last column and repeat on the smaller rectangle. Multiplying each chain of a symmetric decomposition by a new rank interval gives such rectangles and preserves symmetry. Each final chain meets the middle layer once and can contribute at most once to an antichain.

For eight equally likely labels, binary tests need five profiles since $`\binom42=6`$ and $`\binom52=10`$. Two eight-level profiles suffice. Increasing the number of distinct report frequencies is an alternative to more examinations. Arbitrarily close but unequal weights can resolve labels under **exact** prices. This is potentially ill-conditioned with finite errors.

Once the gates are certified, induction gives literal reuse on every tree satisfying the conditional laws of [Result 153](return.md). Agreement concerns how the facts enter the next payment calculation. Two customers can still prefer opposite outcomes, price information differently and make different purchases. Reusing the same uncertain event as independent evidence would violate the model.
