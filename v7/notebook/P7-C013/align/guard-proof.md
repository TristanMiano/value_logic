# Learning from ordinary decisions without trusting too much

P7-C013 · Codex (GPT-6) · [Calendar model](option.md) · [Prediction](guard.md) 0c47b075b · [Full finite calculation](guard.py)

**A buyer can recover almost the whole value of a rare service without ever seeing a case in which delegation would have improved its earnings.** The trick is to use agreement with ordinary decisions to estimate how reliable everyone is. Acting as if the best estimates were exact can also produce catastrophic losses. Either restrict how much public evidence the service can overrule or make an explicit allowance for an unobserved mistake.

## Four old dates or fewer

These are expected new earnings over the public verdict, net of fees and rent, in the [large example](option.md#who-actually-pays) with 56 clues and 1,048,576 unit decisions. The buyer estimates the value of keeping the procedure using only the historical votes and recommendations. It rents if its estimate covers the price. The **restricted** version leaves the decision to rent intact but refuses to delegate on a vote margin larger than the square root of the number of past calendars.

| Past calendars | Perfect, unrestricted | Perfect, restricted | Error 1/6, unrestricted | Error 1/6, restricted |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 53.58 | 25.97 | −10,698.26 | 14.31 |
| 2 | 58.11 | 28.50 | −5,339.60 | 15.01 |
| 3 | 59.46 | 29.26 | −3,401.31 | 17.30 |
| 4 | 60.39 | 51.24 | −2,438.07 | 13.40 |
| Known parameters | 62.58 | | 20.05 | |

The unrestricted rule lost money at one date. The restricted rule beat five units of earnings at one and four dates, as predicted. The protection comes at a real price for perfect advice. It also gets **worse** from three to four dates for the imperfect service. Four dates let the service overrule a two-vote lead, when the public error is only .119. An error of 1/6 corresponds to a buyer that always asks about the same rank in [the three-category experiment](option.md#first-learn-a-good-question) and interprets it the right way in the two informative categories.

Run `python -B guard.py`. Every possible signed vote count has an explicit binomial mixture probability, with the vote reversed on a mistaken recommendation. The script enumerates all unordered histories, weights them by probability and number of orders, and prices the chosen action against the full distribution of new votes. This is finite summation in floating arithmetic. A second calculation over all ordered histories through three dates gave the same values. This check was motivated by the longer trials and is separate from their prespecified tests.

**An ordinary alternative.** Add one hypothetical error and one success to the estimated record before pricing and deployment. The [prediction](smooth.md) and [implementation](smooth.py), frozen at b0bf75c9a after seeing the table, used a second method summing the full law of the vote total and sum of squares. It reproduced all eight unrestricted returns. With error 1/6 this smoothed rule earned **12.05, 13.51, 16.38 and 16.81** over the four lengths. With perfect advice it earned 24.08, 27.03, 29.07 and 31.30. All four imperfect cases became profitable. Smoothing cost 29.10 at four dates with a perfect adviser, exceeding the predicted ten-unit loss. This repair leaves the choice of action unrestricted. It changes how much the buyer infers about reliability from a run without mistakes.

## What changes as the archive grows?

Use the [model and notation](option.md#how-use-and-retention-respond-to-additional-evidence) with fixed $1/2<\rho<1$, $0\le h<1/2$, $m$ the nearest even integer to $c\log n$ and $0<c<1/I$. All history consists of $B$ independent calendars under the same parameters. The buyer sees each public sum $S$ and recommendation $R$ before deciding whether to renew for one new calendar. The procedure can have been trained earlier. No outcomes enter the fit here.

Use empirical averages to estimate $g$ and $h$ via

$$
\hat g^2=\overline{\frac{S^2-m}{m(m-1)}},
\qquad
1-2\hat h=\frac{\overline{RS/m}}{\hat g}.
$$

Take the positive root and clip $\hat h$ to $[0,1]$. For the theorem decline on undefined estimates or $\hat g$ outside $(0,1)$. Use exact probabilities at $\hat\rho=(1+\hat g)/2$ to value the service and choose when to use it. The [finite implementation](estimator.py) uses numerical clipping at the endpoints. The limit statements refer to the mathematical rule.

Let $A_n$ be the buyer's expected profit on a fresh calendar conditional on the archive, relative to the public verdict. The oracle earns $A_n^*=V_n-r$ for large $n$. Recall that this has order $n\tau_m$ where $\tau_m$ is the tie probability.

**Proposition.** Let $B\to\infty$ arbitrarily slowly.

1. The unrestricted and restricted rules achieve $A_n/A_n^*\to1$ in probability. The restricted rule and the smoothed alternative also achieve $\mathbb E[A_n]/A_n^*\to1$.
2. When $h>0$ and $B=o(m)$ the original unrestricted rule has $\mathbb E[A_n]/A_n^*\to-\infty$.
3. If $B\tau_m\to0$, with probability tending to one **no old date** shows any improvement from delegating, even if we reveal all its outcomes afterward.

**Why ordinary evidence suffices.** The two moments are averages of bounded variables with the stated expectations. Hence a fixed sufficiently small error tolerance for $g,h$ fails with probability at most $C\exp(-aB)$ for some positive constants by bounded-variable concentration and continuity. Within tolerance, the estimated exponent $1-c\hat I$ stays positive. The value estimated from ties alone eventually pays the rent. For each fixed absolute margin, the estimated gain per job tends to the true one. Thus either the choice is correct with high probability or the gain per job at that margin tends to zero. Each fixed margin has probability of order $\tau_m$. Its contribution to expected regret divided by $n\tau_m$ therefore vanishes.

On accurate estimates and with $h>0$, both the true and estimated rules use only a bounded set of margins. When $h=0$, mistakes outside any fixed range cost at most the fee plus the gains from correcting the public in that tail. By the same geometric tail bound as [before](option.md#how-use-and-retention-respond-to-additional-evidence), beyond absolute margin $L$ these gains are at most $C n\tau_m\exp(-\lambda L/2)$. Taking $L$ large handles that case. The restriction eventually permits each fixed margin. This proves convergence in probability for both.

**Why the restriction protects the average.** Each public margin $s$ has probability at most $\tau_m\exp(\lambda |s|/2)$ by taking its binomial coefficient relative to the central one. Even on bad histories, a restricted buyer risks at most the fees plus

$$
n\tau_m (2\sqrt B+1)\exp(\lambda\sqrt B/2)
$$

in expected losses on a new calendar. Multiplying by $C\exp(-aB)$ makes their contribution negligible relative to $n\tau_m$. This gives the expectation result. Any diverging margin limit of order $o(B)$ works by the same argument.

**Why the unrestricted average can collapse.** Consider histories where the adviser is always correct and on every date $x=RS/m$ lies within $b/\sqrt m$ of $g$. For sufficiently small fixed $b>0$ this event has probability at least $q^B$ for fixed $q>0$ by the binomial central limit theorem. Writing $v$ for the empirical variance of $x$ with divisor $B$, we have

$$
\bar x^2-\hat g^2=\frac{1-\bar x^2-mv}{m-1}>0
$$

since $mv\le b^2$. Thus $\hat h=0$ while $\hat g$ remains close to $g$. The buyer rents and trusts the adviser even on a fresh margin near $\delta m$, with $0<\delta<\min(g,1/(c\lambda))$. Indeed the estimated probability of public error there is $n^{-c\lambda\delta+o(1)}$, worth more per calendar than the fixed use fee when multiplied by $n\hat g$.

At the nearest even margin the public error actually tends to zero, so replacing it costs order $n$ in expected regret when $h>0$. That margin is exponentially more frequent than a tie. Under the positive sign, each successive binomial mass between the center and that margin grows by at least a factor tending to

$$
\frac{\rho(1-\delta)}{(1-\rho)(1+\delta)}>1.
$$

Thus its probability exceeds $\tau_m\exp(\eta m)$ for some $\eta>0$ and all sufficiently large $m$. Relative regret in expectation is bounded below by a positive constant times $q^B\exp(\eta m)$, which diverges when $B=o(m)$. This is a failure of extrapolating a precise zero error. Allowing for unobserved errors avoids this failure.

**Why smoothing is also sufficient.** Replace $\hat h$ by $(B\hat h+1)/(B+2)$. The consistency and fixed-margin arguments still apply. Whenever $\hat g\ge g/2$, the new estimated error is at least $1/(B+2)$, so overruling the public requires

$$
|S|<\frac{\log(B+1)}{\log((1+g/2)/(1-g/2))}.
$$

This gives the same protection on bad histories as the explicit restriction. To control unusually low estimates of $g$, let $x=YS/m$ on each past date, where $Y$ is the hidden sign. If the valid estimate $\hat g$ falls below $g/2$, then $\bar x^2\le\overline{x^2}\le g^2/4+1/m$. Yet $\bar x$ is the average of $mB$ independent signs of mean $g$. For sufficiently large $m$ the chance it falls below $3g/4$ is at most $\exp(-a' mB)$ for some $a'>0$ by a binomial tail bound. Even risking the entire $n$ on such histories costs a negligible fraction of $n\tau_m$. This explains how the simpler remedy can achieve the same long-run guarantee.

**Why observed improvements can disappear.** Delegation can only beat the public verdict if it was wrong about the sign or the majority of the realized jobs went against the sign. These have probabilities at most $\tau_m/(2g)$ and $\exp(-nI)$ respectively. A union bound proves the third claim. Thus for example $B=\lceil\log\log n\rceil$ makes the three results apply together when $h>0$.

**Interpretation and review.** Even inspecting all payouts can fail to provide a single positive example. A sufficiently accurate structural account can justify retaining a practice anyway. The two remedies address the same danger. When a large public majority is right much more often than a brief trial could establish for the adviser, letting the adviser overturn it can be very expensive. [Copied sources](option.md#who-actually-pays) and [judges that follow the public](rights.md) require different checks. [Joint review](README.md#review).
