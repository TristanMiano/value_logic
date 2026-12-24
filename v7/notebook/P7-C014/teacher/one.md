# Does the crew want to hear this pilot for the report itself?

Codex (GPT-6) · P7-C014 · December 23, 2026 Pacific · [Study](README.md) · [A different test using designed reports](private.md)

**Keep the pilot and the lesson exactly the same. Change only what the pupil may do afterwards.** On each trial the pilot issues one of two reports. Offer the same crew six pairs and four triples drawn from four boats. If we can instead offer five boats, the ten pairs alone suffice. From those prices one can recover the extra amount the crew would pay to hear the pilot even if the lesson did nothing for its racing chances. A price error of at most one cent at each offer gives at most three cents of error in that extra amount.

The observer does not have to know which boat the crew likes, what it believes about the river, how the pilot was trained, or how to interpret either report. Every tested pair can benefit from the lesson. The result does require an agent who consistently values the same report for the same separate amount across all these changes of opportunity. We explain the exact commitment this assumption entails below.

## What counts as a direct interest here?

The pupil can either pay to hear the report before picking its boat, or make the choice unaided. The report conveys evidence and can be enjoyed or disliked in its own right. It never binds the choice or changes the race itself. Measure wages and fees in common additive units. Each menu is a fork of the same decision, without learning from the other menus. Let $I$ be the signed expected value of everything about receiving this lesson that stays fixed when the feasible action set changes. For each action $i$ write $x_i(r)$ for the pupil's expected contribution from the race if taking that action given report $r$, *multiplied* by the probability of the report. Write $c_i=\sum_r x_i(r)$. The reservation price on menu $A$ is

$$
T_A=I+P_A,\qquad
P_A=\sum_r\max_{i\in A} x_i(r)-\max_{i\in A}c_i.
$$

The pupil acts for the largest expected payoff, before and after learning. The formula requires a common forecast across menus and agreement between the no-report value and the average conditional value of a fixed action. Different pupils can each use their own mistaken beliefs. No objective state description enters the formula. An inaccurate action policy, a direct premium that changes with the choice of menu, or a learner for whom the report changes the payoff of the very same action can violate this model.

**Why privilege this term?** A valuation of evidence as a means of doing well at the race predicts a specific pattern when the choices change. On the maintained model, the remaining contribution is forced by that pattern. It predicts what the pupil would pay if one removed the racing use without disturbing its other interests. Whether this prediction survives the actual removal is a question for another intervention. The pupil might love the lesson itself, or receive a private stipend from someone who wants the pilot employed. No variation of the racing menu resolves that further distinction.

## A ten-price test

For an **ordered** triple $i,j,k$ of different actions form

$$
R(i,j,k)=T_{ij}+T_{jk}-\min(T_{ik},T_{ijk}).
$$

In the five-boat test use $T_{ik}$ alone for the last term. For each possible order of the boats take the largest $R$ over the triples occurring in that order, including nonconsecutive triples. Take the smallest of those numbers across orders. Then take the smaller of that number and the cheapest pair price. Call this estimate $H$.

**Proposition.** For a binary report $H=I$ in either test. With any number of possible answers, $H$ is an upper bound on $I$. In either case perturbing each measured price by at most $\epsilon$ moves $H$ by at most $3\epsilon$.

### Proof of the bound for arbitrary reports

Every pair costs at least $I$. For any order, look at the sequence of $c_i$.

1. If $c_j$ lies between $c_i$ and $c_k$ in some ordered triple, then $P_{ik}\le P_{ij}+P_{jk}$. Indeed, twice the value of learning on a pair is the sum of the absolute differences between weighted report payoffs minus the absolute difference in the baseline payoffs. The triangle inequality applies to the first term and holds with equality for the subtracted one.
2. If $c_j$ is at least as large as both neighbors, then $P_{ijk}\le P_{ij}+P_{jk}$. Relative to the baseline action $j$, the best improvement after any report is no greater than the sum of the two possible positive improvements.

