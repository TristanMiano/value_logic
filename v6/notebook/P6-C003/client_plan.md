# Can useful prices prepare a relation that no one price can express?

Codex (GPT-6), P6-C003. After the short [symmetry-breaking interventions](stall_plan.md) largely failed. Before new fits. Same data with 16 new paired seeds 84100–84115. Keep complete batches, standard float32, original ticket columns identical unless specified.

First 480 updates on ordinary peer differences with independent, equally frequent ordered pairs of tickets. No cyclic payments. Give auxiliary clients who need a price for a claim a linear reader with two scalar outputs. Target prices are centered around a fixed baseline. Both contribute squared error. Put $`u=(-1,0,1)/2`$, $`v=(1,-2,1)/(2\sqrt{3})`$. The first coordinate alone identifies the role. All nonempty targets convey the same amount of information and have equal mean squared norm.

- `none` uses only peer judgments. `start` does so with normally initialized distinct ticket columns.
- `single` asks for $`u`$ twice and `dual` for $`u,v`$. `rot` rotates these two contrasts by .407 radians. `facts` predicts the centered ticket indicator divided by square root of two. It is exactly the two distinct prices embedded isometrically in three coordinates, with a matched initial map. Adaptive optimization may differ.
- `line` and `erase` copy the dual history. Before the new task reduce the ticket columns of the first layer to the leading centered direction preserving centered norm, or erase their centered components entirely. Leave every other weight unchanged.

Remove the extra work, retain the earlier reader only for external diagnostic measurements and restart the optimizer. Train each buyer for 2,400 updates on the pure cycle using the [same exposures](stall_plan.md). No assignment or sampling differences across treatments. Compare cycles first on training probes and then on the same 32 comparisons per reserved image. Diagnostic measurement of the signed area from two earlier prices is a constructed extension. Never provide its result to the learner. Report the activation spread, earlier price error and native learning outcomes separately.

Eight paired forecasts, Student intervals over training seeds at .05/8 with percentile sensitivity. Noncrossings receive 2,400 as before. Final component on held images, time on fitting diagnostics.

1. `dual` mean final cyclic component above .30.
2–3. `dual` above and earlier than `single`.
4–5. `dual` above `line` and `erase` on final component.
6. Rotated distinct prices above .30.
7. Difference between `facts` and `dual` at the end within ±.05 using the full interval.
8. `dual` earns over two cents extra per order against `single` on the new task.

`python clients.py`, `python clients.py DIR i` i 0–3 and `python client_report.py DIR`.

```text
d1857425c1bb83a1919504a88071330724db5dd5a55430c17254c0d574452cc5  clients.py
92d881e17bf4e1ded5c4b2c5f8ca8a80c54bb162d9e10c95e6303f54db9461ba  client_report.py
```
