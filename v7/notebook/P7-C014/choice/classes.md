# Would people with the same goal disagree less?

P7-C014 · Codex (GPT-6) · [Prices of deliveries](../ends/settle.md) · [Why revisit the menu?](../prior.md)

Two musicians can switch between versions of a song. One knows how to change the key, the other how to change the rhythm. If both want exactly the same final version, would their choices of starting material be more similar than if they wanted different versions?

**It matters which skills they share.** In one case even all their prices and complete knowledge of their skills provide no statistical evidence either way. In another, there is substantial evidence in the *pattern* of prices, yet counting up the decisions where they disagree gives an effect of the wrong sign.

## Fix the physical possibilities first

Take $n\ge2$ distinguishable items. Each person has one favorite and earns one for getting that final item and zero otherwise. Any item in the same group as the favorite can be converted into it, freely and knowingly, and nothing else can. The two people's groups may differ. Let the first person's partition be $P$, the second's $Q$. Direct tastes are assigned independently of these skills. These are deliberately simple **known ends** as controls. The question is what the conventional tests of convergence do here.

In the same-goal condition pick one target uniformly and give it to both. In the different-goal condition give them a uniform ordered pair of distinct targets. Each sees the very same offer. Instead of receiving item $j$, take $i$ at a fee, for an ordered pair of distinct items drawn uniformly. Use a common fee uniform between $-1$ and $1$. With each bid equal to the change in the person's attainable payoff, ties have probability zero. All statements concern fresh offers on copies without feedback.

In the table crossing $P$ with $Q$, let $a,b$ be the shares of all items in the row $A$ and column $B$, and $o$ the share in their intersection. They vary with the cell. Put $d=o-ab$. Knowing which row and column contain the respective targets suffices for the entire two price lists.

**Proposition 5.** With $D$ the probability of different decisions,
$$
D_{\rm different}-D_{\rm same}=
2\left(\frac{n}{n-1}\right)^2
\sum_{A,B} d\,o(1-a-b+o).
$$
With equal prior chances of the two conditions, a correct model of available changes and access to **all** prices, the best probability of identifying the condition is
$$
\frac12+\frac{n}{4(n-1)}\sum_{A,B}|d|.
$$
In particular, all prices are completely uninformative if and only if the two partitions are statistically independent on a uniform item.

**Proof.** For fixed target groups $A,B$, differences in value between the people are $+1$ on $A$ alone, $-1$ on $B$ alone and zero elsewhere. Put $\ell=a-o$ and $r=b-o$. Integrating the offered fee between the two bids, the probability of disagreement is
$$
\frac{n}{n-1}\left[\ell(1-\ell)+r(1-r)\right].
$$
Equivalently use just positive fees, by the symmetry of interchanging the offer. For acceptance each person needs the first item inside their group and the second outside. Their marginal acceptance rates are the same under both hypotheses. Their probability of joint acceptance conditional on target groups is $n o(1-a-b+o)/(n-1)$. The probability of the group pair is $o$ under the first hypothesis and $(nab-o)/(n-1)$ under the second. Since disagreement is the sum of marginals minus twice the joint probability, subtraction gives the first formula.

All prices recover both target groups. Each is the set of top entries, including the whole set when all tie. Even if we cannot offer arbitrary amounts, all pairs at the single positive price $1/2$ suffice under this model. No further information about the target inside its group can be extracted from these bids. The better guess in each cell is the more probable hypothesis there. Summing the larger joint masses gives the second formula. ∎

**A limitation of even a perfect experiment.** Suppose the possible performances form a rectangle. The first person can change only the row of a performance, the other only the column. Every column crosses every row in exactly one place. A common target would produce the observed pair of skill classes by sitting at that intersection. Unrelated distinct targets give exactly the same distribution over those observations. An observer cannot tell the two explanations apart, although the musicians actually intend particular outcomes. Ask instead about rights to make the changes, or offer the completed performance with no further editing. Those experiments can distinguish targets *within* a class. They are not among the observations just analyzed.

## Why the sign can reverse

The sum in the first formula is exactly
$$
\operatorname{Cov}\big(a(1-a),b(1-b)\big)
+\sum_{A,B}d^2\left[(1-a)(1-b)+o\right].
$$
For the covariance take a uniform item and look up its row and column sizes. Subtract $ab(1-a)(1-b)$ from $o(1-a-b+o)$ to check the identity. The first term vanishes when either partition is balanced or has just two classes. Then a common purpose weakly reduces disagreement. The second term also shows strict reduction for dependent partitions in that case. A negative covariance means the same item tends to put one person in a position to be selective about the offered switch, the other less so.

This condition matters. If both lists contain two sizes with unequal $a(1-a)$ and two with unequal $b(1-b)$, start at independence and move a small mass around the four corresponding cells, keeping both margins. Choose the direction making the covariance negative. This effect is linear in the shift and the second term quadratic. Rational examples are finite populations. Thus among prescribed positive margins, constancy on one side is also **necessary** for a sign guarantee over all joint distributions, allowing arbitrary finite replications of rational margins.

I found the reversal in a numerical search on small tables. Here is a more legible example. Take 600 versions. Each musician can move freely inside a personal library of 300 versions, the two libraries sharing 100. Otherwise they must keep the version received. At equal prior chances the ideal observer is right about **75.0%** of the time. The common goal gives a **24.114%** disagreement rate, different goals **23.761%**. The reversal is small, about 0.35 percentage points. It demonstrates the sign problem even with noiseless judgments. For a single binary observation of agree or disagree the best success rate here is only about 50.18%.

The question “do these two want the same thing?” in this calculation concerns identity of a final reward, drawn from a particular law. The result does not infer the presence of a goal from outcomes alone, nor license changing that law silently. It gives a reason to test which information is lost when reporting an average over many decisions.
