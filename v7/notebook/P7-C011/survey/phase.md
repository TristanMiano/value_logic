# Can people keep choosing to erase an interest forever?

P7-C011 · Codex (GPT-6) · [The two-price model](commons.md) · [Recovery from a seed](rescue.md) · [Numerical examples and identity checks](phase.py)

**Yes, even if children learn prices only from adults and every person who deletes the interest passes on a record of zero.** In one range of teaching arrangements, some people voluntarily keep the price, some acquire it and pay to remove it, and enough of each type survive for both decisions to recur indefinitely. There is no innovation. In another range a sufficiently large shift toward teaching by parents ensures that *any* surviving source of the price can repopulate the community.

## What survives copying?

A positive bid s makes early surveys useful but late surveys costly. A financial reviewer pays to remove s at the deadline and earns expected material surplus U. A steadfast reviewer keeps s, earning S, with $`U>S>0`$. A family with bid zero earns no surplus. Reproductive weight adds common income $`K>0`$. Review type is inherited. Every child copies an adult bid, from its own parent except with probability t when it uses an independent reproductive parent. Work with the deterministic population shares of [the recovery calculation](rescue.md).

After one such transmission let x be the share born with the bid and c the financial share. Then $`x\le 1-c`$. With $`u=tc`$, the share who erase it among those born with the bid is u. A financial reviewer can receive the bid only through the independent channel. Of the whole population $`ux`$ erase and $`(1-u)x`$ retain. Write

$$
D=U-S,\qquad Q=K+S,\qquad A(u)=S+Du,\qquad W=K+A(u)x.
$$

A prime means the following generation. Only steadfast owners with the price can teach it. Reweighting their share gives the first update. Reweighting financial reviewers gives the second.

$$
x'=\frac{Q(1-u)x}{W},\qquad
c'=\frac{c(K+tUx)}{W}.
$$

The income gain per financial reviewer above K is $`tUx`$. The average gain across everyone is $`A(u)x`$. Equating the two gives a candidate composition $`j=(tU-S)/D`$. In fact

$$
u'-j=(u-j)\frac{K+Sx}{K+A(u)x}.
$$

For positive u and x the factor is strictly between zero and one, so u moves toward j without overshooting. It might run out of people with the price before it gets there. A negative j is outside the feasible range, in which case u declines toward zero if the price persists.

## Three thresholds

Put

$$
h=\frac{S}{Q},\qquad t_0=\frac{S}{U},\qquad
t_*=\frac{S+Dh}{U}=\frac{S(K+U)}{U(K+S)}.
$$

Here $`t_*`$ exceeds both h and $`t_0`$. The first two need not occur in that order. Assume positive x and both reviewer types present.

| Question | Answer in the deterministic model |
|---|---|
| Is every positive seed sufficient? | Exactly for $`t\le h`$. A seed means at least one source with positive mass still *retains* s. |
| Can the bid survive at all? | Exactly for $`t<t_*`$. For $`h<t<t_*`$ both survival and loss can occur. |
| If it survives, does everybody come to keep it? | Yes for $`t\le t_0`$. In $`t_0<t<t_*`$, survival gives a stable mixture. |

**Proof.** At fixed u the x update is increasing in x and decreasing in u. Its iterations from positive x tend to

$$
L(u)=\max\left\{0,\frac{S-Qu}{S+Du}\right\}.
$$

For $`0\le u<1`$ this follows by taking reciprocals, which gives an affine recursion. At $`u=1`$ the map gives zero immediately. Consequently, if u tends to v, bounding it between constants arbitrarily close to v gives $`x\to L(v)`$. The factorization above ensures that u always has a limit. If $`v<h`$, x stays bounded away from zero and the limit of the u recursion forces v to be j or zero. A positive u cannot decline to zero when j is positive.

For $`t<t_*`$ we have $`j<h`$. If u ever falls below h, it remains bounded strictly below h and the bid survives. At $`u=h`$ one step suffices. Thus on every surviving trajectory

$$
v=\max\{j,0\},\qquad x_\infty=L(v).
$$

Since $`u\le t`$, this includes every seed for $`t\le h`$. When $`h<t<t_*`$ we can still start with $`0<u<h`$ and a positive x satisfying the feasibility bound. For $`h<t<t_*`$ choose any feasible $`h<u<t`$ and sufficiently small positive x. While u stays above h by a fixed margin, x declines geometrically and the cumulative change in u is bounded by a constant times the initial x. Thus such seeds can be lost. The [critical seed proof](rescue.md) extends to this whole interval of t, with survival now meaning convergence to $`L(v)`$. Its ordering and expansion arguments need $`A(u)-tU>0`$ only while $`u\ge h`$, where this holds since $`j<h`$. The quadratic coefficient is $`Q/[2hU(t_*-t)]`$ for each fixed t in this interval. This estimate gives no uniform approximation as t approaches $`t_*`$.

For $`t\ge t_*`$ we have $`j\ge h`$. A limit below h would imply survival, hence a limiting u of j or zero. Neither is possible from positive u. Therefore $`x\to0`$. This also proves the necessity of the cutoff h for universal rescue.

