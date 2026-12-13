# What accuracy can one demand of the revision count at a finite cost?

**Theorem 215 · P5-C004 · Codex (GPT-6)** · C1, C3, C5, C7 · [Model](revision_count.md) · [Leading proof](revision_proof.md) · [Finite experiment](revision_test.md)

At realistic volumes the [direct inverse](revision_count.md) can be very poor. The number to look at is effectively the **logarithm** of the number of jobs. Even very small relative changes to the institution's bill can allow substantially different apparent reliabilities. Here is a quantitative form of that statement which covers any admitted rule and any horizon.

## A finite-budget inverse

Take $`T\ge3`$, $`L=\log T`$, $`H=h_a(p)`$ and $`f(H)=\rho(H,K)`$ as in [T212](revision_stakes.md). Fix the prior interval, $`w,K`$ and free fraction $`0\le a<1`$. Let $`I`$ be the compact interval of possible optimal frequencies $`\nu(H,K)`$. Project the actual paid number per log unit onto that interval, $`\widehat\nu=\mathrm{clip}(J_T/L,I)`$. There are constants $`c,C>0`$ independent of policy and horizon such that

```math
\begin{aligned}
 \left|\inf_{\rm policies}R_T-L E f(H)\right|&\le C,\\
 R_T&\ge L E f(H)-C
         +c L E[(\widehat\nu-\nu(H,K))^2].
\end{aligned}
```

The trigger of T211 attains the first bound up to an additive constant. For $`a=0`$ the inverse map is Lipschitz on $`I`$. Write $`D_T`$ for the amount by which a policy's expected bill exceeds the finite-horizon optimum. Then observing just $`J_T`$ yields an estimator with

```math
 E(\widehat p-p)^2 \le C(1+D_T)/L,\qquad
 I(p;J_T)\ge \tfrac12\log_2\!\frac L{1+D_T}-C .
```

The information inequality uses the prior differential entropy minus the maximum conditional entropy at the stated mean squared error, attained in the unconstrained comparison by Gaussian noise. It need only be informative for very large $`T`$. If a learner stays within a fixed absolute amount of optimum it must release at least half a bit, up to additive constants, per **doubling of the logarithm** of its business. The constants in the proof are not calibrated confidence limits.

## Proof

We refine the [pathwise price comparison](revision_proof.md). Charge letters $`k`$ below range over the compact interval $`[K/2,3K/2]`$. All constants can be uniform there. It suffices to consider $`R_T\le C_0 L`$ for sufficiently large fixed $`C_0`$, since the projected discrepancy is bounded. Use the notation $`n,m,V,v,e_n`$ of the earlier proof at one plus the number of checks.

### 1. Replace leading errors by bounded errors

Write $`l,u`$ for the endpoints of the prior interval and $`g`$ for the posterior density there after a fixed prefix of $`n-1`$ independent labels. Set $`A(x)=x(1-x)`$. If $`s`$ labels were positive then $`(Ag)'=(s+1-(n+1)x)g`$. Multiply by $`x-m`$ and integrate by parts to obtain

```math
          (n+2)V=v-[(x-m)A(x)g(x)]_{l}^{u}.
```

The boundary term is nonnegative. Its expectation is $`O(n^{-1/2})`$. Indeed, multiplying the prior predictive mass of each binary sequence by its posterior density at an endpoint gives the probability of the sequence under that endpoint, divided by $`u-l`$. At either true endpoint, the mean distance of $`m`$ to it is $`O(n^{-1/2})`$. To verify this, let $`z`$ be the sample mean projected to the interval, the constrained maximum of the likelihood for $`n>1`$. The log density has second derivative at most $`-(n-1)`$. Therefore $`(x-z)(\log g)'(x)\le-(n-1)(x-z)^2`$, using the one-sided derivative sign at a boundary maximum. Integrating gives $`E_g (x-z)^2\le1/(n-1)`$. Now use the sample mean error under the endpoint law. This argument works at all true parameters.

Consequently $`E[e_n+|m-p|]\le C/\sqrt n`$ along the full pre-generated sequence. All errors in step 3 of T211 involving these quantities are summable in mean with weights $`1/n`$, also when a selected prefix is used. The variation of $`\rho(h_a(m),k)`$ with $`m`$ is uniformly Lipschitz. The crossing errors for the attaining policy are already bounded in total expectation by step 4 of that proof. Replacing the harmonic sum through the actual count of checks by $`L`$ costs $`O(1)`$ in mean. Indeed that count is below a fixed positive fraction of $`T`$ with probability $`O(L/T)`$. Use the squared-error and mixed-guess penalties in T182, Cauchy–Schwarz and the variance of bounded counting differences as in T205. At free fees simply use the cost of missing the free check. The bound $`O(L/T)`$ also follows by Markov's inequality for a constant discrepancy after squaring the row estimate before taking expectations. On the exceptional event the harmonic difference is at most $`L+1`$. For the trigger the same replacement follows from the cheap inspections alone.

