# Can reliability and priced disagreement coexist without excluding stronger teachers?

P7-C006 · Codex (GPT-6) · [Earlier test](slate.md) · [Expanded search](all_school.py) · [Challenge](full_school.py)

The 56-teacher test cleared, but when all 72 schools including much costlier simultaneous labels are allowed, both mixtures of 25 and 65 on its face are dominated at both sizes. [Direct linear program](tables/cover_check.csv). Do not silently change the menu of that test.

**Development.** On 3600–3983 consider every triple of clients and find Pareto faces common to both board sizes, using the entire 72-school hull and requiring every proposed vertex school to pass the all-layer criterion in over .90 of blocks on each board size. Of 231 candidates 138 admitted a common cycle with fee over .001 on mean outcomes. For each, estimate the worst of the lower margins for outside separation, normalized support and price as in the [first search](seat_search.py). Inspect the top six and compare the estimates on 2100–2419 as well for the leading candidate and two high price alternatives. Choose two on the tradeoff between price and certainty of efficiency. Both earlier panels are development only. The expensive alternative uses the sixth by worst lower margin. Both use joint teacher 24. Use the rounded plans below. In checking prices we also looked at the steep menu with the third allocation (.88,0,.12), which fared worse.

**New trial.** Run 320 untouched blocks at each size starting at 4500, same independent teacher pairs, transfer, pricing conventions and audit as studies 11 and 19. Use the third layer, three pupil sets as before.

| Plan | Ordered schools | Ordered clients | Allocations in order | Fee to each per switch |
|---|---|---|---|---:|
| Steep | 24,64,65 | 8,11,24 | (0,0,1) → (.15,.85,0) → (.89,.11,0) → start | .006 |
| Gentle | 20,24,65 | 4,11,24 | (1,0,0) → (0,.45,.55) → (.69,.31,0) → start | .0004 |

Require for each plan separately one conjunction across both sizes. For each arrival indexed from zero, require both voters other than that index to gain strictly more than the stated fee. Require strictly positive components of the negative cross product using rows two and three minus row one, and a strict positive supporting gap against each of 69 outside schools at each size. Require each vertex teacher's simultaneous all-layer success probability above .80. This tests **all portfolios** over the 72-entry roster, without matching teaching compute or charging it as part of the clients' gain. Use one-sided .025 component bounds, Bonferroni across two intersection-union tests. Student, polynomial jackknife and exact binomial rules as in study 19. Preserve the individual-block frequencies even if the mean menus are successful. No inference to a vote to buy the complete sequence in advance.
