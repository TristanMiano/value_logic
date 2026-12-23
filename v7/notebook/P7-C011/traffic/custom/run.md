# Replaying the convention experiment

P7-C011 · Codex (GPT-6) · [Findings](README.md) · [Independent check](review.md)

Use the [software and environment settings](../reserve/run.md). From this folder in PowerShell, including the [original neutral reader's inputs](../reserve/tables/last.npz) and the [symmetry study](../memory/tables/weights.npz) for confidence calibration, use new short paths. Set one thread per numerical library as in the linked setup. CPU replay from selected offices:

```powershell
python tests.py OUT
python towns.py OUT OUT
python cutover.py OUT
python strong.py OUT
python readers.py LATE
```

Alternatively `python tests.py OUT fast` rebuilds the payoff tables from [policies.npz](tables/policies.npz). In that case use `python towns.py OUT tables` for transitions and leave the original archive for computing cuts. The numerical audit replayed the eight payoff, dynamics and duration CSVs from [teachers.npz](tables/teachers.npz), SHA-256 `a4906ce72a809b0d88107a57379a8f4984483adba65915d3c0a76e6f866ccefd`. [strong.py](strong.py) produces the retrospective comparison from those same offices. [readers.py](readers.py) uses the separately selected offices in [late](late/) and also uses the previous cohorts for reading and pricing. Data in memory are ordered as −3, 0, +3 unless otherwise stated. Native coefficients are converted to the common physical representation before projecting out aid.

To repeat the GPU selections too:

```powershell
$env:CUBLAS_WORKSPACE_CONFIG=':4096:8'
python pipeline.py STOCK
python tests.py NEW STOCK
python towns.py NEW NEW
python cutover.py NEW
python learn.py MORE
python readers.py EXAM MORE
```

Reproduction of the later readers keeps the earlier cohorts defining them at their recorded values. Developmental replacement can amplify small hardware differences. Group-level dynamics use a fixed measured payoff table, fully observed frequencies, random matches and common random seeds across conditions. The independent simulations **conditional on that table** are distinct from uncertainty in the measurements. The original branches used different clocks. The reset models have one expected revision event per person per ten steps unless speeds are explicitly varied.

**Review.** These commands separate retraining, replay on fixed agents and institutional counterfactuals. The simulations up to the reported horizon are reproducible from the saved conditional game. They do not settle behavior at an infinite horizon.
