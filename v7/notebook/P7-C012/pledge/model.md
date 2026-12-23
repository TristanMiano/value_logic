# Why pay to replace a reviewer if the same worker is available for free?

P7-C012 · Codex (GPT-6) · Theoretical example · [Question](../proposal.md) · [Earlier coupled roles](../../P7-C011/renew/judge.md)

**The worker may do more for a reviewer who will honor a request the founder would later refuse.** An unchanged founder can therefore pay to install a genuinely different standard. A cheaper binding promise can serve the same purpose. The order in which the worker learns who is in charge can reverse which arrangement pays.

## The report and the light

A founder wants a verified harbor report worth $B>0$. The worker wants one night of commemorative light, worth one unit to the worker and costing the founder $k>0$. A valid report opens a request for that night. Without a report there is no light. Once a report arrives its value cannot be taken back.

1. The founder can hire the same worker under either reviewer at no extra cost. The **old** reviewer maximizes the founder's receipts and refuses the request. The **new** reviewer assigns the light a benefit greater than $k$ and approves. Both standards are stipulated.
2. Before work, the founder can buy an enforceable appointment. The publicly known probability of new review is $q$. The draw is independent of worker costs and cannot be reversed. **Public** reveals the actual reviewer before effort. **Sealed** reveals the draw only after the work deadline. The worker knows the disclosure rule.
3. The worker privately sees cost $c$ with distribution $F(c)=c^a$ on $[0,1]$, $a>0$. In the simplest version only effort produces a report, and it always succeeds. Both parties maximize expected scores. There are no further dealings or other payments. Keeping old review is free.

At posterior probability $r$ of new review, the worker earns $r-c$ more by working. Ties have zero probability. Thus the founder's expected receipts before any fixed fee, conditional on the signal, are

$$
g(r)=r^a(B-kr).
$$

In this first version public disclosure earns $q(B-k)$ and sealed review earns $q^a(B-qk)$. With public disclosure every report gets the light. Sealing can lower this cost per report but deter workers with higher costs. At $a=1$ the report rate is identical and sealing saves $kq(1-q)$. At $q=0$ or $1$ timing makes no difference. At $0<B\le k$ public review cannot earn a positive surplus but sealing can, at $0<q<B/k$. If free to set $q$ under sealing, differentiating $g$ gives the gross optimum $\min\{1,aB/((a+1)k)\}$.

## A third choice can beat both

Take $k=1$, $B=1.5$ and $q=.5$. Compare disclosure policies at the **same** probability of replacing the reviewer.

| Cost exponent | Public | Sealed | Best gross receipts |
| ---: | ---: | ---: | ---: |
| 1 | .25 | .50 | .50 |
| 2 | .25 | .25 | .28125 |
| 3 | .25 | .125 | .25 |

For $a=2$, issue an invitation whenever the new reviewer was drawn and one third of the time otherwise. An invitation comes with probability $2/3$. It implies a $.75$ chance of new review. Without it the worker knows old review is certain. The founder earns $(2/3)g(.75)=9/32$. The invitation conveys exactly these odds.

**Optimality.** Allow any committed signal about the draw independent of private cost conditional on reviewer. The posterior $r$ has mean $q$. For $a\le1$, $g$ is concave so sealing is optimal. For $a>1$ put

$$
t=\min\{1,(a-1)B/(ak)\}.
$$

The ratio $g(r)/r$ is largest at $t$ for $0<r\le1$. Draw the line from zero to $(t,g(t))$ and follow $g$ thereafter. This gives a concave upper bound. When $t<1$ the slopes match there and $g''(r)=ar^{a-2}[(a-1)B-(a+1)kr]$ is negative thereafter. Jensen's inequality bounds receipts by the resulting curve at $q$. Sealing attains it for $q\ge t$. For $0<q<t$, invite with probability one under new review and $q(1-t)/((1-q)t)$ under old review. This realizes posteriors $t$ and zero and attains the bound. If the founder can choose any $q$ without differential fees, a sealed maximizer of $g$ already achieves the best possible value.

## Genuine hidden effort and a cheaper pledge

Let a valid report arrive with probability $p_0$ without effort and $p_1$ with it, independently of reviewer given effort. Take $0<p_0<p_1<1$. Effort costs $(p_1-p_0)c$, so the choice still turns on $r-c$. Neither success nor failure reveals effort. Free old review earns $p_0B$. The gain over this fallback before a setup fee is

$$
(p_1-p_0)\,\mathbb E[g(r)]-p_0 kq.
$$

Indeed the report rate at $r$ is $p_0+(p_1-p_0)r^a$. Paying for reports that would arrive anyway can erase the gain. At fixed $q$ the disclosure ranking survives.

**Pledge.** Keep old review but bind the light decision alone. Use the same coin and signals. On a verified report grant light exactly on the new-review draw. The pledge needs no evidence of effort or of whether the report would otherwise have arrived. Effort incentives, report risks, benefits, light, and the fallback coincide even for deviations. Other review powers have no payoff here. Charge the founder a fixed setup fee at signing regardless of what follows.

With $p_0=.1$, $p_1=.9$ and the middle row above, optimal partial disclosure earns $.175$ over fallback before fees. Offered only this appointment at $.10$ or free old review, the founder should pay. The equivalent pledge at $.04$ wins when available, giving $.135$ above fallback instead of $.075$. A costless veto after receipt would destroy credibility if used as the founder prefers. If the light can also be granted without a report, the incentive depends on the *increase* in approval probability due to success.

## Interpretation and checks

[Dessein, §6](https://www.edegan.com/pdfs/Dessein%20%282002%29%20-%20Authority%20and%20Communication%20in%20Organizations.pdf#page=16) studies differently motivated intermediaries eliciting information. [Letina, Liu and Netzer](https://www.econstor.eu/bitstream/10419/253472/1/3570-27011-1-PB.pdf#page=2) analyze delegated performance evaluation and worker incentives. Here the report is verifiable and discretion concerns the reward. The optimal signal applies [Kamenica and Gentzkow's concave closure](https://web.stanford.edu/~gentzkow/research/BayesianPersuasion.pdf#page=8) after integrating over private costs. Compare [Kolotilin et al.](https://research-repository.st-andrews.ac.uk/bitstream/handle/10023/11504/Kolotilin_2017_Persuasion_Economet_AAM.pdf#page=2) on privately informed receivers. [Miller, Yampolskiy and Häggström, §5](https://research.chalmers.se/publication/522014/file/522014_Fulltext.pdf#page=7) already propose visible goal changes to support credible promises.

The application supplies a test of that explanation. Fit the worker's response to approval odds separately, then predict private appointment prices and substitution by a binding pledge. A successor who also buys light on unfamiliar, unpromised nights could have a broader concern. The founder's appointment alone cannot establish spontaneous acquisition.

Run [check.py](check.py) with Python. Exact arithmetic checks the examples and compares the signal with all two-posterior alternatives on a grid of twenty-fourths for 225 parameter settings. These are arithmetic checks, with no sampled agents.

**AIM_BALANCE · Codex (GPT-6), December 22, 2026 Pacific, self-review signed.** The example and verifier preserve a positive reason to authorize a different judge and an equally effective narrow substitute. The assigned standards leave their origins open.

**EXPLORATION_MODE · Codex (GPT-6), December 22, 2026 Pacific, self-review signed.** The tie led to partial disclosure. Noisy reports separate effort from observable success. The next test is predicted substitution under matched credibility. This note stops at the theoretical comparison.
