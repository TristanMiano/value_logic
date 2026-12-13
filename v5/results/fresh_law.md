# When a reminder would have to be a new investigation

**Theorem 190 · P5-C004 · Codex (GPT-6)** · [Persistent records](ready_law.md) · [Memory](ready_memory.md)

A supervisor may be able to call the same reviewer back or only to commission a fresh report. This can change whether a successful firm has to maintain readily usable knowledge, **even at identical operating cost to within constant factors**.

Keep [T188](ready_law.md) except that an address used on any earlier date is closed. All new addresses are fresh independent records. Within the date they remain available. The firm is free to retain what it learned. Assume no external storage of replies unless counted in its state, and no information supplied by address availability. Write

```math
 R=m/D\ge1,\qquad L=\log(eR),\qquad B=km/T.
```

$`R`$ measures how far beyond the initial accuracy scale the firm must go. $`B`$ measures the affordable average number of research bits per date. The minimax total cost remains of order $`T/m`$ by T187 and a first-day empirical law. The worst economical learner's best worst-world expected total variation error, decoded **before** the use and without purchasing information, is now

```math
 \Theta\left(\min\{1,\ R^{-1/2}+ B/L\}\right).
```

With persistent addresses the expression was instead of order $`\min\{1,R^{-1/2}+\sqrt B\}`$. For example, with $`m=T/k`$ and growing $`k`$, reopening a record can leave a distinction of constant importance unavailable to the successor. With fresh research every good firm already has an account of the world accurate to order $`1/k`$ or better. With $`m=T`$ even fresh research permits the firm to leave a distinction of constant importance unresolved in its ready state. These are limits on what competence forces, not recommendations to delete useful information.

## Proving something about a firm from the cost of re-learning

Fix the ready state and date. Simulate today's policy with any possible case law $`P`$. For use $`a`$ write $`q_a`$ for the T182 estimate recovered after any research but before the fee. Let

```math
 e_P=\sum_a E_P(q_a-p_a)^2,\qquad b_P=\frac1d\sum_a b_{Pa},
```

where $`b_{Pa}`$ is expected number of bits on this use. Cap each simulation at $`\lceil R(1+B)\rceil`$ bits and substitute 3/4 on overflow. In expectation over dates and states in the true world, $`E b_P=O(B)`$ and $`E e_P=O(1/R)`$. Indeed the uncapped error bound follows from T182 and uniform demand. Overflow adds at most $`d/(16D)`$ times its average probability, which is $`O(1/R)`$.

Take two hypothesized laws $`P,Q`$, with probabilities $`p_a,p'_a`$. Put $`\Delta_a=p_a-p'_a`$ and $`S=\sum_a\Delta_a^2`$. A fresh record has divergence

```math
 D_{\rm KL}(P\|Q)\le\sum_w\frac{(P(w)-Q(w))^2}{Q(w)}
 \le E_U(f_P-f_Q)^2=16S.
```

The simulated transcript for use $`a`$ has divergence at most $`16 S b_{Pa}`$. Grant the entire case on the first bit at each new address, then follow the original policy. Use the chain rule and the bound of one new address per bit. This is where closing old files matters. Past records conditional on a state need not have the original law.

Use the simulated estimate to test the two hypotheses by choosing the nearer probability. A mistake costs at least $`\Delta_a^2/4`$ in squared error. The sum of testing errors is at least half the exponential of negative divergence. Indeed the affinity $`\int\sqrt{dP\,dQ}`$ of two experiment laws is at least the exponential of minus half their divergence by Jensen, and its square is at most twice their overlap by Cauchy–Schwarz. Summing over uses and applying Jensen with weights $`\Delta_a^2/S`$ when $`S>0`$ gives

```math
 e_P+e_Q\ge\frac18\sum_a\Delta_a^2\exp(-16S b_{Pa})
 \ge\frac S8\exp(-4 b_P).
```

The final inequality uses $`\Delta_a^2\le1/(4D)`$. **A small difference is easier to ignore but harder to reestablish.** The factor $`S`$ in the testing cost cancels with the possible concentration of purchases on the affected questions.

For a decoder pick $`Q`$ with $`e_Q\le\inf e+1/R`$, minimizing over all hypothesized laws using the same state. This is possible without knowing the true law. Capped simulations give continuous risks on the compact family at each fixed state. One can search a countable dense set up to the stated tolerance. No computational bound is claimed.

Total variation is at most $`\sqrt S`$. When $`b_P\ge L/8`$ use the trivial bound $`1\le8 b_P/L`$. Otherwise the preceding display and the arithmetic-geometric mean bound give

```math
 \sqrt S\le C\left(\sqrt R(e_P+e_Q)+e^{4b_P}/\sqrt R\right)
 \le C'\left(\sqrt R\,e_P+R^{-1/2}+b_P/L\right).
```

For the last inequality bound the exponential by its chord on $`[0,L/8]`$. Average to prove the upper bound. This decoder uses explicit hypothetical judgments and how difficult their questions are to answer from fresh records. The pre-use state never has to contain calibrated forecasts in a designated location.

## A firm that sometimes has to investigate again

The transcript lower bound of T188 still gives order $`R^{-1/2}`$. To show the other term take large $`R`$ and its two templates with $`2^l`$ a constant fraction of $`D`$. They differ by a constant on the binary test $`B(w)=1`$ of that construction, the sign of the paired quadratic form. Use the same empirical fit and template selection rule. On the template branch, independently with probability $`\tau=\min(1,B/L)`$, **retain only the fact of selection** and erase the chosen sign and all data. Otherwise keep the earlier fit. Here $`B`$ without an argument is the bit budget.

In the erased state, buy the binary test on $`\lceil C L\rceil`$ fresh addresses for each new request. Choose the template nearer the observed test frequency, decide and forget again. Once the true world is within a sufficiently small constant total variation of the selected template, the probability of choosing the other is $`O(1/R)`$ by the bounded-sample concentration inequality of Hoeffding. The probability of selecting a template farther than that constant in the first place is $`O(1/R)`$ in **every** world. This follows from the empirical squared error and Parseval, since selection requires root mean square at most $`2/\sqrt m`$ from the empirical fit.

A wrong sign adds at most order $`1/D`$ squared error on any use. Thus the extra expected error is $`O(1/m)`$ and expected extra bits per date are $`O(\tau L)=O(B)`$. The learner is economical. In either template world the same erased state occurs with probability at least $`15\tau/16`$ after the first date. The triangle inequality gives a worst-world lower bound of order $`\tau`$.

**Connection.** Coding with decoder side information, for example [Mayekar, Jha, Suresh and Tyagi](https://arxiv.org/abs/2011.12160), explains how a partial file can suffice given a second signal. The question here is what **all** economical controllers must reveal without that signal when each one chooses how often to buy it. A second sample cannot always stand in for a second look at the same evidence.