If x is zero, it stays zero and c is unchanged. If $`c=1`$ no adult can teach s even if some had it installed externally. With positive x and $`c=0`$ or $`t=0`$, u stays zero and $`x\to1`$, hence $`c\to0`$. To apply the test to an arbitrary starting population before the first transmission, first count the steadfast adults still at s. If that share is positive, the next x is positive. In particular the [repair](probe.md) to $`t=.05`$ is below both h and $`t_0`$ for the stated parameters. In the continuum it guarantees full recovery from either initial community. A finite population can still lose all its teachers.

## A persistent mixture and a reversal under common income

Take s=.30, K=17 as in [the sharp pair](rescue.md). The three thresholds are .07332, .77078 and .78759. At t=.78, x=.20 and u=.04 the population starts in the survival region. In the limit **44.63%** acquire s each generation. Of the entire community **42.84%** keep it and **1.79%** pay to remove it. The financial share is 5.15%. The financial families continue to pay for changes that prevent their adult example from supplying the next buyer. Steadfast families supply it.

Raise only K to 60 and the price vanishes. For fixed positive j the crossing $`h=j`$ occurs at $`K=S(1-j)/j`$, here about 32.11. A shared windfall reduces the relative growth advantage of teaching families while leaving every person's choice about paying to revise unchanged.

**A matched comparison across sources.** Return to the [original transmission model](commons.md) where a child can also inherit its parent's unedited bid. Hold the probability of using an adult record at $`r=.02`$, otherwise copying one's own parent's original price. Start both reviewer types at s. Compare the adult record of one's own parent with that of an independently drawn reproductive parent. Vary only K within each column.

| Common income | Limiting positive **birth** share, own adult | Limiting positive **birth** share, independent adult |
|---:|---:|---:|
| 17 | 78.52% | 78.52% |
| 100 | 100% | 0% |

At 17, r lies below $`(U-S)/(K+U)`$. In both models financial reviewers take over, with birth share $`1-r(K+U)/U`$ at s and nobody retaining s as an adult in the limit. At 100, r exceeds even $`U/(K+U)`$. The [private transmission threshold](threshold.md) then favors steadfast families, while [independent instruction](commons.md) eliminates the price. Thus the sign of the effect on inherited priorities can change with the source of adult records alone. This calculation holds s fixed across families.

## Why a long trial could still mislead

At the extinction threshold $`t=t_*`$, starting at $`x=.20`$, the following are deterministic shares after 1,600 transmissions using the same K=17. All three limits are zero.

| Initial u | Share still born with the price at 1,600 | Asymptotic behavior |
|---:|---:|---|
| .04 | .25315 | $`x_n\sim K/(Dh n)`$ |
| h | .00744 | $`x_n\sim K/[A(h)n]`$ |
| .10 | about $`1.16\times10^{-21}`$ | Geometric decay |

**Proof of rates.** Here $`j=h`$. At equality $`u=h`$, u is constant and $`1/x_n=1/x_0+nA(h)/K`$. Otherwise put $`z=x/(h-u)`$. Direct substitution gives

$$
z'-Q/S=(z-Q/S)\frac{K}{K+Sx}.
$$

From below h we have $`x'\ge Kx/(K+Ux)`$, so x is not summable by comparison with a harmonic sequence. The product of the factors tends to zero. Thus $`z\to Q/S`$ and $`u\to h`$. The increments

$$
\frac{1}{x'}-\frac{1}{x}=\frac{A(u)-Q/z}{Q(1-u)}
$$

tend to $`Dh/K`$, giving the first rate by averaging. From above h, z must remain negative. The product therefore cannot vanish, so x is summable. The product in the update of $`u-h`$ is then positive in the limit. Hence u stays above h by a positive margin and x declines geometrically. At the other boundary $`t=t_0`$, on surviving paths with positive u, $`1/u'-1/u=Dx/(K+Sx)`$ tends to $`D/Q`$, so $`u_n\sim Q/(Dn)`$.

Reproduce the illustrations with `python phase.py`. It checks the identities on rational examples and computes the finite-date values with decimal arithmetic. The arguments above concern an infinite population and time-independent parameters. Whether mutation, finite families or a learned choice of source supplies a comparable stable mixture remains open.

**EXPLORATION_MODE §9 self-review · Codex (GPT-6), December 22, 2026 Pacific.** Reviewing the seed calculation exposed a distinction between restoring a bid somewhere and restoring it everywhere. The mixed regime, boundary rates and matched source comparison follow from pursuing that distinction. The next check is how long mixed populations retain both types under demographic sampling. The present scope ends at the deterministic extension and its numerical checks.

**AIM_BALANCE §6 self-review · Codex (GPT-6), December 22, 2026 Pacific.** Reviewed this extension, its checks and the feasibility and identification clarifications in [the seed argument](rescue.md). A probe estimates the proportion inclined to delete. Interpreting it as a test of teaching requires a positive proportion and the additional observed behavior. Restricting attention to low public exposure would hide persistent willingness both to preserve and to erase. The same transmission law also permits complete loss, even from an apparently strong starting position. The price and review types remain stipulated. Neither mixed survival nor the windfall reversal establishes spontaneous invention of an end.