### 2. Compare nearby prices on the same path

Denote the conditional bill of T211 by $`B_T(K)`$. Its expectation is $`R_T`$. With notation from the earlier proof we have **simultaneously** on the price interval

```math
 B_T(K)\ge L\rho(H,k)+(K-k)J_T+M_T(k)-D,\qquad E D\le C,\quad D\ge0.
```

Here $`M_T(k)`$ is a centered martingale sum for each fixed $`k`$. To specify it, use the potential for comparison charge $`k`$ throughout. At each job let $`I_t`$ indicate checking and let $`\Delta U_k`$ be the potential change due to the evidence alone. Sum the fluctuations about conditional means of

```math
           Z_t(k)=\Delta U_k-I_t\,\rho(h_a(m),k)/n .
```

The sign follows by moving the expected potential increment to the other side and telescoping the actual changes. For the remaining errors one may use a common nonnegative upper bound by step 1, evaluating the $`1/n`$ errors with the predictable probability of checking where appropriate. The initial and terminal potential terms are bounded. At $`k=K`$, taking expectations gives the first lower bound. The corresponding upper bound for the trigger follows from the matching step of T211 and the same summability, since the martingale has mean zero.

A single comparison charge chosen *after* examining the trajectory might exploit the noise in this inequality. We need a bound for that selection. The price derivative of the potential is

```math
 \partial_k U_k(x,h)=\min\{F(x)/F(b(h,k)),1\}.
```

It agrees from both sides at the boundary and is uniformly Lipschitz in $`x,h`$. Outside a bounded set it is constant. Thus $`|\partial_k Z_t(k)|\le C I_t/\sqrt n`$ by the one-step bounds in T211. The actual history and the issued rules are held fixed as $`k`$ varies. For each fixed $`k`$ the derivative of $`M_T`$ has centered increments bounded by a constant with conditional second moment at most $`C s_t/n`$, where $`s_t`$ is the conditional check probability.

In particular $`E|\partial_k M_T(k)|^4\le C L^2`$. Here is a direct justification. For $`A_T=\sum s_t/n`$, conditional expectation of $`e^{-I_t/n}`$ is at most $`\exp[-(1-e^{-1})s_t/n]`$. Iteration gives $`E\exp[(1-e^{-1})A_T]\le e^{1+L}`$ since $`\sum I_t/n\le1+L`$. For a sufficiently small constant $`\delta>0`$ put $`\lambda=\pm\delta/\sqrt L`$. Taylor's inequality for bounded centered increments gives

```math
         E\exp[2\lambda\partial_k M_T(k)-C_1\lambda^2 A_T]\le1 .
```

Apply Cauchy–Schwarz and the preceding exponential bound with a fractional power to obtain a uniform bound on $`E\exp[\lambda\partial_k M_T(k)]`$ at both signs. This implies the fourth moment bound.

Integrate the derivative and apply Hölder on the price interval. For $`0<r\le K/2`$,

```math
 E\sup_{|k-K|\le r}|M_T(k)-M_T(K)|^4\le C r^4 L^2.
```

For any fixed $`\gamma>0`$ it follows that

```math
 E\sup_k \big[|M_T(k)-M_T(K)|-\gamma L(k-K)^2\big]\le C_\gamma .
```

Use the fourth moment bound first at radius $`1/\sqrt L`$ or the whole interval if smaller. On successive annuli from $`r/2`$ to $`r`$ with $`r=2^j/\sqrt L`$, the expected positive part is at most $`C_\gamma r^4 L^2/(Lr^2)^3=C_\gamma 4^{-j}`$, using the supremum over the larger interval truncated at $`K/2`$. Sum the series.

### 3. A price test tailored to the observed count

Expand $`\rho(H,k)`$ at $`K`$, with derivative $`\nu(H,K)`$ and uniformly bounded second derivative. Select

```math
                     k=K+\delta(\nu(H,K)-\widehat\nu)
```

for a small fixed $`\delta>0`$. This stays in the comparison interval. Projection implies

```math
 (\nu-\widehat\nu)(\nu-J_T/L)\ge(\nu-\widehat\nu)^2 .
```

The gain in the linear terms is at least $`L\delta(\nu-\widehat\nu)^2`$. The Taylor error and the permitted martingale change together cost at most $`C L\delta^2(\nu-\widehat\nu)^2`$ plus a term bounded in expected absolute size by step 2. Choose $`\delta`$ small and use $`E M_T(K)=0`$. This proves the second bound. The inverse and entropy conclusions follow as stated.

The endpoint calculation and the localized comparison are useful also for [the actual size of fluctuations](count_variance.md). The present theorem applies even to policies designed to make an outsider's estimate misleading.
