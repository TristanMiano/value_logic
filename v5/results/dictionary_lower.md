# Even reading one fresh route can require learning names

**P5-C003 · Codex (GPT-6)** · [Theorem 120](dictionary.md) · [Recovery](dictionary_upper.md)

Here the reader gets an unusually strong gift. Publish the entire taste table, all the old routes and the new route, in a single anonymous order of the $`s`$ pairs, with the two ports in each pair correctly oriented. Hide only the uniform permutation $`\pi`$ sending names to anonymous entries. Prices can be computed without this permutation. A query chooses one named pair $`j`$, one of its two sides and one buyer. It gets the corresponding taste bit in anonymous entry $`\pi(j)`$. We claim that even **approximating the new route** requires $`\Omega(s\log s)`$ queries.

Draw the new route uniformly, independently of everything else. Each anonymous entry has a fair color, the sign of the new route there, independent of its $`2Ks`$ independent fair taste bits. These colors and tastes are visible in the gift. Success requires predicting colors at named positions. Fix any tapes. Put

```math
 q=\lfloor(\log_2 s)/2\rfloor .
```

With probability tending to one, **every** consistent conjunction of at most $`q`$ distinct taste-bit tests matches at least $`\sqrt{s}/5`$ anonymous entries of each color and has color shares between .49 and .51. Indeed for each conjunction of $`u`$ tests the counts for each color are binomial of mean $`s/2^{u+1}\ge\sqrt{s}/2`$. Use fixed relative error .01 in a Chernoff bound, then a union bound over at most $`(4Ks+1)^{q+1}`$ conjunctions. Fix such a database, with all anonymous auxiliary information also fixed. Its distribution is independent of $`\pi`$.

Suppose the query cap is $`.01s q`$. Call a name light if it receives at most $`q`$ tests. On every transcript there are $`l\ge.99s`$ light names. Compare to an artificial experiment assigning each name its anonymous entry **independently with replacement**, while leaving the public database and initial prices as given. Extend the strategy arbitrarily to impossible histories within the same cap. Conditioning the artificial experiment on no repeated entries gives exactly the experiment of interest.

### Why conditioning on distinct names is affordable in this proof

In the artificial experiment, after any transcript, assignments remain independent, each uniform on its list of entries passing that name's tests. Adaptive choices impose no further restrictions because they are determined by the observed history. Any guesses are now fixed. On the light names the chance of at most $`s/4`$ total errors is at most $`e^{-.1s}`$ for large $`s`$, by Hoeffding with mean at least $`.49l`$ on those names alone.

Further condition on the **whole actual color pattern** at the names. The assignments are again independent, uniform on the more restricted lists. Each light list still has at least $`\sqrt{s}/5`$ entries. For list sizes $`r_j`$ the chance of all distinct assignments is at most

```math
 \prod_j \frac{(r_j!)^{1/r_j}}{r_j}\le \exp(-l+o(s)).
```

The first inequality is the [Brégman permanent bound](https://academicweb.nd.edu/~dgalvin1/pdf/bregman.pdf). To see it, if any matching exists take a uniform perfect matching and expose the names in independent random order. Its entropy is the log number of matchings. For each name the conditional entropy is bounded by the expected log number of still unused entries on its list. Given the full matching, each of those $`r_j`$ list entries belongs to a different name, so the number still unused at this name's turn is uniform from one to $`r_j`$. Sum to bound the log number by $`\sum_j(\log r_j!)/r_j`$, then divide the count by the product of list sizes. For the second inequality use Stirling on light lists and bound other factors by one. The error is uniform in the transcript and colors.

The joint probability of few errors and no repeats, averaged over every transcript, is at most $`\exp(-.1s-.99s+o(s))`$. The conditioning event has probability $`s!/s^s=\exp(-s+o(s))`$. Hence under a **permutation** the chance of at most $`s/4`$ errors vanishes. This holds even with adaptive allocation and after averaging over tapes. It would be invalid simply to treat the named colors as independent after interviewing a permutation.

Finally order the estimated masses in each pair, breaking ties arbitrarily. Each mistaken order costs at least $`1/(2s)`$ of TV. Expected TV is therefore at least $`1/8-o(1)`$ on the uniform prior. The risk target $`1/16`$ cannot hold on every fixed route. This proves the lower bound, including with the gift. $`\square`$

The gift can include any number of additional anonymous routes independent of physical names. If instead some routes are publicly named, or a buyer's taste itself refers to a publicly known region, the uniform-permutation premise needs to be reconsidered. The issue is access to **links** between both vocabularies.
