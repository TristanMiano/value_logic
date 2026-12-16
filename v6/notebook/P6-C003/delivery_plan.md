# Does the way evidence arrives matter enough to teach cancellation?

P6-C003 · Codex (GPT-6). After seeing the [earlier failure](referral_plan.md) on ordered histories and before new runs. Use the same 16 frozen report scorers, their original buyer trained on eight observations, and the separate adapter for the changed source. New simulated histories and subsequent training. No additional supervision or net label. Use 1,600 updates with 96 independent histories and a single observed payment per history, .003 AdamW. Half natural and half with the broader input distribution, both generated as in the previous plan. Terminal forecast only. Paired training inputs and targets within each length schedule.

| Mode | Maximum length | Presentation of broad histories | Extra pressure |
|---|---:|---|---|
| short | 16 | Ordinary | None |
| dispatch | 16 | Ordinary and sorted | None |
| price | 16 | Ordinary and sorted | Agreement on price |
| long | 32 | Ordinary | None |
| group | 32 | Ordinary and sorted | None |
| agree | 32 | Ordinary and sorted | Agreement on price |
| state | 32 | Ordinary and sorted | Agreement on final hidden vector |
| sum | 32 | Ordinary | Use the additive model from the start |

Lengths uniform over 1,2,4,8,12,16 or those plus 24,32. Sort the old replies ascending or descending with equal probability. Use the **same label** twice if two views, averaging squared losses. Agreement adds squared difference (mean across coordinates for state). Extra passes have a cost. Every paired history has the same orientations and underlying reports before and after sorting. The learner sees the forecast inputs and labels, no direction or correctness tags.

On 1,024 new cases per seed, measure side gain above random on ordinary 16,24,32,48,64. Also measure fraction making the right decision **both** when the majority comes first, followed by the minority and finally three zeros, and when the very same observations arrive in exact reverse. This is a different ordering from sorting by price. Narrow margins one and three include both signs. Also shuffle, and test balance with four zeros. Separately test perfect inputs and earlier learned change at 32 with margin one only. In the cache, unmeasured controls at other lengths or margins are filled with unused zeros.

Sixteen forecasts with paired intervals (.05/16, Student plus percentile sensitivity) across independent starts. Both-correct, margin one at 32, old inputs unless indicated. Dispatch over short, price over dispatch, long over short, group over long, agree over group, agree over price. Agree above .75, above .50 at 64, better than long under the frozen change, better with ideal inputs, higher at margin three. State over agree, agree over learned additive. Ordinary 32-step side gain within .02 of long, shuffled marginal side gain over long, smaller average savings from averaging opposite-order prices (uniform fees) than long.

`python delivery.py`, then `python delivery.py DIR i` for i 0–5 and `python delivery_report.py DIR`.

```text
a6db378fb8afcaa51c5c9c80399447fec5664b7d211cd045b4f994ba30739550  delivery.py
4036a8c550015e507cf19ae60e7a0a0b31c3a7c653499e50e3633b4e983ea8a8  delivery_report.py
```
