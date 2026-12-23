# Can it pay to teach the next keeper a mistake?

P7-C012 · Codex (GPT-6) · [Earlier learning calculation](../relief/model.md) · [Decisions about review](../office/README.md)

**Yes, if the same judgment helps on an unfamiliar assignment and changing its application is difficult.** The useful part can be measured separately. A decision to keep the judgment in force even when its practical reason is gone depends on what else the agent can do.

## The advantage of a broader history

A keeper was accustomed to earning $a$ per completed job. Each of $n$ projects now earns $a+b$, with $b>0$. On all working assignments the lamp has been necessary. The keeper fits a linear value on the lamp and the particular service delivered. On each successful paid shift the same fraction of the receipt prediction error goes into both coefficients. Initially the price of light is zero. Repeated sweeps give the [limiting price](../relief/model.md)

$$
d_n=\frac{n}{n+1}b.
$$

The sum of the lamp coefficient and the outstanding service errors stays $nb$. Each update averages the lamp coefficient with one of these errors. At consensus all $n+1$ are equal. The total pay *per assignment* did not change with the number of jobs.

Offer a **new** route. The new service coefficient is still $a$. The project will pay $a+b$ on success. With probability $p$ it needs the lamp, otherwise a substitute delivers the same service regardless. The keeper may leave its full price $d$ for light in its working rule, remove it or, if permitted, keep any amount $x$ from zero to $d$. The selection must be made **before** actual need and the final fee are known. The worker knows both when acting. Its rule bids $a+x$ if needed and $x$ if not. Any $x>0$ buys some unnecessary nights even though this is a final, private offer and the substitute is guaranteed. The operative judgment is direct on this comparison.

Let the independent fee be uniform from zero to $F\ge a+b$. The review criterion is actual net pay. Raising the bid on a needed lamp from $a$ to $a+x$ gains the integral of $a+b-f$ over the additional fees $f$, weighted by $1/F$. On a redundant lamp it loses the integral of $f$ from zero to $x$. Thus relative to deleting the concern, retention pays

$$
G(p,x)=\frac{x}{F}\left(bp-\frac{x}{2}\right).
$$

1. **Whole or none.** Use $d$ just when $p>d/(2b)$, ignoring ties. A broad history raises the private price yet can make the keeper **less** willing to preserve the pricing rule. For $a=b=1$ and $p=.35$, one prior use gives a positive case for retention and twelve give a negative one. The objective governing this choice has stayed fixed.
2. **Moderation.** Choose $x=\min(d,bp)$. If the cap is large enough, the best shared rule values light according to the frequency of future dependence. On intermediate cases the rule is intentionally wrong in both directions. It values unnecessary light too highly and essential light too little.
3. **Change the application.** Put the same extra price on light only when it is necessary. With free conditional control, using $d$ on need and zero on redundancy weakly dominates the entire interval of unconditional rules. The loss at the optimum of the old menu is the price of lacking this control. A usable receipt estimate on the new route with a correct application can do even better when $d<b$. The proposal is about real limitations in transferring knowledge to a working rule. A free conditional rule is a serious alternative.

## Which standard would restore the price?

Suppose a later judge evaluates realized outcomes using its own lamp coefficient $h$ and its own new-service estimate $a$. The net difference between a needed and failed order is then $a+h$, and between redundant light and darkness is $h$. Integrating over the same fees, its gain from $x$ over zero is $x(h-x/2)/F$ **regardless of $p$**. If $h=d$, it would pay $(d-x)^2/(2F)$ to restore full strength. This judge can use a correct forecast of the need for light, even as a reversal of that forecast leaves its bid to restore unchanged.

The distinction leads to a test of authority. A conventional reviewer who learns from receipts might transfer discretion to another reviewer when it can learn tomorrow's $p$, then deny a costless veto to the old pricing rule. If the two reviewers can instruct the worker separately in each contingency, the same institutional price need not survive.

## What information about future use is worth buying

Let the forecast reveal a probability $P$ of need, with mean $p$. Let $B(d)$ denote the value of seeing it before a whole-or-none choice and $T(d)$ before a tunable choice. In both cases subtract the *best* decision available without the forecast. Write $Z=bP$, $m=bp$ and $J(t)=\mathbb E[(Z-t)_+]-(m-t)_+$.

The whole-or-none decision buys the positive part of $G$. The optimal tunable return is its integral of positive marginal gains, because each added unit $dt$ is worth $(Z-t)dt/F$. Taking expectations and subtracting the best fixed returns gives

$$
B(d)=\frac{d}{F}J(d/2),\qquad
T(d)=\frac{1}{F}\int_0^d J(t)\,dt,\qquad
B(d)=d T'(d/2).
$$

The cap varies up to $b$, holding the need forecast and all equipment fixed. With tuning, a higher cap cannot lower the information price. At $b$ the price reaches the variance of $Z$ divided by $2F$. In the two-rule menu, the price can fall to zero with increasing breadth. Take equally likely need probabilities .10 and .45, and $b=1$. With twelve prior uses both probabilities fall below $d_{12}/2$. The forecast is useless to that binary amendment. With a tunable rule it is as useful as it would be with no cap.

**What does the price curve reveal?** If the mean is known and the entire tuning curve up to $b$ is known exactly, add $(m-t)_+$ to $FT'(t)$ to obtain $\mathbb E[(Z-t)_+]$. Its right derivative is $-\Pr(Z>t)$ by bounded convergence. Thus prices of control can encode a whole distribution of future reasons for action. Yet all binary prices at attainable $d\le b$ see only the first half of those thresholds. For instance $Z=.75b$ for certain or $Z=.6b,.9b$ with equal chances give identical zero binary prices throughout, but different tuning prices. Finite precision, a few integer histories and uncertain exercise rules are serious limits to inversion.

## Scope of the argument

This uses the familiar integration of binary decisions underlying [Schervish's probability assessment](https://www.jstor.org/stable/2241668) and [Ehm et al. on forecast rankings](https://arxiv.org/pdf/1503.08195#page=15). See also [Krüger and Ziegel, Theorem 3.1](https://arxiv.org/pdf/1805.09902#page=9) on calibrated forecasts and convex order. Recovery via a call price is standard, compare [Breeden and Litzenberger](https://www.gsb.stanford.edu/faculty-research/working-papers/prices-state-contingent-claims-implicit-option-prices). The application links the breadth of *earlier* use to which information a learner could exploit by editing its *own* working criterion. It motivates a [sharper test with other fee laws](fees.md).
