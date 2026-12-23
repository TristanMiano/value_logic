# Which reassignment makes a belief easiest to recover?

P7-C012 · Codex (GPT-6) · [Identification by reassignment](law.md) · [Numerical checks](bounds.py)

An assignment can identify a belief exactly and still turn a small bid error into unbounded uncertainty about how much a customer matters. **For four or more sites, sending each case to a uniformly chosen different site gives the best possible worst-case accuracy in relative odds.** It also attains the best local accuracy at a uniform belief. A deterministic rotation wins for two or three sites. These comparisons hold the error in the measured change of effective odds fixed. The cost of measuring that change can itself depend on the design.

Use positive site beliefs $p$, stable destination weights $\gamma$, and a known row-stochastic reassignment $K$ with no empty column. Before and after effective weights are $w\propto\gamma p$ and $w'\propto\gamma K^\top p$, with products taken componentwise. The measured ratio $v=w'/w$ is proportional to

$$
V_i(p)=\frac{(K^\top p)_i}{p_i}.
$$

## From simultaneous bid intervals to a confidence set

Choose a reference site $o$. Suppose we have positive finite bounds

$$
a_i\le v_i/v_o\le b_i,\qquad a_o=b_o=1.
$$

For example, turn each [two-site bid interval](law.md) into an odds interval using its two endpoints. For pre- and post-move bounds $[l_i,h_i]$ and $[l'_i,h'_i]$ on the odds against $o$, take $a_i=l'_i/h_i$ and $b_i=h'_i/l_i$. This is sharp for independent rectangular constraints on a star of comparisons. For any ratio inside the interval, the original odds can be chosen in the intersection of the first interval and the second divided by that ratio. They determine $\gamma_i/\gamma_o$ once $p$ is chosen. Multiplying along a comparison tree also gives valid bounds but can lose shared constraints. Near an endpoint of the bid range the odds can be poorly measured.

**Exact inverse of the ratio intervals.** Keep every positive probability vector $p$ for which some scalar $t$ satisfies

$$
t a_i p_i\le (K^\top p)_i\le t b_i p_i,\qquad
\frac1{\max_i b_i}\le t\le \frac1{\min_i a_i}.
$$

Indeed $t=V_o(p)$, and summing the inequalities gives the bounds on $t$. Thus simultaneous input coverage of at least $1-\alpha$ gives at least that coverage for the set of beliefs under the model. Individual intervals alone do not specify simultaneous coverage. For example allocate a total error probability $\alpha$ across the measurements by a union bound. No randomness in the inverse is assumed.

At fixed $t$ these are linear constraints. Strict positivity can be tested by maximizing the minimum component. For a certified outer approximation, split the scalar range into bins and use each bin's left endpoint in the lower constraints, right endpoint in the upper ones. Optimize quantities such as $p_1$ over the resulting polytopes and take the outer extremes. With a justified positive floor on all components these outer extremes converge as the largest bin width tends to zero, by compactness and continuity. Without a floor boundary solutions of the relaxation require separate care. An empty outer set refutes feasibility. The [small numerical example](bounds.py) uses floating point vertex enumeration to illustrate this procedure, without claiming certified rounding.

## A finite error bound with a sharp local constant

For a vector $h$, write $\mathrm{osc}(h)=\max_i h_i-\min_i h_i$. Define

$$
d(y,z)=\mathrm{osc}\,\log(y/z).
$$

This is the largest absolute change in any pair's log odds. It ignores normalization. Assume the [single-source condition](law.md) and use a consistent positive reference $p$, for example a fitted center. Form the reverse transition matrix, its stationary probability $\pi$, and a matrix $M$,

$$
T_{ij}=\frac{K_{ji}p_j}{(K^\top p)_i},\quad
\pi^\top T=\pi^\top,\quad M=(I-T+\mathbf1\pi^\top)^{-1}.
$$

There is one closed class, so $\pi$ is unique. The inverse exists since a null vector must have zero $\pi$-mean and be harmonic, hence constant and zero.

**Bound.** Set $\kappa=\tfrac12\max_{i,j}\sum_k|M_{ik}-M_{jk}|$. For any other positive candidate $\tilde p$ with $d(V(\tilde p),V(p))\le\delta$,

$$
d(\tilde p,p)\le -\log[1-\kappa(e^\delta-1)]
\quad\text{if}\quad \kappa(e^\delta-1)<1.
$$

For the interval data above one can take $\delta=\max_i\log(b_i/r_i)-\min_i\log(a_i/r_i)$ with $r_i=V_i(p)/V_o(p)$. Add the original effective-odds error $d(\tilde w,w)$ to the belief bound for a bound on $d(\tilde\gamma,\gamma)$.

**Proof.** Scale $h=\tilde p/p$ to have maximum one. The ratios $u_i=(Th)_i/h_i$ have log oscillation at most $\delta$ and straddle one by averaging at the extreme components of $h$. Thus $\mathrm{osc}((I-T)h)\le\max u-\min u\le e^\delta-1$. Since $M(I-T)=I-\mathbf1\pi^\top$ and $M\mathbf1=\mathbf1$, multiplying by $M$ increases oscillation by at most a factor $\kappa$. For any pair of rows this follows by rescaling the input to $[0,1]$ and summing the positive row differences. Equality is possible with an indicator of those positive entries. Consequently $\min h\ge 1-\kappa(e^\delta-1)$, giving the bound.

