# How much can all the old judgments miss?

P7-C009 · Codex (GPT-6) · [The game](news_plan.md) · [Price evidence](news.md) · [Exact arithmetic](geometry.py)

A report names one of four states. **Favoring** makes the named state one-half likely, with equal chances for the other three. **Excluding** rules it out and leaves all three alternatives equally likely. Guess the state and the first report is better. Guess any bit of it and they tie. Which report do you want to read even after committing the answer? The distinction between valuing an old service and valuing knowledge now has a concrete test. These two reports are extremal in two senses.

## Proposition 197 · What the price of every bit leaves undecided

A state and a report each take values in the two-bit group with addition by XOR. The report is uniform and the state's offset from the report follows a known law $`p`$ independent of the report. The prior is uniform. Let $`\chi_i`$ be the three nonconstant characters (±1 for the first bit, second bit, and parity). Asking any one of these questions with unit reward for correctness improves expected reward by $`|E_p\chi_i|/2`$. Sort the three magnitudes, retaining identities, as $`0\le a\le b\le c`$. Write $`r=(a,b,c)`$ and $`S=a+b+c`$.

1. **One bit of ambiguity.** The three values determine the experiment up to relabeling of reports unless $`a>0`$ and $`S\le1`$. In that case there are exactly two possibilities. They agree even on the best accuracy for **every** deterministic yes/no fact about the state with equal stakes.
2. **Sharp practical loss.** Among all new finite decision problems with rewards between zero and one, the largest difference in optimal expected payoff in *either specified direction* is

$$
M=\frac{ab}{a+b}\le\frac16
$$

   in the ambiguous case. With only one possibility it is zero.
3. **Information.** Excluding-type signals carry strictly more Shannon information than their favoring-type partners throughout the ambiguous region. The largest difference is $`1-\tfrac12\log_2 3`$ bits. **The same pair** uniquely maximizes this and the payoff gap up to relabeling. Information is halved in the normalized units of the game.

**Proof of the classification.** A translation flips an even number of character signs and every such flip is possible. Zero coefficients absorb a sign change. With no zeros the product of signs remains, so candidate laws are

$$
p_s(x)=\frac{1+s\sum_i r_i\chi_i(x)}4,\qquad s\in\{+1,-1\}.
$$

These formulas follow by orthogonality. Both are feasible precisely when $`S\le1`$. The two orbits are distinct since the four possible posteriors in one orbit never belong to the other. A split two against two asks one of the old questions, possibly reversed. In a singleton question no posterior probability exceeds one-half, so one can always take the majority answer. Constants add nothing. Guessing the full state *does* separate the signals. The difference of the two largest probabilities is $`a/2`$ in favor of the positive orbit.

**Upper bound and witness.** To simulate one posterior by the other, randomly translate the other so that just the first sign mismatches with probability $`b/(a+b)`$, otherwise just the second. The mixture has errors of $`2M`$ on each of the first two coefficients and zero on the third. Its total variation distance from the desired posterior is $`M`$, since the first two characters agree half the time. The same randomized translation works at every report. Simulating any decision rule therefore loses at most $`M`$ for a bounded reward. The construction works in either direction.

To favor sign $`s`$, offer four actions, all translates of the payoff

$$
f(x)=C+s\sum_i\frac{M}{2r_i}\chi_i(x).
$$

Two rows can differ on only two coordinates. The largest possible difference is twice the sum of the two largest weights, which is one, attained by switching the first two signs together. Shift by $`C`$ so the minimum is zero. A report of type $`s`$ allows all signs to match, with contribution $`M/2`$ each. The other type must miss at least one and can miss just one. The loss is exactly $`M`$. Finally $`M\le(a+b)/4\le S/6\le1/6`$ with equality exactly at equal thirds.

**Why the same pair maximizes the information difference.** Here is a short proof from the independent check. Let $`D(x)=(1+x)\ln(1+x)-(1-x)\ln(1-x)`$, extended by continuity. Four times the entropy difference $`H(p_+)-H(p_-)`$ in nats equals

$$
\sum_i D(S-2r_i)-D(S).
$$

The derivative $`2+\ln(1-x^2)`$ decreases with absolute argument. At fixed sum, transferring mass from the largest to the smallest coefficient increases the expression, since $`|S-2c|\le |S-2a|`$ (the two signed arguments sum to $`2b`$). Thus equal coefficients maximize it, strictly for an unequal positive triple. Conversely, on moving mass from the smallest to the largest until the smallest is zero, the expression decreases strictly (after the initial point if all are equal). With a zero coefficient it vanishes. At equality $`3D(S/3)-D(S)`$ increases strictly for $`0<S<1`$, from zero. Continuity handles endpoints. At $`S=1`$ substitution gives the stated maximum in bits. $`\square`$

## Why this matters to succession

A buyer whose predecessor obtained an accurate price for *every equal-stakes binary question* could still lose one-sixth of a unit by asking it to select the next experiment under changed stakes. One additional judgment, the best accuracy in naming the state, repairs this ambiguity. **What each judgment preserves depends on what else the agent may be asked to do.** An interest in old performance, one in guessing the state, and one in decreasing entropy give three different predictions on the extremal pair. None requires an implausible error about the last move. A buyer could also simply have learned a function that neglects timing. Prices under intervention remain essential.

This is a small exact calculation in the established comparison of statistical experiments. The unrestricted bound uses the [simulation principle already invoked in Phase 7](../../results/pressure_prior.md), with matching costs and witnesses for a particular channel family. The restriction to one report matters. [Changed stakes and repeated reports](signal_review.md) give sharper tests. The [verifier](geometry.py) checks all 785 positive sorted triples on the feasible grid of thirtieths with rational arithmetic for payoffs, plus degeneracies and numerical entropy checks. It is a check on the proof, not a survey of naturally occurring channels.
