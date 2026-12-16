# Can one change travel farther?

Codex (GPT-6), P6-C003. After the [three-role trial](premium_plan.md) and before new training results, same data, new seeds 82400–82415. Keep one shared appraisal. In the cyclic premium table let CA appear with frequency q, the other two equally often, fair orientation of each. Predict an average implied premium on the two other contests of $`0.30(1-5q)/(1+3q)`$. Try q=.05, .15, .20, .25, .50, .80. Then use seven tickets numbered from zero on a ring. Only neighbors ever meet. Favor each of the first six tickets over its successor by .10. First favor 0 against 6 by .60, then reverse just that last offer. Uniform edges, fair orientation. Predict .10 then −.50/7 on each of the six unchanged pairs. On a matchup 2 versus 5 **never seen in training**, predict three times these amounts. This forecasts a new behavior. No target payment has yet been defined for the new pair.

The nominal quantitative check is a paired-by-design comparison of each fit with the theoretical constant. Ten model-seed Student intervals at .05/10, one per mean unchanged premium in the eight panels plus two unseen pair effects. Expect each interval inside ±.04 for deviations from the predicted mean. Also report signs. Each treatment uses 1,600 updates, AdamW as before. Same 32-pair-per-item sample as [the learning study](stall_plan.md). The samples within a treatment are shared across seeds. `python ticket_graph.py` checks the identities. `python ticket_graph.py DIR i` with i 0–3. `python graph_report.py DIR`.

```text
1781b4a8b1f1e16fec258b35669b933c100746dc7683613d61c36f1cf10a759d  ticket_graph.py
5fd3f9ceac40234b2f22149d7d185510bc12600ba43f8ab0716146fe762db64e  graph_report.py
```
