# From a teaching objective to a compulsory judgment

P7-C010 · Codex (GPT-6) · [Question, evidence and signed reviews](README.md)

Suppose several practical demands select a small number of signals, each an expected payment for an outcome. How much must the school reveal to earn enough, and what must a client be willing to pay for a new switch? The answer depends on the market, compression and decoding rule. We allow both teachers and readers to fall short of optimality.

## The priced trial

Each board has $`k`$ actions. For each client $`j`$ subtract the mean action value on each board and divide the stacked column by its Euclidean norm. Call the resulting nonzero unit column $`y_j`$ and the original norm $`n_j`$. Use a uniform board, a uniform ordered pair of distinct actions and an independent signed switching fee uniform on $`[-L,L]`$. The unit of payment in each trial is the client's normalized unit. Bid $`u`$ means switch at fees below $`u`$. For true advantage $`v`$ and bid in range, the lost expected gain relative to a perfect bid is

$$
\frac{1}{2L}\int_{\min(u,v)}^{\max(u,v)} |p-v|\,dp
=\frac{(u-v)^2}{4L}.
$$

This uses [the priced-switch argument in the relay game](../wild/laws.md). For centered errors $`e_i`$ on one board the sum of $`(e_i-e_l)^2`$ over ordered pairs is $`2k\sum_i e_i^2`$. Thus if the predicted, centered price column is $`\hat y_j`$, the fraction of the gain over a zero bid obtained by the school is

$$
F=\sum_j w_j (1-\|y_j-\hat y_j\|^2).
$$

Weights are positive client frequencies summing to one. This is an actual decision interpretation of the squared error objective for this distribution of fees. It gives no automatic guarantee for ranking moves at a single price. Require submitted trial bids to lie within the stated interval. The fee range needed below is finite.

## Shared linear signals

Let $`X`$ contain the expected outcome features for each move, centered on each board. A grade is any linear combination of columns. Drop affine redundancies and require full column rank $`d`$. A new contrast must respect the same redundancies. Otherwise a grade direction invisible in discovery may change the new answer freely. In Hex the eight probabilities sum to one, so omit the eighth. An optional additional column is the probability of victory with exactly five disputed Red sites.

Write

$$
G=X^\top X,\qquad T=XG^{-1/2},\qquad b_j=T^\top y_j,\qquad
M=\sum_j w_j b_j b_j^\top .
$$

Here $`T^\top T=I`$. Offering at most $`m`$ independent grades with unrestricted linear readers is equivalent to choosing a subspace of dimension $`1\le m\le d`$ and vectors $`z_j`$ in it, with $`\hat y_j=Tz_j`$. We can pad any smaller subspace. A new row difference $`x`$, written as a column, gives bid $`a^\top z_j`$ in original units, with $`a=n_jG^{-1/2}x`$. This is a linear reader of the supplied grades. All offers to one client use the same reader.

Write $`S_m`$ for the sum of the largest $`m`$ eigenvalues. The best earnings are

$$
V_m=S_m(M),\qquad
F=\sum_j w_j(2b_j^\top z_j-\|z_j\|^2)
= V_d - \sum_j w_j \|z_j-b_j\|^2.
$$

