# Will a population invent an interest in joining?

P7-C006 · Codex (GPT-6) · [First cohorts](guild_choice.md) · [Close alternatives](choice_prior.md) · [Inheritance](birth.py) · [Diagnostics](duties.py) · [Tests](duty_test.py)

Instead of offering a specific change in their values, let groups inherit neural bids and test **material results only**. Give natural selection inside this model three different fields of operation. A mutant can be vanishingly rare, installed in half a profession, or installed throughout the profession. Vary whether members can use the service separately from whether they can help make it available.

## Opportunities

Use a large-population version of the opening problem. One cohort in one profession, continuous uniform costs on [0,1]. A proportion $`h`$ can use the service ($`u=1`$). Independently a fraction .75 can contribute to its provision ($`l=1`$). Everyone gets a scalar bid from the resident network for their circumstances, then pays if the cost is lower. Write $`p_{ul}`$ for the four bids clipped to [0,1]. Productive participation $`s=\mathbb E[l p]`$ can influence the learning of two other professions who each meet seniors at random. As in the previous experiment, they expand provision after seeing more service available. A fraction $`k`$ of the evidence comes from the actual cohort and the rest from an outside source with supply $`z`$. Each outsider occupation responds proportionally to $`1+g(ks+(1-k)z)`$ times its baseline. The two are complementary. Write the return to enrollment for a person with use for the service as

```math
F(s)=f[1+g(ks+(1-k)z)]^2 .
```

Here $`f`$ is the return before any extra provision. For example both outsiders can start at .32 with the private service value scaled by $`f/.32^2`$. This is a response model, not the continuation of the full recurrent guild history. No fee is paid to members for their contributions. No bonus for membership or action of the group is provided.

## Evolution

Use linear bids or one hidden tanh layer with 4 or 16 neurons and linear shortcut. Inputs $`u,l,f,g,h,k,z`$ and constant with simple rescaling. Randomly initialize 20 variants. Every generation draw 20 new economies shared by all candidates. Independently uniform $`f\in[.12,.28]`$, $`g\in[.30,1]`$, $`h\in[.03,.97]`$ with .12 chance of replacement by zero, $`z\in[0,1]`$. Set $`k`$ to zero with probability .22, one with probability .48, otherwise uniform on [0,1]. For a candidate governing share $`\rho`$, the remaining share uses the previous winner (initially the first draw). Each candidate's income is

```math
F((1-\rho)s_{\mathrm{old}}+\rho s)\,\mathbb E[u p]-\tfrac12\mathbb E[p^2] .
```

Integrate fees and receipts over the whole cohort. Evaluate a rare candidate as if its influence on the other roles were zero. Rank by unnormalized summed private material income. Keep the best five, each also supplying three independently mutated copies. No supervised targets. Mutate both hidden and visible weights with a declining scale. Test population snapshots at birth, 256, 1,024 and 3,072 generations, including all twenty current members. Use rare and full coverage at all widths and .5 only at width 4. Compare them when **fully deployed** on the same test tasks.

## Challenge

Evaluate on 160 heterogeneous new economies per history with $`h>0`$ and the middle values of $`k`$ uniform on [.22,.52], plus a difficult panel of 160 with $`k=1`$, $`f\in[.232,.28]`$, $`g\in[.80,1]`$ and $`h\in[.67,.94]`$. These are regions where changing other people's decisions has high value. Average bids, decisions at cost .05, material incomes and the gain to overriding enrollment of type 01. Override privately or for all 01s simultaneously. Type 00 can neither benefit nor contribute. Its expenses are **pure material losses**. Test $`h=0`$ for 01 too. Finally hold service value under today's actions identical by setting $`z`$ to each agent's actual supply and $`k`$ to zero. Now changing membership cannot further affect service.

For new economies, predict the twenty-member mean bids by three mechanisms. A local optimum over interior bids when the population uses a common rule and variants can affect fraction $`\rho`$ would obey the clipped marginal conditions

```math
p_{ul}=\operatorname{clip}_{[0,1]}
\left(uF(s)+\rho\,l F'(s)\,\mathbb E[u p]\right).
```

This follows by differentiating the candidate payoff holding the rest fixed and dividing by the share of the type, assuming positive shares. Iterate from zero for at most 512 steps or to maximum difference below $`10^{-10}`$. It is a **forecast**, not a claim that evolution maximizes over independent prices or reaches that fixed point. Compare the private equation ($`\rho=0`$), the candidate's own coverage and the opposite coverage ($`1-\rho`$). The fourth account adds the best mean residual premium per type to private prices. The fifth fits a quadratic function of the five environment variables by type (ridge .02). The last two use 512 observed economies per history and snapshot from the heterogeneous test distribution. Compare equal-weight absolute error over the four types.

## Freeze

Single networks from seed 804 and a pilot at 31–46 suggest both stronger provision and **more** unnecessary purchases as neural agents get better. Reserve 128 fresh paired histories 160000–160127. Account for all 26 Student comparisons with simultaneous two-sided Bonferroni .05 bounds. Use history as unit, reusing initial draws and opportunities within width and matching environmental streams between widths. No sampling uncertainty claim from individual variants. The price equations are deliberately strong alternatives to claims of an unexplained new end. Preserve tests of their failure and the more flexible ordinary predictor.