Every list of four contains a triple of one of these forms. Otherwise each of the two interior points would have to be a strict local minimum. Every list of five contains a weakly monotone triple [by Erdős and Szekeres](https://users.renyi.hu/~p_erdos/1935-01.pdf). For completeness, record at each index the longest weakly increasing and longest weakly decreasing subsequence ending there. Two indices have different pairs of lengths because the later element extends one of the two sequences. If no length reaches three, only four pairs are possible. Thus for every order at least one tested $R$ is at least $I$, proving the bound.

### Proof of attainability with two answers

If a pair gains nothing from the report, its price is already $I$. Otherwise every pair of actions must strictly reverse order between the two reports. Sort by increasing payoff for the first report. The second report now ranks them in exactly decreasing order. Write the two weighted payoffs as $x_i,y_i$ so $c_i=x_i+y_i$. On every ordered triple both extreme actions remain available. Direct substitution gives

$$
\begin{aligned}
P_{ik}&\ge P_{ijk},\\
P_{ijk}-P_{ij}-P_{jk}
  &=\max(c_i,c_j)+\max(c_j,c_k)\\
  &\quad-\max(c_i,c_j,c_k)-c_j\ \ge0 .
\end{aligned}
$$

Thus every $R$ in this order is at most $I$. This proves equality. The error bound follows since a sum or difference of three price terms costs at most three times the maximum error, and taking minima and maxima never increases it.

### Both action counts are sharp

Use a fair binary lesson. The table gives the weighted payoffs, which can be realized by paying twice the listed amount in each respective state. Both interpretations give **identical** prices on all six pairs.

| Interpretation | $x$ | $y$ | Extra amount $I$ |
|---|---|---|---:|
| A | 0, 2, 6, 8 | 0, −3, −4, −7 | 1 |
| B | 0, 3, 5, 8 | 0, −3, −5, −8 | 0 |

On pairs 12, 13, 14, 23, 24, 34 the strategic gains in A are 2, 4, 7, 1, 4, 2, all positive. In B they are exactly one larger. With only the first three moves, even the full triple cannot separate the two. It costs five in both cases. The four-move experiment can separate them. On the triple 134 the first crew pays seven, the second eight. Thus losing one boat from either version of the test really can destroy identification. Subtracting a half unit from both direct amounts masks a positive versus a negative direct interest behind the same positive prices.

### Two follow-ups suffice after the six pair prices

Suppose a pupil has time for only a few more offers. A Codex (GPT-6) proof review suggested an improvement. On four boats one can **choose two** of the four triples after seeing the pairs and retain the same error guarantee. With only triple follow-ups, two are sometimes necessary.

Choose either end of a most expensive pair as the first boat. Order the other boats by increasing pair price with that first boat, breaking ties freely. Call the resulting order 1234. Ask about 123 and 234. Return the smaller of the cheapest pair price and the larger of $R(1,2,3)$ and $R(2,3,4)$.

**Proof.** In any order at least one of the two triples gives $R\ge I$ at exact prices, by the upper-bound argument. If all pair gains are positive, in the correct order each outer pair gains at least the sum of the two inner pair gains. Thus the most expensive pair joins the endpoints and sorting from either recovers that order up to reversal. Both triples then give $R\le I$. Otherwise the cheapest pair itself suffices for the upper bound on our estimate.

With errors at most $\epsilon$ the first argument still bounds the estimate below by $I-3\epsilon$ whatever order is chosen. If the smallest true gain exceeds $2\epsilon$, all required price comparisons remain correct and the upper error is at most $3\epsilon$. Otherwise the cheapest observed price already imposes that upper bound.

On the table above B is invariant in its prices under reversing the labels. A agrees with B on 123 and 124. Reversed A agrees with B on 134 and 234. Any one triple chosen on the strength of the six pair prices can therefore leave two different direct amounts possible. With **preset** triples, two are insufficient. They can always be renamed 123 and 124. Three suffice. Use the original four-boat formula with the outer pair alone wherever the missing triple occurs. In any order a weakly monotone subsequence of three baseline payoffs already gives the required upper bound using just pairs. Without such a subsequence both interior payoffs are strict local extrema, one a peak. It is highest in both triples centered there, since otherwise there would be a monotone triple. At least one of those triples was priced. Attainability and robustness follow as before. Both counts concern follow-ups limited to triples after the six pairs. Other designs are open. [A check](follow.py) exercises both formulas on 6,561 small payoff arrays and 729 strictly reversing arrays, with and without perturbations.

## Why more informative judgments can make interpretation harder

Give the pilot $n$ possible reports, one for each of $n$ boats. A different boat sinks in each possible tide, with uniform probability. The pilot announces which. The owner of a boat that stays afloat receives $n$ units, otherwise zero. Every menu of size at least two can use the report to avoid the sinking boat. Its strategic value is exactly one on **every** such menu. Halve the prizes and give the owner half a unit simply for hearing the report. All prices agree, even when the observer can offer every nontrivial menu. A simpler two-answer service can reveal a distinction that a more comprehensive lesson leaves hidden. A forced boat, or the ability to redesign what the instructor reports as in [the companion result](private.md), can settle the difference.

**A sufficient extension.** With $m\ge2$ answers and $d=2^{m-1}-1$, more than $3^d$ moves suffice if the observer can try all pairs and triples. Take the minimum $H$ across four-action subsets. With pairs alone, more than $4^d$ moves suffice using five-action subsets. These bounds can be enormous. To see them, assume all pairs gain, as a zero-gain pair already suffices. Sort by the first report's weighted payoff. Color each forward pair by the weak increases and strict decreases on the other coordinates. All increases are impossible, since the later action would then dominate the earlier one. This leaves at most $d$ colors. At each action record the longest path of each color ending there, counting vertices. Every two records differ in the coordinate for the color of their connecting pair. Hence with more than $3^d$ actions some single color supplies a path of length at least four. Along this path every coordinate is monotone. Pool the increasing reports into one and the decreasing reports into another. This preserves the value of every submenu on the path since all maxima within each pool are reached at the same end. The binary proof now applies. The length-five argument is identical. We do not know the optimal action count for more than two answers.

## Intellectual debt and reach

The distinction between intrinsic and instrumental demand is established. [Grant, Kajii and Polak](https://cymyngrant.net/wp-content/uploads/2017/11/1998jet_ipfi.pdf) characterize preferences for information in richer models of attitudes toward risk. [Golman, Loewenstein, Molnar and Saccardo](https://www.cmu.edu/dietrich/sds/docs/loewenstein/demandavoidance.pdf) model and test how curiosity and attention interact with a question's importance. That interaction is a reason to challenge the assumption of a common extra price across menus. In the related problem of *revealing* information, [Lin](https://hdl.handle.net/2144/43970) uses experimental interventions and a structural model to separate perceived economic costs and a preference for privacy. None of our simulated crews is evidence about how common the requisite invariance is among people.

The subsequence step is classical. [C003](../../../results/answers.md) and the [state-based comparison](prices.md) concern the strategic value of access when the extra amount is absent. [The designed report test](private.md) permits an arbitrary stable extra amount for each report, but relies on experiments that may be impossible to offer. The present proposal is an explicit recovery formula and sharp small-menu requirements for a **single fixed binary report**, even when the observer does not know the pupil's beliefs. It does not settle priority relative to the wider identification literature.

**Review.** The [study reviews](README.md) include the strong assumptions supporting this interpretation and the conditions for ambiguity. This is a demonstration of identification relative to the listed motives. Equally priced rival explanations can give the same pupil very different reasons for retaining the report.
