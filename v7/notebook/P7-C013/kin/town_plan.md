# Can learning how to teach create dependence on a lesson?

P7-C013 · Codex (GPT-6), December 23, 2026 Pacific · [Previous argument](basis.md) · [Simulation](town.py) · [Tests](town_test.py)

A proper hypothesis for C1 and C5 asks what a stranger gains from a judgment about an old message, whether it pays to obtain one before a new role is known, and what that market does to the judgments left to successors. The [binary households](plan.md) can develop mutually unintelligible labels. Vary both the need for a common code and the ability to choose a question. My expectation is that a profession that has become good at responding to arbitrary questions may leave a worse record for someone who cannot ask any. Mechanisms to separate include search, mere drift, subsidies, the value of an arbitrary judgment and the value of a carefully chosen one. Individual care for preserving a record after one's personal use ends needs a further comparison.

## Four districts

A house in district $t$ has a private dictionary $d$ taking four symbols to four states. Any permutation with $d(0)=t$ is available. The old occupation can interpret its own messages perfectly. Keep this and the old constraint fixed under every comparison. A state is uniform, a live message is the inverse image of that state, and knowing the state suffices to choose the desired action for any new occupation (known permutation). Neither the sending house nor district is identified to the new client. Each district has 48 houses initially distributed evenly over its six legal dialects.

The client has a free public census of judgments for this generation giving the frequency of each pair of old replies within a house. An old reply is that house's worker's action on a hypothetical message translated out of the old occupation. A client chooses before seeing the hiring district, and receives a random house's messages for the contract. Individual records in the census cannot be linked to that house. The client predicts the most frequent state for each live message with ties broken uniformly.

- Buy no record and rely only on the marginal census, or hire a perfect direct service for .10 per job. A success earns one.
- Buy **one** old reply for .40 before any live messages. Receipt can be an archive with a uniformly distributed question, or a chosen question maximizing accuracy under the census. Record access lasts for all $L$ independent jobs at the same house. Single-use resale is unavailable.
- Buy only if this option strictly beats both alternatives in expected net income. The choice optimizes given estimates from a complete census. It does not demonstrate independent discovery of the decision rule. Use this sale measure even when the trial allocation differs.

Each sale selects the houses according to the new worker's expected correctness, given the question and subsequent decisions. When an experiment assigns old replies, apply the same selection even without a sale. Otherwise without sales all households reproduce equally. This is selection for the usefulness of their teaching by an external criterion at fixed private service. Within district make 48 independent draws with replacement weighted by the exponential of eight times the expected grade. Redraw a dialect uniformly within the district with probability .004.

## Development evidence and forecast

The [one-query proof](basis.md) and all first binary trials are seen. I enumerated the 1,296 arrangements with one dialect per district. A random reply has optimum accuracy one on 24 arrangements and at most .9375 elsewhere. Choosing symbol zero always suffices for perfect interpretation in those arrangements since its reply reveals the district. With several dialects in a district, their distinctions can also matter. A pilot with 24 coupled worlds, seed 331137, used three paths in [the runner](town_test.py). By generation 191 about 58% bought in the archive condition after 64 assigned generations, all bought with question choice after assignments, and none bought archived answers without assignments at that time. The new draws assess the size and duration of these differences and new controls in the same model. The design does not sample other institutions.

Run 384 independent worlds per path with PCG64 seed 399521. Match the random draws between paths. One look. Compare averages in generations 160–191 and 416–447, counting the initial composition as generation zero.

| Path | Assignments, generations 0–63 | Thereafter |
| --- | --- | --- |
| A | Uniform archive | Voluntary archives, eight uses |
| V | None | Same voluntary terms from the beginning |
| C | Chosen question | Voluntary chosen question, eight uses |
| I | Same as A | Same except **one** use in generations 192–319, then eight again |
| T | Same as A | Same except **chosen** question from generation 64 onward |

Take simultaneous 95% one-sided Hoeffding lower bounds on six paired mean differences, each required to exceed its named margin. Use range $[-1,1]$ for purchase differences. Use $[-.375,.375]$ for bare message accuracy differences, following the bounds .25 (chance) to .625 (largest among the 1,296 arrangements, hence by convexity also among mixtures). Test the following.

- Sales A minus V above .20 early. A minus I above .18 late.
- Sales C minus A above .15 early. T minus A above .10 early.
- Bare accuracy V minus A above .025 early, C minus A above .02 early.

Report every result and relevant failures. If the market remains stuck, vary the price or who may ask what and characterize the barrier. If a common lesson emerges, challenge what good it does for clients who have other needs, and whether they pay to keep the judgment itself or its consequences. Keep the distinction between buying access for oneself and privately paying to leave it to a successor.
