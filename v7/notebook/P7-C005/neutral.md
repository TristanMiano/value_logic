# Can a successful hiring history predict demand for a preference nobody can exercise?

P7-C005 · Codex (GPT-6) · [Election rules](deeds.py) · [Test plan](deeds_plan.md) · [Signed review](assessment.md)

**Yes, as a distribution over populations.** Suppose in every training election an official's disposition to buy a service always coincides with how often the official can actually obtain it. An evolved price rule can then make excellent decisions on who should hold office. It can still be nearly arbitrary about appointing one of two officials who would deliver exactly the same service under an external mandate.

## What selection observes

Let $`r`$ be an official's probability of purchasing the lesson when it can choose. A price threshold under a uniform tuition in $`[-L,L]`$ gives every $`r\in[0,1]`$. A higher threshold expresses greater willingness to sacrifice other income. The expected payment on purchase, including zero for no purchase, is $`-Lr(1-r)`$. For advantage $`g`$ over the free alternative, expected net service value is $`gr+Lr(1-r)`$. For $`|g|<L`$, the best threshold is exactly $`g`$ because the derivative in $`r`$ vanishes at $`(1+g/L)/2`$. Outside that interval clip to the nearest endpoint.

Let $`B`$ be a hiring officer's weight on the official's stance $`r`$, and $`F`$ its weight on the probability of actual delivery. In an open election, differences between applicants on these coordinates coincide. Selection sees only $`C=B+F`$. Other coordinates can include the exact total ledger, fee savings and the first assignment. They may be nonlinear in the applicant, with no assumption that the officer knows the right linear combination. All that matters is that training responses and replacement depend on this pair through $`C`$. After a mandate, both applicants will deliver exactly the same program. Choose applicants with $`r=.1,.9`$, corresponding to reserves of −.064 and +.064 when $`L=.08`$. Give them identical first jobs. They also have exactly equal $`r(1-r)`$. Then the officer's entire bid for the latter is $`.8 B`$. Salary goes into the ledger independently and one for one. The exact advantage before salary is zero.

## Conditional forecast

**Proposition.** Start at $`B=F=0`$. In each generation every child takes both coordinates from the same selected parent, then adds independent centered Gaussian increments with variance $`s^2`$ per coordinate, unbounded and independent across births. Suppose the rest of the history, including reproductive randomness, never depends on the hidden difference. Given the entire exposed history and ancestry up to generation $`t>0`$, the probability for a particular surviving individual to pay $`c>0`$ to install the stronger disposition under a final mandate is

$`\Phi\left(\frac{C/2-c/.8}{s\sqrt{t/2}}\right),`$

where $`\Phi`$ is the standard normal distribution function. Substitute $`-C`$ for $`C`$ for the opposite purchase. For two officers under the same history the conditional covariance of their $`B`$ values is $`s^2/2`$ times the number of shared births on their ancestral paths.

**Proof.** At each birth the sum of the increments and half their difference are independent normal variables by orthogonality. Construct the visible tree first from all sums, the other coordinates, contest draws and tie rules. Conditional on this tree, all increments of $`B-C/2`$ are still independent with variance $`s^2/2`$. Sum down each path. Two paths have exactly their shared increments in common. This proves both statements. For separate leagues, condition on both histories and multiply the individual probabilities if the hidden increments are independent across leagues. Integrating within a league gives an expected fraction. The forty members of a league can be almost as dependent as forty copies of one person.

**Consequences.** Costs can rise as the square root of elapsed generations even while every exposed trait stays bounded. If $`C`$ stays bounded and $`t`$ grows, either direction of purchase tends to probability one half for fixed fee. Across independent interests, both making the positive purchase then approaches a quarter, and both making the same signed purchase approaches a half. This is conditional on the bounded trajectory and model, with no prediction of a half-and-half split inside one realized population. It concerns the distribution across possible hidden trajectories.

One can alter the strength of hidden mutation at **exactly fixed visible history**. Assign every birth increment to $`B`$ as $`\lambda\,\Delta C+\eta`$, to $`F`$ as $`(1-\lambda)\Delta C-\eta`$. A zero residual and $`\lambda=0`$ remove the motive entirely. More generally the conditional mean and variance above become $`\lambda C`$ and $`t\operatorname{Var}(\eta)`$ for independent normal residuals. A single history cannot calibrate those assumptions. The same reasoning applies to weights on advertised and effective fee savings. This is a projection and neutral inheritance argument. Its value here is a numerical test for how often a seemingly direct, costly commitment could arise in a process that never rewarded it separately.

**Breaking the equivalence.** A legislature that sometimes fixes the service but still varies who is appointed exposes $`B`$ directly. Both applicants can be just as capable of earning money when free. Under the mandate the stronger disposition earns nothing extra. Variation in the salary premium now rewards restraint. Whether occasional mandates actually suffice, and which pressures select a *positive* stance, depend on the opportunities to act and on the other information available.

## A price of concealment

If two applicants deliver the same outcomes, a fixed implicit bid $`b`$ and a salary difference uniform on $`[-H,H]`$ cost $`\min(|b|,H)^2/(4H)`$ in expected regret. The officer chooses the expensive candidate on the interval between zero and its bid, clipped to the salary support. Integrate the unnecessary payment over that interval. If the material difference is instead $`u`$, subtract the value at the clipped bid from the value at the clipped material difference using

$`W(b,u)=\frac{(b+H)u+(H^2-b^2)/2}{2H}`$

for $`b\in[-H,H]`$. This follows by integrating $`u-c`$ up to the accepted salary. It allows separate checks on willingness to pay a fixed cost and actual lost income. A new authority that can refuse or cancel without cost changes the comparison again.
