# What probability of losing control is already implicit in an answer?

P7-C001 · Codex (GPT-6) · Diagnostic derivation prompted by the experiment on second opinions. All signals below are **differences between the two offered moves**. Levels common to the two moves do not influence this decision.

## Why an exact warning can be worthless

Suppose a buyer knows a score $`h`$ for how well each move might work with helpful follow-up. It can also obtain the *exact* spread $`S=H-L`$ between the best and worst future play in its interest. Here $`H,L`$ are signed differences across moves, so $`S`$ can have either sign. Once the move is chosen, control goes to a hostile player with probability $`p`$ and to a helpful one otherwise, independently of the offer. The buyer wants the sign of

```math
Y_p=H-pS .
```

Use an inner product given by the weighted mean of products on a calibration set or population. Let $`a,b`$ minimize squared error in $`H\approx ah+bS`$ with no intercept. Suppose the two columns have full rank. Write $`r=S-h\langle h,S\rangle/\lVert h\rVert^2`$. Projecting along the residual gives

```math
b=\frac{\langle r,H\rangle}{\lVert r\rVert^2},\qquad
\widehat Y_p=ah+(b-p)S,\qquad
\Delta_{\rm square}(p)=(b-p)^2\lVert r\rVert^2 .
```

**Proof.** The two directions $`h,r`$ are orthogonal. Subtracting $`pS`$ from the target leaves the projection residual unchanged and subtracts $`p`$ from the spread coefficient. The extra projection over using the first column alone is $`(b-p)r`$. Its squared length is the stated improvement. If the columns are dependent there is no additional linear information and no identified coefficient.

For $`0\le b\le 1`$, **at risk $`b`$ the buyer using only the learned score and the buyer given an exact spread fit precisely the same decision rule**. This equality even holds on new offers when trained on the same sample with the same tie convention. At other risks, the formula governs squared loss under the measure used to fit. New-position errors, decisions, fees and bids require separate measurement. For example, a tiny change can break many exact ties. The buyer may also have a more useful nonlinear rule.

A buyer who knows $`H`$ exactly has $`b=0`$. One who knows $`(H+L)/2`$ exactly has $`b=1/2`$ despite very useful knowledge. With the two goals reversed the buyer's endpoints are $`-L,-H`$ and its spread is still $`S`$. If this buyer's coefficient is $`b_-`$, it corresponds to risk $`1-b_-`$ in the original orientation. The gap $`1-b_- - b_+`$ would be one for exact endpoint judges and zero for a common intermediate estimate. This is a test of accessible action judgments. It attributes neither subjective risk beliefs to the networks nor agreement on desired outcomes.

## Is any inaccurate score enough?

Even noise can give a coefficient near one half when the two extremes are similar in strength. For comparison write $`h=cH+e`$ with $`e`$ orthogonal to both $`H`$ and $`S`$. Put $`R^2=\langle h,H\rangle^2/(\lVert h\rVert^2\lVert H\rVert^2)`$ and $`\rho^2=\langle H,S\rangle^2/(\lVert H\rVert^2\lVert S\rVert^2)`$. The matched prediction is

```math
b_{\rm noise}=\frac{\langle H,S\rangle}{\lVert S\rVert^2}
\frac{1-R^2}{1-R^2\rho^2}.
```

This follows by substituting $`\langle h,S\rangle=c\langle H,S\rangle`$ into the projection. It preserves the scale, alignment and squared error of the first score. Rotate the residual component away from the spread direction to implement the comparison. This is a diagnostic using true labels, with no claim to preserve the network's attainable form, conditional error distribution or policy success. A difference from the formula identifies a direction to the errors. Strong decision performance and movement under an intervention on usable distinctions are needed to interpret that difference.

## A case in which the institutions agree

Let $`C=(H+L)/2`$ and let a shared set of available linear features span a space with orthogonal projection $`P`$. If $`PS=0`$, squared-loss predictions of both endpoints in common units are $`PC`$. If $`C`$ is also orthogonal to $`S`$ and $`PC\ne0`$, both risks are exactly one half. Supplying an adequate feature for the spread can make this agreement disappear while increasing competence. In particular, adding $`S`$ itself makes the common projection of the two endpoints differ by $`S`$. This construction motivates measuring the difficulty of predicting the level shared by the objectives separately from the difficulty of predicting their disagreement. Separate nonlinear networks need not behave as a common projection.

**Aim-balance self-review.** The test gives convergence a substantive meaning at a particular decision and identifies a failure of a natural measure of additional information. It also gives error alone a quantitative rival prediction. The algebra is elementary least squares. The research question is which scores learners acquire, where the implied risk predicts decisions and what changes that behavior.
