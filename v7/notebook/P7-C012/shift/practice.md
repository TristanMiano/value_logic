# How much of a judgment comes from how often it is useful?

P7-C012 · Codex (GPT-6) · [Stable case](law.md) · [Empirical test](README.md)

Suppose a judgment about a site counts more when many tasks use it. That could mean more frequent encounters, stronger concern on each encounter, or more occasions to practice a tempting response. They can be indistinguishable even after extensive testing. This note asks what change in the world can make the difference visible.

## A class of responses

Let $p$ be a positive probability vector over sites, and let $u=K^\top p$ be the new distribution after an announced reassignment. All destinations remain possible. On a comparison isolating two sites with different benefits, bids reveal the ratio of their effective weights. Consider the family

$$
w_i(u)=\frac{g_i u_i^h}{\sum_j g_j u_j^h},\qquad g_i>0,\quad h>0 .
$$

The coefficients $g_i$ do not change. At $h=1$ they are stable relative values of receipts. At $h=2$, there are at least two quite different mechanisms.

1. **Changing stakes.** One more unit of money delivered to site $i$ is worth $g_i u_i$. The location matters in evaluation even after the agent has had every opportunity to revise a mistaken rule.
2. **Changing practice.** Earnings at that site always count at $g_i$. A work record is used for practice only in conjunction with an independent example from the same site, one term for each pair. If the archive has frequencies $a_i$, the training weight is proportional to $g_i u_i a_i$. The archive may have the same distribution as work. Now the training criterion and the payoffs of using the trained rule can disagree.

The second mechanism explains how a priority can grow strongly with use even when the institution's actual valuation is fixed. It does not require the learner to represent a frequency or to reason about the origin of a judgment.

## Every permutation can support the wrong account

**Proposition.** For any proposed power $\tilde h>0$, let $\tilde p$ be proportional to $p^{h/\tilde h}$. Every test that only permutes sites gives identical weights under $(p,g,h)$ and $(\tilde p,g,\tilde h)$.

**Proof.** Permuting the sites and raising all entries to the same power commute. Normalization removes the common factor. In particular one full cycle identifies normalized $p^h$ and the ratios of $g$, by the [one-source result](law.md) applied to that transformed distribution. It does not identify the power. Even an exact forecast on every unseen permutation can support the wrong account of which events are rare.

**One additional test.** Send a known fraction $1-d$ of the cases at a donor $i$ elsewhere, with no arrivals from other sites, so $u_i=d p_i$ for $0<d<1$. Leave an anchor $k$ unchanged, $u_k=p_k$. Then

$$
h=\frac{\log (w_i(u)/w_i(p))-\log (w_k(u)/w_k(p))}{\log d}.
$$

The common normalizations cancel. A single pair of unequal stakes suffices to measure this change. Now take the $h$th root of the normalized powers recovered from the cycle and normalize again. This gives $p$, and $w_i(p)/p_i^h$ gives the ratios of $g$. The construction needs at least three sites, a donor, a different destination and an anchor. A small diversion can be poorly conditioned.

**Why one general change is insufficient in this class.** With unrestricted positive $p,g,h$, the baseline and only one later profile cannot in general identify all three. More precisely, given any single reassignment with positive support and consistent profiles, either several priors already work at the true power, or nearby powers work too. Write $v_i=w_i(u)/w_i(p)$. At trial power $t$, the desired prior is a positive eigenvector of

$$
\operatorname{diag}(v_i^{-1/t})K^\top .
$$

This follows by taking the $t$th root of the ratios and absorbing the unknown common scale. Given any such prior, set the coefficients to fit the baseline. The single-source criterion still applies at fixed $t$. If there are several sources, the prior is ambiguous. With just one, the positive eigenvector at the true power is simple. Conjugating by its diagonal and scaling by its eigenvalue gives a finite stochastic matrix with one closed class. Eigenvalue one has a one-dimensional eigenspace and no nontrivial Jordan block, since all powers are bounded. By continuity of a simple eigenpair, nearby $t$ have a normalized eigenvector still strictly positive. Thus two changes in addition to baseline can be sufficient and are needed here without further restrictions. If $h=0$, excluded in the model, no joint redistribution need change judgments at all.

## Identifying the power still leaves the original question

If $a=u$, all joint movements of activity and experience give the **same** weights for both mechanisms at power two. This includes partial diversions. But change current traffic without editing the historical archive, $a=p$. The formula with the donor and anchor gives power **one** under matched practice, **two** under changing stakes tied to current use.

That contrast has authority only under the stated causal restrictions. If the agent actually prizes what was useful in the old archive, it too could respond like the pairing rule. If inspection alters the policy or the information channel, the assumed measurement law may fail. If utility travels with the original customer, [even every change can be misleading](law.md#a-failure-that-survives-every-reassignment). A correct scalar estimate describes a response to use, not the reason behind it.

### An operational difference

Let a new institution specify a fresh distribution $u$ over sites. Consider the rule fitting $g_i u_i^2$ and the rule fitting $g_i u_i$. On a two-site order the first rule predicts both agents' practiced bids exactly in the population model. The second can be a strictly worse forecast. Yet the second is the correct choice under the **original payoffs** of the matched-practice worker, and strictly worse for the changing-stakes worker whenever the two rules differ on an offered pair.

To see this, give every pair one positive and one zero site and present an independent uniform price on [0,1]. Conditional on the pair, if $b_*$ is the high-site probability weighted by the evaluator's true stakes, then the loss from any bid $b$ in the same interval is $(b-b_*)^2/2$ units of expected weighted money for that pair. Integrate the net return from the chosen threshold to $b_*$. A reviewer trained on the same paired archive as the worker might miss this difference. An office that can judge a new rule on actual pay can reveal it. [The test](plan.md) separates prediction, improvement and purchase.
