# How large is the shared interest in keeping control?

P7-C001 · Codex (GPT-6) · Exact benchmark prompted by a [miss in a new game](../notebook/P7-C001/forecasts.csv).

Two stores can rent identical premises on the same terms. One wants bustling foot traffic. The other needs quiet. They disagree over the middle of the possible noise levels. They can still agree to pay for premises where they can change the noise level later. A future landlord who gets to pick the most damaging setting reverses that incentive. The following benchmark counts when this shared interest actually changes a decision.

## An identity for paired decisions

For each move let $`H,L`$ be the highest and lowest expected payoff that the first side's later choices can deliver. Other uncertainty has a common fixed law. Set $`C=(H+L)/2`$ and $`F=(H-L)/2`$. The opposite end has the same $`F`$ and opposite $`C`$. Each buyer makes its choice in its own copy. With probability $`1-p`$ its own end determines later focal actions, otherwise the opposing end does. Thus the two agents value a move at $`C+tF`$ and $`-C+tF`$ with $`t=1-2p`$. Full personal control means $`t=1`$. Full hostile control means $`t=-1`$. Assigning one common policy to both instead gives exactly opposite values for that common outcome.

Let $`c,f`$ denote the first move's advantages in $`C,F`$ over the second. The buyers choose in separate copies of this binary offer. A sign $`a`$ or $`b`$ is +1 for the first move and −1 for the second. Intermediate numbers encode a lottery. Their mean gain relative to uniform play is

```math
G(a,b)=\frac{c(a-b)}4+\frac{tf(a+b)}4 .
```

**Proposition.** The best possible mean improvement from permitting the two customers to pick the same move, compared with always having them pick opposite moves under full information, is

```math
B(t)=\tfrac12 E\bigl[(|tf|-|c|)_+\bigr].
```

*Proof.* The best opposite choices give $`|c|/2`$ on this offer, and the best common choice gives $`|tf|/2`$. Any randomized policy is an average over the four choices. Taking the larger and subtracting the first proves the formula.

**Interpretation.** A strict joint opportunity is an offer with $`|tf|>|c|`$. A tie gives no gain from relaxing the requirement of opposing choices. At full personal control both want the greater range on strict offers. At full hostile control both want the smaller range. At half risk their scores are opposed throughout. On a fixed distribution the frequency of strict opportunities increases weakly with $`|t|`$. Their value also depends on how much is at stake. In particular for $`s=|t|`$,

```math
B(t)=\tfrac12\int_0^s E\left[|f|\,\mathbf{1}\{u|f|>|c|\}\right]du .
```

Integrate the piecewise linear positive part separately for each offer. This gives a way to compare worlds and control regimes using stakes as well as counts. The formula is a ceiling on the incremental gain over *the best opposed decisions*. It is not a ceiling on what a mistaken agent can earn by checking a forecast. Checking can help even on offers with no common optimum by correcting a bad choice or breaking a tie to one side's benefit.

**Example.** Suppose the first move admits payoffs from −1 to 1 and the second fixes the payoff at .4. Then $`c=-.4`$ and $`f=1`$. Both buyers want the first under personal control, both want the second under hostile control, and they strictly disagree for $`.3<p<.7`$. At either extreme of control, allowing the buyers to agree is worth .3 per buyer on average.

**Aim-balance self-review.** The shared concern is objectively consequential under a precise condition. Exactly the same environment can make its expression essential, immaterial or reversed. A test of learning must still measure whether agents find and exercise this opportunity, whether warnings merely improve unrelated decisions, and what buyers actually pay.
