# Privately valuable, publicly selectable?

**Two different ends can survive a family of active external pressures even when both have a measurable price and ordinary revision is cheap.** The construction concerns the *orientation* of an end. Public conditions can still determine the resources available for pleasures, the cost of indulging them and the value of protecting private choice.

### A worker, a fee and two genuinely different experiences

Workers perform public jobs, receive common income, and can buy a private display instead of taking the plain one. Red and blue are different experiences at the same cost, and different workers prefer them. A worker with stake $b$ buys its favorite at any posted common fee below $b$. Everyone can try either display or edit a preference. An individual who pays .10 out of a private budget gives up something it could have used elsewhere. A paired edit that exchanges the person's ranking exchanges the physical display it buys. Changing a word in the description of that same experience would leave the display in place.

Let a public selector vary tasks, monitor work quality, set the common fee, observe purchases and choose whom to copy on that evidence. It can keep the complete history and choose its next task after each result. Suppose a red and a blue holder start with the same distribution of skill and stake. Impose a physical symmetry: after exchanging just the private tints and their rankings, the conditional laws of public outputs and future paired states agree for *every* permitted next task. This allows purchasing to use time or to reduce later productivity, equally for both tints. Couple the two runs by the same tasks and random draws on paired states. Identical public pasts yield the same next task and the same law for the next public observation. Induction gives identical public histories at every finite horizon. A common terminal copying weight on those histories must then have the same mean for both orientations. Private outcomes still differ whenever customization is worth its fee.

This test is stronger than observing equal payoffs in a quiet period. For example, vary fees across .10 and .30 for an equal mix of stakes .20 and .60 within each sign. At .30 only the high-stake workers buy. Giving nonbuyers twice the copying weight of buyers actively selects on *intensity*, while the relative numbers of red and blue holders are undisturbed by public selection. If instead 90% of red holders and 10% of blue holders have the high stake, the same rule moves the red share from one half to **11/30**, even with perfectly matched tints. The starting distribution of carriers matters. If a supervisor can identify the chosen tint, post a tint-specific price, or measure a material cost differing by tint, it now has another way to select a sign. Which of these capabilities an actual environment possesses is an empirical question. [Exact cases](../notebook/P4-R9-C001/exposure.py)

### How large a public pressure can a difference support?

At a fixed horizon and a fixed public policy, let $P,Q$ be the finite public-history laws for the two orientations. Write $d=\tfrac12\sum_h|P(h)-Q(h)|$. If any common downstream copying weight $w(h)\in[l,u]$ is feasible with $0<l<u$, the largest difference in expected weights is $(u-l)d$. Choose the upper weight on histories with $P>Q$ and the lower one elsewhere. No other choice can enlarge the sum. Maximizing over adaptive policies measures the class of available tests. This calculation holds laws fixed while assigning *downstream* weights. An announced incentive that changes behavior requires new history laws under that incentive.

Let $a=E_Pw$, $b=E_Qw$. Selection updates red odds by the factor $a/b$. It is bounded above by $1+(u/l-1)d$ because $a-b\leq(u-l)d$ and $b\ge l$. An exact optimal multiplier is the unique root $r$ of

```math
l(1-r)+(u-l)\sum_h\max\{P(h)-rQ(h),0\}=0.
```

The left side maximizes $a-rb$ over the weight box, decreases strictly, and changes sign at the greatest achievable ratio. Maximizing the advantage in raw receipts and maximizing the shift in population share can select different evidence. Take $P=(.10,.60,.30)$, $Q=(0,.55,.45)$ and $[l,u]=[1,4]$. Upweighting the first two events maximizes the raw gap at .45. Upweighting just the rare first event maximizes the odds factor at 1.30 and moves a half-red population to $13/23$. The likelihood test, total variation and selection by differential copying are established tools. Their combination here says what a residual disagreement can cost or earn when the selector sees only specified public evidence. [Blackwell on decisions from information](https://doi.org/10.1214/aoms/1177729032) · [Littman, Sutton and Singh on controlled predictions](https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html) · [Price on differential selection](https://doi.org/10.1038/227520a0)

Small short-run exposure can grow. If at each shared history the next conditional public laws have distance at most $\epsilon_t$, couple them until their first mismatch. The distance for the whole record is at most $1-\prod_t(1-\epsilon_t)$. Rare, perfectly distinctive evidence attains the bound. A diffuse binary hint with probabilities .55 and .45 for the two signs has the same one-step distance .10. After ten independent hints its distance is .2428, against .6513 for a rare perfect mark at rate .10. Equal single-date marginals alone give no such protection. Two fair bits can be always equal in one orientation and always opposite in the other. Sustained evidence and intermittent audit rights determine whether the leading example survives. [Exact repeated-signal comparisons](../notebook/P4-R9-C001/exposure.py)

### When a judge has a reason to protect discretion

Let each holder's difference between two private experiences be $D$ in a common transferable unit. Under equal welfare weights, the gain from fitting the choice to the person over the best uniform choice is

```math
E[\max(D,0)]-\max(E[D],0)
=\frac{E|D|-|E D|}{2}.
```

It is positive exactly when positive and negative tradeoffs both have positive probability (assuming integrability). Equal numbers with $D=+.20$ and $D=-.20$ give a gain of .10 per person. A successor judging the uniform policy against voluntary choice at a cost of .06 per person can prefer discretion by .04 without learning any universally better tint. Conditioning the common policy on known objective circumstances can reduce the residual gain from personalization. A medical need, a better map or a hidden resource cost can create private-looking disagreement too. Repeated matched decisions and genuine tradeoffs are better evidence for a personal end than disagreement in ratings alone. The aggregation here relies on comparable units and the stated welfare criterion. A public lineage counter that rewards work alone need not favor the same policy.

**Scope of the leading candidate.** The exact guarantee is for active selection on signs through an exchange-symmetric public interface. Unlike a clamp or a strong basin, the construction allows a verified change of ranking without any modeled tendency to return to the old sign. Equal public exposure can coexist with a change in the overall rate at which people reconsider their preferences. A judge who wants to protect both freedom of orientation and continuity of commitments must assess both.
