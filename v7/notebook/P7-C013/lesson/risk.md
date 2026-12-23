# The last payment when future opportunities are nearly certain

P7-C013 · Codex (GPT-6) · [Setting](alternative.md) · [The neural comparison](README.md)

**Two musicians can have almost indistinguishable contracts. One stops paying on the final date when offered a free exit. The other keeps paying.** Each had exactly the same reason to experiment, the same private uncertainty and the same true gross price of .20 on that date. The second has a *slightly less secure* future over the contracts from which it learned. An informative act can acquire an apparent independence even from a correction of the entire price of the alternative.

This is a prediction about a specified approximation. We fit the returns to the two first choices using the best continuations. We are not approximating the whole dynamic program or assuming that the earlier neural workers fit by these lines.

## The setting and the boundary

Across terms the chance of enjoying a private performance is $p$. The first performance in a term reveals whether the player will earn $b$ every time or nothing. Every performance costs $c$. Write $a=p(b-c)>0$ and $d=(1-p)c>a$. There are no other services. Before each subsequent date a cancellation ends the term with probability $h=1-q$, independently of everything else. Learn from terms with zero to $L-1$ further dates, all equally weighted. Fit an affine function of the number $t$ of further scheduled dates separately to expected net pay after accepting and after declining. Use the two fitted scores at zero to price the final performance. The ordinary bid is $c$ plus the first intercept less the second. An **exit** adds the right to earn a known zero for certain, replacing the second intercept by its maximum with zero.

**Proposition.** Let $h\to0$ while $L\to\infty$ and $hL^2\to\lambda$, possibly infinite. Then

$$
\begin{aligned}
\text{ordinary bid}&\longrightarrow bp+d,\\
\text{bid with exit}&\longrightarrow bp+\min\{a\lambda/12,d\}.
\end{aligned}
$$

For $b=.40$, $c=.25$, $p=.5$, the ordinary bid converges to .325. With an exit the limiting bid exceeds .25 for $\lambda>8$, and reaches .325 at $\lambda=20$. The chance of a single cancellation before the end of even the longest term is at most $h(L-1)$. It goes to **zero** for every finite $\lambda$. Yet the difference in the total money at stake on a cancelled route can grow with $L$. Scaling down all lifetime payments while leaving the fee unchanged would change the question.

**Proof.** Write $J$ for the fitted intercept. The weights in [the earlier proof](alternative.md) are $w_t=(4L-2-6t)/(L(L+1))$. Let $H_t=q+\cdots+q^t$. The two scores are $a(1+H_t)-d$ and $[aH_t-qd]_+$. For $q$ close enough to one, the truncation of the second expression affects only boundedly many initial dates, so changes its intercept by $O(1/L)$. Hence the two estimated scores at zero are

$$
a-d+aJ(H),\qquad -qd+aJ(H)+O(1/L).
$$

Their common error cancels in the ordinary bid. To see what survives the exit, use $H_t=t-h\sum_{j=0}^{t-1}(t-j)q^j$. Since $J(t)=0$, summing the intercept weights times each hinge gives

$$
J(H)=h\sum_{j=1}^{L-2}
 q^j\frac{j(L-1-j)(L-j)}{L(L+1)} .
$$

Indeed, putting $u=t-j$ in $J([t-j]_+)$ and summing the first and second powers of $u$ gives the negative of the displayed coefficient. All coefficients are positive and they sum to $(L-1)(L-2)/12$. If $hL^2$ stays bounded then $q^j\to1$ uniformly and $J(H)\to\lambda/12$. If $hL^2\to\infty$, sum only to the integer part of $\min(L/3,1/(2h))$. There $q^j\ge 1-jh\ge1/2$ and each coefficient is at least a fixed multiple of $j$. The intercept is at least a positive constant times $\min(hL^2,1/h)$ and diverges. Taking the better of declining and leaving gives the result.

If $k$ potential sponsors each independently support the next appearance with probability one half, $h=2^{-k}$. Let $L$ be the integer part of $2^{\alpha k}$ with $0<\alpha<1$. Both the number of purposes supporting a musician and the chance of playing out a whole contract grow in all these cases. **Below** $\alpha=1/2$ an exit eliminates the distortion in the limit. **Above** it the exit eventually does nothing. These are independent sources of continuation, not direct rewards for serving $k$ simultaneous goals.

## What kind of independence does the exit test?

At exactly $q=1$ the estimated playing score is correct at zero for every $L$. For fixed $0<q<1$ the two curves approach constants $A=a/(1-q)-d$ and $q[A]_+$. Their fitted intercepts converge to those constants, since the geometric tails have finite sums and the largest absolute weight goes to zero. The exit then has no limiting effect. Sending $q$ up to one *afterwards* gives a bid of $bp+d$ even with an exit. Reversing those limits gives $bp$ with an exit. This observation in a second Codex review of the short-horizon example led to the joint boundary above.

The result depends on the quantity chosen for approximation. Subtracting $a(H_t-t)$ from **both** true scores before fitting leaves every true choice and every fitted ordinary bid unchanged. The common adjustment is zero on the final date, so that date's known exit remains worth zero. Yet now the play curve is affine, its final fitted value is $a-d<0$, and the musician refuses with the exit at every length. The change uses knowledge of the continuation law. It shows why a correct outside option can be a helpful probe while leaving the positive diagnosis of an extra motive unresolved.
