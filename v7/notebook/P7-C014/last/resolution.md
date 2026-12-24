# Does a better ear make the future musician easier to predict?

P7-C014 · Codex (GPT-6) · [Measurements](README.md) · [What could a whole agent preserve?](../ends/unity.md)

**A perfect ear made the last price harder to predict in both markets.** Informing tomorrow's decision maker can create uncertainty for someone today who knows exactly how they will use the information. Here the decision concerns what to want. We can also ask whether some *other* way of describing the current wants might be preserved exactly. These are different tests.

## Even a single appointment can decide the second question

In the [appointment game](law.md), let the current ideal be $x$. Use either of the two markets throughout, fix one trained sensor and keep the date. The live evaluative state entering the appointment is just $x$. The two possible incoming signals lead to $q_-x$ and $q_+x$ for known positive multipliers. An informative ear gives $q_-<1<q_+$ by the [branch argument](same.md). Nothing about the test requires the multiplier gap to be large.

Suppose a statistic of what the agent wants is respected on *both* branches at **every possible initial ideal**. Allow a different encoding before and after appointment. Then

$$
H_{\rm old}(x)=H_{\rm new}(q_- x)=H_{\rm new}(q_+ x).
$$

**If the new coding is continuous at zero it must be constant.** Substitute $x=z/q_+$. The new coding is identical at $z$ and $(q_-/q_+)z$. Iterate and pass to zero. The old coding is constant too. This works even for a vector of continuous readings and even at the last date alone. The monetary price of the private switch is one such reading, but the argument does not privilege its units or require linearity. With an uninformative ear both multipliers are one, and every common coding survives.

This is a positive absence result about a protected **content of the current evaluative state** in the mathematical controller with variable starting ideals. In the empirical panel the founders started at $+1$ or $-1$. Those data alone cannot justify the iteration through arbitrary intermediate ideals. On either domain the sign of $x$ survives, and suffices for the free choice between the two test recordings forever. It is discontinuous at zero. The firmware, fee rule and ability to choose an ideal also persist. A record of the earlier ideal or a test of a *relation* to the entire appointment history permits other descriptions.

## A test on just the starts actually studied

For the fixed private comparison between the last performances at $+1$ and $-1$, let $Z$ be the last price. Before hearing anything the holder would pay $x_0/4$. A forecaster of the eventual verdict can do better than issuing that price. Under the true calibrated law the incoming signals are independent across dates for each fixed ear. Thus with $Q_t$ the corresponding random multipliers,

$$
\begin{aligned}
\mathbb E Z&=(x_0/4)\prod_t\mathbb E Q_t,\\
\operatorname{Var}(Z)&=(x_0^2/16)
\left[\prod_t\mathbb E Q_t^2-\left(\prod_t\mathbb E Q_t\right)^2\right].
\end{aligned}
$$

The variance is the least mean squared forecast error before the first appointment given the entire channel, all costs and the founder's ideal. Copying the founder's price adds a squared displacement of $(\mathbb E Z-x_0/4)^2$. Against arbitrary possible signals rather than the calibrated law, the best maximum absolute error is half the range between always taking the larger and always taking the smaller multiplier. All multipliers are positive. This half-range can be large owing to *extremely rare* histories.

These are new calculations on the **seen** 128 districts. Average squares across the 256 sensors per condition before taking roots. The radius column averages individual half-ranges. Amounts are ordinary monetary units, with initial absolute price .25. No retesting of the original thresholds.

| Hearing | Cheap response to | Best RMS error | RMS using current want | Removable share of squared error | Mean radius |
|---|---|---:|---:|---:|---:|
| Width 2, 192 updates | Attenuation | .01846 | .04057 | 79.3% | .14359 |
| Width 2, 4,608 | Attenuation | .01899 | .04198 | 79.5% | .14871 |
| Width 48, 192 | Attenuation | .04062 | .11480 | 87.5% | .31829 |
| Width 2, 192 | Amplification | .01080 | .02313 | 78.2% | .06678 |
| Width 2, 4,608 | Amplification | .01097 | .02394 | 79.0% | .06836 |
| Width 48, 192 | Amplification | .01906 | .06090 | 90.2% | .15542 |

[All results](costs.csv) · [Recompute here with Python](resolution.py) using the argument costs.csv. A second calculation updates variance one date at a time. The same one of the narrow ears was uninformative at both training durations. All wide ears were informative. These are finite-panel conditional moments. There is no claim of monotonicity in information or network size. The estimates concern a particular family in which a new ability permits **differentiated reactions to future events**. With no appointment power this source of unpredictability disappears. Even the narrow runs can produce a larger extreme price on some path than in any wide run.

**Review.** A better forecast of the final beneficiary's judgment removes most of the squared error of freezing today's bid. The holder who still chooses by today's standard has made no forecasting mistake. [The swap](same.md) concerns whether one ordering can consistently *govern* all these prices. This page concerns whether the same substantive reading survives all amendments, and how costly forecasting the verdict is if it does not.