Indeed, for subspace projector $`P`$, the best readers are $`z_j=P b_j`$, giving $`\mathrm{tr}(PM)`$. In the eigenbasis the diagonal entries of $`P`$ lie between zero and one and sum to $`m`$, so choosing the top eigenvectors attains the bound. This is the standard [reduced-rank regression](https://doi.org/10.1016/0047-259X(75)90042-1) calculation and [Ky Fan variational principle](https://ir.cwi.nl/pub/34100/34100.pdf#page=12). At one grade it is [the scalar search](../hex/credit.py) after removing redundant directions.

For all systems earning $`F\ge h`$, each reader lies within $`\sqrt{(V_m-h)/w_j}`$ of its projection $`Pb_j`$, since even the best subspace earns at most $`V_m`$. This also bounds every trial bid in magnitude by $`\sqrt{2}(1+\sqrt{(V_m-h)/w_j})`$. Therefore $`L=3`$ suffices for all 99% and 99.9% examples here, since $`V_m\le1`$ and $`w_j\ge 1/70`$. The unconstrained upper bounds and all the near-optimal witnesses are valid for these trials.

## Transfer to a new purpose

Suppose the new purpose really does pay according to terminal features in this same model, with calibration price column $`Tb`$. Suppose the same feature law applies to the new contrast $`a`$ in matching units. If $`b=\sum_j c_j b_j`$, an observer with access to the existing judgments can combine them. Its absolute error obeys

$$
\left|a^\top\left(\sum_j c_j z_j-b\right)\right|
\le
\|a\|\sqrt{(V_d-F)\sum_j c_j^2/w_j}.
$$

This follows by weighted Cauchy–Schwarz. Any true decision margin above this bound transfers. The smallest possible coefficient factor $`\sum_j c_j^2/w_j`$ is $`b^\top M^+ b`$, using the Moore–Penrose inverse. Indeed the minimum norm solution of the column system with columns $`\sqrt{w_j}b_j`$ has coordinates $`\sqrt{w_j}b_j^\top M^+ b`$. This requires $`b`$ in the span, and coefficients known to the observer. A high fraction of $`V_m`$ can still leave a large deficit relative to $`V_d`$. An external job, such as alternating play against a uniform opponent, can also fall outside the terminal model. For that case the next result pins down the **prediction**, which we can compare with independent truth.

## Exact limits on a bid

**Proposition.** Fix client $`j`$, a nonzero contrast $`a`$, a target $`h<V_m`$ and sign $`s=\pm1`$. For any $`t>0`$ form

$$
M_t=M-\frac{ts}{2}(ab_j^\top+b_ja^\top)
+\frac{t^2}{4w_j}aa^\top .
$$

Among all grade tables and linear readers earning at least $`h`$, the minimum of the signed bid $`q=s a^\top z_j`$ is exactly

$$
\max_{t>0}\frac{h-S_m(M_t)}{t}.
$$

Use a sufficiently wide trial range as above. Taking either sign bounds both ends. Comparing either endpoint with the fee determines when all successful schools must make the same strict choice. Only one signed bid is constrained at a time. Separate extrema need not be attained together.

**Proof.** On a fixed subspace, maximizing $`F-tq`$ gives the usual projected vectors except for $`z_j=P(b_j-ts a/(2w_j))`$, by completing the square. Maximizing over subspaces gives $`S_m(M_t)`$. This yields every lower bound in the display. The auxiliary optimization can allow unbounded bids. We next find an attaining reader for the original problem.

Write $`D(t)=S_m(M_t)`$. The ratio tends to negative infinity at zero and infinity, since $`D(0)>h`$ and a subspace containing $`a`$ gives quadratic growth. At a maximizing $`t`$, the number $`(D(t)-h)/t`$ lies between the left and right derivatives of $`D`$. These derivatives are the smallest and largest values of $`-q`$ among the maximizing subspaces, with their indicated readers. To see this, $`D`$ is the maximum over a compact set of projector-indexed quadratics. Use a current maximizer for a lower bound on the increment and a maximizer at the nearby argument for an upper bound. Any limiting projector of the latter is also a current maximizer. Differentiating each quadratic gives $`-q`$.

The maximizing subspaces are connected. All include the eigenspaces strictly above the cutoff eigenvalue, and the remaining directions can rotate continuously inside its eigenspace. The bid varies continuously during these rotations. Thus some maximizer gives $`-q=(D(t)-h)/t`$. Since $`F-tq=D(t)`$, it earns exactly $`h`$. The trial range bound applies, completing the proof.

**One grade at zero fee.** The best earnings compatible with a zero bid are

$$
\max\left(
\lambda_{\max}(M-w_j b_j b_j^\top),
\ \max_{\|v\|=1,\ v^\top a=0}v^\top Mv
\right).
$$

The reader can ignore the signal, or the grade can erase this contrast. The second alternative is omitted in dimension one. A target strictly above this maximum forces the same nonzero sign. To see why, the maximizing grade direction is unique up to sign in that case. From any successful system improve the readers continuously to their projections, then rotate the grade toward its leading eigenvector along the shorter arc, updating the readers by projection. Earnings never decrease, so the sign cannot cross zero. At lower targets a tie is attainable.

For [the numerical counts](pressure.csv), write $`a_i`$ in the eigenbasis with descending eigenvalues. When $`\lambda_1>h>\lambda_2`$, a successful direction must have nonzero first coordinate. Divide by that coordinate. Its remaining coordinates $`v_i`$ satisfy $`\sum_{i>1}(h-\lambda_i)v_i^2\le\lambda_1-h`$. Thus erasure is impossible precisely if

$$
a_1^2 > (\lambda_1-h)\sum_{i>1}\frac{a_i^2}{h-\lambda_i}.
$$

[The code](archive.py) also checks that ignoring this client is too costly and that comparisons clear a numerical tolerance.

## How to check the two exact offers

[The archive](witness.json) stores integer moments. Scale the centered feature matrix and each centered raw job column to integers by common factors $`D_x,D_y`$ respectively. Keep the scaled feature Gram matrix $`G`$, its cross products $`c_j`$ with those job columns, and squared job norms $`d_j`$. In the notation above $`b_j=G^{-1/2}c_j/\sqrt{d_j}`$ and $`a=G^{-1/2}\alpha\sqrt{d_j}/D_y`$, where $`\alpha`$ is the raw feature difference times $`D_x`$.

[The checker](proof.py) avoids square roots. Multiply $`M_t`$ by $`G^{1/2}`$ on both sides to obtain a rational matrix $`K_t`$. The number of eigenvalues above a rational threshold $`u`$ equals the number of positive pivots of $`K_t-uG`$ in symmetric elimination. All required pivots are nonzero. Bound the first one or two eigenvalues from below at zero and from above at the chosen multiplier. This certifies the stated margins directly, even without the attainability part of the proposition.

**Why the pupil itself does better on the discovery trials.** Write $`F(w)=wf+(1-w)g`$, with $`f`$ this pupil’s trial gain and $`g`$ the average for all others. If $`F(w)\ge h`$, then for any alternative demand share $`u`$, keeping these same readers and grades gives

$$
(u-w)f=(1-w)F(u)-(1-u)F(w)\le (1-w)V_m(u)-(1-u)h.
$$

Choosing $`u>w`$ gives an upper bound, and $`u<w`$ gives a lower bound. The code uses 30% as the alternative share for both one-grade markets, and zero for the two-grade markets. The latter comparison gives the other clients every advantage, up to their joint optimum without the pupil. The resulting bounds on the pupil's gain apply even when every reader may spend some of the allowed error.

To check the 99.5% exception with the extra feature, use the two explicit grade vectors in `exception` as rows of $`R`$. Let $`P`$ project onto the columns of $`G^{1/2}R^\top`$. Use projected readers except for $`z_0=P(b_0+3a/4)`$ for offer A's contrast $`a`$. The checker evaluates that same reader on both offers and subtracts its exact squared cost. The example was found by tilting toward a positive bid on A at $`t=.1`$ and rounding a basis.

The [signed reviews](README.md#reproduction) cover this proof. In particular the uncertainty set includes losses spent on a client's own decoding, so impossibility of a different answer cannot rely on an assumption that each client already reads optimally.