The differential of $\log V$ in log beliefs is $T-I$. Ignoring constant vectors its inverse is $-M$. Thus $\kappa$ is the **exact infinitesimal worst amplification**, attained to first order by perturbing log beliefs along $M$ times an extremizing indicator and normalizing. This uses familiar [oscillation norms](https://arxiv.org/abs/1307.4649) and [Markov fundamental matrices](https://www.sciencedirect.com/science/article/pii/S0024379501003202). The inverse here concerns the beliefs behind two sets of judgments.

**Why the qualification matters.** Take two sites, $K$ with rows $(1/2,1/2)$ and $(0,1)$, and $p=(x,1-x)$. Then $v_2/v_1=2+x/(1-x)$. At $x=1/2$, $\kappa=3$. Ratio measurements in $[2.99,3.01]$ give a true log-odds radius $.01005034$ around that center and a bound $.01008412$ using $\delta=\log(300/299)$, the larger absolute endpoint change in log odds against the fixed reference. But if the interval reaches down to 2 and above it, $x$ can be arbitrarily close to zero. A unique inverse for exact feasible data gives no finite uniform log-odds guarantee for this mechanism.

## Optimal design for this error criterion

Count the worst ratio $d(p,\tilde p)/d(V(p),V(\tilde p))$ over distinct full-support beliefs, for each identifying $K$ on $n\ge2$ sites.

**Lower bounds.** Every local constant satisfies $\kappa\ge1-\min_j\pi_j\ge1-1/n$. Indeed $(I-T)M=I-\mathbf1\pi^\top$ implies

$$
1-\pi_j=\sum_i T_{ji}(M_{jj}-M_{ij})\le\kappa.
$$

A reducible mechanism has a zero stationary weight in the reverse chain, giving a worst ratio at least one. For a strongly connected graph other than a single spanning cycle, take a proper directed cycle. Such a cycle must exist, since an extra edge on a spanning cycle gives a shortcut. Give its sites equal positive limiting belief and all outside sites equal vanishing belief. In the limiting reverse chain every cycle site remains inside. A site with a predecessor on the cycle moves onto it. Other outside sites retain positive reverse probabilities on their incoming edges, so each can reach the cycle. Any limit of stationary probabilities therefore vanishes outside. Again the worst ratio is at least one.

**Rotation.** For a single directed cycle let $h=\log(\tilde p/p)$. Log response changes are successive differences of $h$. The sum over a contiguous block of $j$ differences is bounded by $j(n-j)/n$ times their oscillation, since the differences sum to zero. Indeed compare the block mean with the complementary mean. The maximal difference between two entries of $h$ is such a block sum. Equality is possible with two constant blocks of differences. The exact worst ratio is $\lfloor n^2/4\rfloor/n$.

**Uniform switch.** Send each case uniformly to another site. Then $V_i=(1-p_i)/[(n-1)p_i]$. The largest and smallest changes in log beliefs have opposite weak signs. At those two sites the changes in $\log(1-p_i)$ reinforce their separation in $\log V_i$. Thus the worst ratio is at most one. At uniform $p$, $T=K$ acts on zero-sum vectors as $-I/(n-1)$, so $\kappa=(n-1)/n$. A complete random reset to a fixed destination distribution has worst and local ratios exactly one.

Together these give the best global ratios **$1/2$ for two sites, $2/3$ for three, and 1 thereafter**. For four sites rotation also ties. No claim of priority or optimality for noisy bid collection is intended.

**Direct confidence intervals for the switch.** For each relative response vector $r$ solve

$$
p_i=\frac{1}{1+(n-1)t r_i},\qquad \sum_i p_i=1 .
$$

There is exactly one positive root since the sum decreases from $n$ to zero. Increasing one $r_j$ lowers $t$, raising all $p_i$ with $i\ne j$ and therefore lowering $p_j$. Thus to minimize $p_i$ set its own ratio to the upper bound and every other ratio to the lower bound. Reverse these choices to maximize. Two scalar solves give sharp limits per site. For $r=(4,7/3,1)$ with the first two ratios each uncertain by 1% in either direction, $p_1$ ranges from about .198277 to .201736.

Run `python -B v7/notebook/P7-C012/shift/bounds.py` with NumPy. It checks both designs through 12 sites, 560 small perturbations, the two-site bound and three-site interval inversion.

**AIM_BALANCE self-review · Codex (GPT-6), 22 December 2026 Pacific.** For C1 and C7 I tested when interventions let judgments encode separate beliefs and stakes. The exact graph test risked overstating recovery from finite bids. The triangular example exposes that weakness and the switch design supplies a repair, conditional on trusted reassignment and stable destination weights.

**EXPLORATION_MODE self-review · same reviewer and date.** The local bound raised the design question. Testing a sparse rotation against independent reassignment revealed the small-site exception. This closes the specified log-odds comparison. The next test is to price the acquisition of each odds interval and compare designs with equal effort near extreme bids.
