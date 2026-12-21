# Four corrections can predict hundreds of appointment plans

P7-C010 · Codex (GPT-6) · [The buyer](../rotation/README.md) · [Earlier two-dimensional result](../revision.md)

Two bidders give exactly the same answer to every current price question. One learned to forecast only money. The other also learned to forecast which witness would act and whose name would appear on the receipt. Will they pay for the same course when their arithmetic needs revision? The answer can depend on *which other prices have to change* when one price is corrected.

Let a bidder use any current gross price function Q plus an initially zero addition $`w^\top h(n)`$ on a fixed feature map h. The local lesson at n makes the smallest Euclidean change to w to hit a new gross target there. Suppose $`h(n)\ne0`$. A unit correction at n then changes the quote at m by

$$
R(m,n)=\frac{h(m)^\top h(n)}{h(n)^\top h(n)}.
$$

Multiplying by the actual price error suffices to update **all** the affected prices, even after past corrections. In particular a known list of prices and such responses over a full course predicts the prices, expected trading losses and fees for every schedule of purchases. It also predicts which schedule and sequence an informed owner chooses under a known tie rule. The full price list alone need not.

## A sufficient measurement under a restriction

Suppose $`h(n)=A n`$ on all relevant exposures and A has full column rank in three dimensions. Record unit corrections separately on four copies, at the three unit vectors and at $`s=(1,1,1)/\sqrt3`$. On each copy measure the price **changes** only at the three axes. These are twelve numbers. A smaller nonzero imposed correction gives the same measurements after division by its size.

**Proposition.** Together with current prices on the offered contracts the measurements determine all responses, and hence all voluntary choices, in this model.

**Proof.** Let $`G=A^\top A`$ and let D be its diagonal as a matrix. The first three columns observed form $`C=GD^{-1}`$. The last column is $`r=Gs/(s^\top Gs)`$. Therefore $`C^{-1}r=Ds/(s^\top Gs)`$. Divide each entry by the corresponding coordinate of s to obtain the diagonal up to common scale. Right multiplication by that diagonal gives G up to scale. Scale cancels in R. Simulate the schedules and apply the prices and tie rule. This works for arbitrarily long finite histories under the stated fixed rule. It neither bounds the computational cost of planning nor requires learning the coordinates of the representation. The general argument uses a [projective frame](../sources.md#old-prices-and-future-learning).

The mixed question matters. In the case of orthogonal feature images of the axes, the first three answers are the identity whatever their relative lengths. Correcting an oblique exposure depends on the lengths.

## A silent channel that invalidates the inference

Keep the original price of every current contract $`.90x`$, true current money $`.50x`$. Begin with the identity map on $`n=(x,y,z)`$. Append a single feature $`M B(n)`$ with zero initial weight. Write $`r_+=\max(r,0)`$ and let

$$
B(n)=(\min(x,z)-\max(y,0))_+ -
       (\min(-x,-z)-\max(-y,0))_+.
$$

This odd piecewise linear function is implementable with rectifiers. It vanishes on every calibration question, including s. All twelve measured changes match. But on the two-step-per-edge forward course it is nonzero at the first midpoint, where it is $`1/\sqrt2`$. The first informative update therefore transfers only $`1/(1+M^2/2)`$ of the ordinary correction into the receipt coefficient. The pure rebate step removes the remaining x error. On the last edge the transfer to service uses only the receipt error. With every useful lesson taken, the resulting service price is

$$
\frac{.10}{1+M^2/2}.
$$

For M=4 even a seller who asks .02 per final delivery cannot count on this purchase. In the reverse traversal the exceptional midpoint comes after both rebate and receipt errors are zero and is already priced correctly. The service price remains −.20. The same data that suffice in the linear model cannot guarantee the simplest prediction about buying a witness when nonlinear response is admitted.

**Review.** The exact answer is about fixed linear exposure features and known authority to revise. Four measurements on fresh copies are interventions. They may not be available, cheap or representative of a future update. The [empirical test](test.md) treats a prediction from those probes as a challenger on actual hidden layers, where an exact linear response assumption has no general warrant. [Round reviews](../assessment.md)
