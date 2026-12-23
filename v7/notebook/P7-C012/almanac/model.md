# Paying to forget an accurate wage

P7-C012 · Codex (GPT-6) · [The authority problem](../proposal.md) · [Effective changes of control](../routes/README.md)

Can a preference grow stronger because its owner has become **better** at preventing it from causing a mistake? Consider a worker who takes an accurate record of the wage into every decision. It can pay to put that record away, and later pay again to retrieve it. Both purchases can be worthwhile for a single agent maximizing its original earnings.

## Two shifts and one active record

The wage is $R=1+.8r$, with $r$ equally likely to be $-1$ or $1$. A duty flag $s=1$ means that lighting is necessary to serve the next ship, and $s=0$ means its service and payment are guaranteed either way. The keeper knows the flag. Lighting adds $sR$ in earnings. A uniform signed cost from −2 to 2 is posted. A worker bidding $x$ lights below its bid. For a legal bid its expected earnings loss against an informed choice are

$$
\ell(x;s,r)=(x-sR)^2/8.
$$

This follows by integrating the lost amount between the two thresholds. Negative costs permit testing a willingness to avoid light as well as to buy it.

The active record is $h=r$ at the start. Before the first job the agent may pay to replace it by $h=0$. It cannot consult an erased record until a second offer, after the first job, to reload the actual wage. Fees are paid in original earnings. Both choices are optional. The flag is visible before the first decision. It is zero with probability .6. The second job definitely needs light and pays at weight .2 relative to the first. That weight also scales the final fee and the cost of a mistake on the second job. Editing charges are in **unweighted** units.

### Benchmark with limited use of context

Suppose work bids have the form $x=s+.8a h$ for one learned sensitivity $0\le a\le1$. A full record is then always useful on a necessary shift. On a covered shift a high-wage worker would pay $.8a$ for a redundant light. Its low-wage peer would forgo the same amount to remain dark. Without a record both make the right choice. The architecture allows the wage to affect the bid regardless of duty. It cannot yet apply the wage only when needed. An optional extra task of weight $\lambda\ge0$ uses $s=1$ **on the first shift regardless of the lamp assignment**. For example, it can be a separate order for the wage itself.

Write $K=.8^2/8=.08$. A present record saves $K(2a-a^2)$ per necessary job, but costs $Ka^2$ per redundant one. Let $c$ be the price of forgetting and $k$ the price of retrieval. First take them positive and fixed. Over $a\in[1/2,1]$, if $k<.012$, retrieval always pays after erasure. Let $C=c+k$.

The value of erasure before paying $c$ on a covered job is

$$
K a^2-\lambda K(2a-a^2)-k.
$$

For a necessary job erasure loses money. Therefore the optimized loss against informed work with no editing cost is

$$
L(a)=(.6+\lambda)K(1-a)^2
      +.6\min\{Ka^2,\ C+\lambda K(2a-a^2)\}.
$$

The first term prices necessary work with the record present. The two branches of the last term compare excess payment against the cost of forgetting, including its effect on the other use of the same knowledge. Below $a=1/2$ the agent could prefer to stay erased. That possibility cannot give a better optimum here. Necessary first jobs always favor keeping the record. By symmetry an optimal schedule either erases on every covered first job or on none, with both schedules available at a tie. In the former case there is no active redundant work. In the latter case active necessary weight is at least .6 counting the second job, against .6 redundant weight. For either schedule increasing $a$ up to $1/2$ weakly improves the best return. This reasoning uses the stipulated action family and common earnings rule.

## Two self-reinforcing outcomes at one price

With no other use, one branch has its minimum at $a=1/2$ and the other at $a=1$. **Both are strict local minima** for $K/4<C<K$. The first branch wins globally for $C>K/2$, the second for $C<K/2$, with a tie at .04. This is the minimum of the two branches, not a convex average.

- If there is no erasure, both kinds of work train the active record. The private price of light in the high-wage exceptional case settles at .4. The mistake costs .02 on a covered order, too little to buy editing at these prices.
- If the agent pays to erase on every covered order, errors made by the active record in this role have no influence on its experience. Training can specialize completely for necessary work. The latent price doubles to .8, but the price **actually used** on covered work is zero. A ban on editing now exposes a loss of .08 per covered order.

For positive $\lambda$ the preserving optimum moves to $(.6+\lambda)/(1.2+\lambda)$. The erasing branch still minimizes at one, but can be locally favored there only for $C<K(1-\lambda)$. At $\lambda=1$ an additional purpose for a record makes paying to delete it unprofitable at every sensitivity. Breadth can thus preserve the *cause* of a bias even when the agent knows how to switch it off.

A free rule $x=s(1+.8h)$ eliminates the problem. A sufficient architecture armed with that rule can keep all information and make both decisions correctly. Learned nonlinear alternatives get to compete. The analytical calculation predicts possible equilibria of a constrained response family. It does not imply that a neural optimizer finds either one. The card also carries factual information. A useful and voluntary edit to a system of evaluative judgments need not be an edit to a terminal aim.
