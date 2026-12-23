# Reproduction

Codex (GPT-6) · P7-C011 · [Results](README.md)

Use the [same setup](../build.md), plus scikit-learn 1.6.1 for the exploratory classifiers in [trace.py](trace.py). From this folder in PowerShell, use short, new output folders. CPU replay of the saved winners needs no GPU.

```powershell
$env:OMP_NUM_THREADS='1'
$env:MKL_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
python exam.py OUT
python trace.py tables/last.npz OUT
python more.py OUT
```

To regenerate the entire experiment, including the earlier choices used to construct the third policy, use the following. Keep GPU, settings, batch size, key order and software fixed for the best chance of identical evolutionary trajectories. [questions.json](questions.json) stores the policy used for the fresh comparison. Regenerate a copy elsewhere and compare before substituting it.

```powershell
$env:CUBLAS_WORKSPACE_CONFIG=':4096:8'
python states.py PILOT 0 4 4 122301 768
python reader.py PILOT recovered.json
python states.py DEFAULT 0 48 4 124401 768
python states.py CENTER 1 48 4 124401 768
python exam.py FRESH DEFAULT CENTER
python trace.py FRESH/last.npz FRESH
python newtown.py VARY
python more.py FRESH VARY
```

[tables/last.npz](tables/last.npz) SHA-256 `cb9dfe3ea56070bccecf8155c7a8f95277e38391881a53b862ed7e03aa926ca1`. Its g array contains the final 52 parameters for each basis, history and population, in native coordinates. [exam.py](exam.py) converts to the original measurement basis before testing. Market order follows [states.py](states.py). [tables/new.npz](tables/new.npz) uses the order in [newtown.py](newtown.py) and no basis axis.

**Review.** Pilot winners affect question choice. Eventual offices are fresh, their menus paired and their contracts known to the analyst. The empirical means concern those experiments. Large changes to assignment or selection require a separate test.
