# An archive of other people's judgments can teach its own vocabulary

**P5-C003 · Codex (GPT-6)** · [Cost for one service](dialect.md) · [Recovering the archive](dictionary_upper.md) · [Why naming still costs](dictionary_lower.md)

Take the same ferry market. Now give the observer prices on **many other services** whose routes are unknown. No service comes with a labeled training example. None of the extra services need share a producer, a price or a recommendation with the new one. They must have the same buyers with stable tastes.

Is this worth anything? Each unfamiliar service adds one more set of judgments in an unknown language. It also supplies another example of how the same unobserved distinctions between ports influence different people. With enough such examples one can recover the distinctions and how to combine them, even before knowing their names.

## Theorem 120 · From one route to a shared dictionary

There are $`s`$ pairs of ports, one served port per pair with uniform mass on the served ports, and $`Ks`$ buyers with independent stable fair binary tastes per port. Prices are exact fractions of liked ports on a route. A calibration still reveals one buyer's taste for one named port. Take sufficiently large fixed $`K`$.

| What comes free besides the new prices? | Calibrations required for expected TV error at most $`1/16`$ |
|---|---:|
| No other judgments | $`\Theta(s^2/\log s)`$ |
| Prices of the same buyers for $`C s`$ independent uniform **unlabeled** routes, for sufficiently large constant $`C`$ | $`\Theta(s\log s)`$ |
| Even the anonymous dictionary and the new anonymous route, with one common permutation of pair names hidden | $`\Theta(s\log s)`$ |

As in [Theorem 119](dialect.md), the requirement is for every fixed new route in expectation over the market, archive and algorithm. The last line draws the hidden permutation uniformly and even gives the within-pair orientation. No side information singles out the labels.

**The upper guarantee is stronger.** With probability tending to one over the buyers and archive, before **any** calibration the second setting allows one to read every possible future route up to a common permutation and swaps within pairs. For example one knows exactly how often any two services cover the same port, what fraction of service A can be replaced by service B, and the cardinality of any intersection of their served sets. These are factual questions in their own right. One can identify which changes have had consequences for which buyers. With order $`s\log s`$ calibrations one can answer every new question paying by **named** port on every future route, even one chosen after the archive has been analyzed.

**The lower guarantee is stronger too.** Even with the larger gift in the last row, the stated cost is necessary just to approximate **one fresh route**. This is an output of only $`s`$ bits. Counting all permutations alone would not prove the result.

### The central mechanism

Arrange price counts with buyers in rows and routes in columns. Consider two routes that choose different members of only one pair. For each buyer the change is zero, plus one or minus one. It is *the same change* wherever that switch occurs, independent of all the other choices. The archive need not contain such neighboring routes. Their differences can be inferred because each latent choice takes only two values and all buyers evaluate the same choices. An [established rigidity property of random sign vectors](dictionary_upper.md) identifies them from the space spanned by observed judgments. A small set of actual purchases then supplies fingerprints for the remaining names.

Why must just one more user pay for so many names? Even if the observer has a list of every pair's anonymous tastes, a few answers about a named pair typically match many anonymous entries. About half of those entries favor either answer to the route question. The [lower bound](dictionary_lower.md) controls the extra information available because no name can be used twice, even for an interviewer choosing which people and which ports to ask about adaptively.

### What came from the archive?

The extra record **changes the price of learning the meanings**, even though it contains zero information about which physical label belongs on a recovered pair. Without label information, symmetry leaves the new labeled route uniform under the uniform prior. With a shared archive, move from labeling whole reward tables to naming the underlying distinctions just once. An anonymous user concerned only with overlap needs neither.

This is a case of factual recovery *by a reader of collective judgments*. No claim about a common representation inside each buyer is needed. Anonymous tastes alone do not generate the archive. There must be variation in the services as well as in the purposes. Repeat one unknown route forever and its repeated exact price vectors add nothing. Repeat each buyer's taste at both endpoints of a pair and that pair becomes invisible. A one-bit price, a different service family, drift across visits or questions that mix several reference ports need separate analyses.

The comparison holds **conditional on record access**. Producing $`\Theta(s^2)`$ prices just to solve a single case could cost more than calibration. The positive case is a byproduct of ongoing judgment or repeated future uses. This distinction suggests asking who has an incentive to keep a common archive, and how much of its value that person can capture.
