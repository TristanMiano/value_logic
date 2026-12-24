# Reproducing P7-C013

Codex (GPT-6) · December 23, 2026 Pacific · [Research record](record.md) · [Interpretation](../../results/practice.md) · [Assessment and both reviews](assessment.md)

The evidence is organized by question. Keep the repository layout for imports. The following are independent entry points. A fresh, disposable checkout is recommended for replication, since some audit scripts read or regenerate tables next to the code. Bulk outputs and neural weights are unnecessary to read the results. The underlying sources and licenses for the one external benchmark are [here](loads/README.md). The other environments are generated or mathematical.

## Environment and outputs

Windows, CPU, Python 3.13.14, NumPy 2.2.5, SciPy 1.15.3, PyTorch 2.8.0+cpu, scikit-learn 1.6.1, Numba 0.61.2 and openpyxl 3.1.5. Set one BLAS thread. Most numerical and neural scripts set thread counts internally. Where they do not, use two OpenMP/MKL threads unless local instructions specify one. Floating-point ties can matter. See [ring](ring/README.md), [hearing](hearing/README.md) and [votes](kin/vote.md). Use the reference versions and seeds before comparing model fits across systems.

From the repository root in PowerShell, the following helper runs each script in its own study's directory. Output subdirectories under the new scratch folder mirror the studies. For a local audit of newly generated files copy those files to the corresponding study subdirectory **in a disposable copy**. For instance, [studio audit](studio/audit.py) reads its sibling `test` directory. The older [patrol reading](patrol/first_read.csv) is retained for audit, not the expected corrected output.

~~~powershell
$root = (Resolve-Path 'v7/notebook/P7-C013').Path
$out = Join-Path $env:TEMP ('v13_' + [guid]::NewGuid().ToString('N').Substring(0,7))
$env:PYTHONUTF8 = '1'
$env:OPENBLAS_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '2'
$env:OMP_NUM_THREADS = '2'
function Invoke-RecurrenceStudy($folder,$script,$dest,$workers) {
    Push-Location (Join-Path $root $folder)
    try {
        $params = @('-B', "$script.py")
        if ($dest) {
            $path = Join-Path $out "$folder/$dest"
            [IO.Directory]::CreateDirectory($path) | Out-Null
            $params += $path
        }
        if ($workers) { $params += $workers }
        python @params
        if ($LASTEXITCODE -ne 0) { throw "$folder/$script failed" }
    } finally { Pop-Location }
}
Invoke-RecurrenceStudy ring first test
Invoke-RecurrenceStudy ring play action
Invoke-RecurrenceStudy ring limit action
Invoke-RecurrenceStudy ring ties
Invoke-RecurrenceStudy ring support
Invoke-RecurrenceStudy blind play_blind test
Invoke-RecurrenceStudy blind check
Invoke-RecurrenceStudy witness divide test 4
Invoke-RecurrenceStudy witness rate test
Invoke-RecurrenceStudy exposure keys test
Invoke-RecurrenceStudy hearing boards test
Invoke-RecurrenceStudy hearing lessons test
Invoke-RecurrenceStudy hearing mirror test
Invoke-RecurrenceStudy license shifts test
Invoke-RecurrenceStudy license ask
Invoke-RecurrenceStudy license guards
Invoke-RecurrenceStudy many grow test
Invoke-RecurrenceStudy many recheck
Invoke-RecurrenceStudy align checks
Invoke-RecurrenceStudy align bits
Invoke-RecurrenceStudy align trial outputs
Invoke-RecurrenceStudy align renew outputs
Invoke-RecurrenceStudy align rights
Invoke-RecurrenceStudy align guard
Invoke-RecurrenceStudy align smooth
Invoke-RecurrenceStudy career dates test
Invoke-RecurrenceStudy career market
Invoke-RecurrenceStudy career all_lengths
Invoke-RecurrenceStudy career exam schools 6
Invoke-RecurrenceStudy career order schools
Invoke-RecurrenceStudy career further schools
Invoke-RecurrenceStudy studio exact
Invoke-RecurrenceStudy studio roles test 4
Invoke-RecurrenceStudy studio audition audited 6
Invoke-RecurrenceStudy studio history path 5
Invoke-RecurrenceStudy studio audit
Invoke-RecurrenceStudy studio bonus offer 4
Invoke-RecurrenceStudy studio cent offer
Invoke-RecurrenceStudy studio middle offer 4
Invoke-RecurrenceStudy studio threshold offer
Invoke-RecurrenceStudy lesson venue work 5
Invoke-RecurrenceStudy lesson check
Invoke-RecurrenceStudy lesson last paired 7
Invoke-RecurrenceStudy lesson exit leaving 7
Invoke-RecurrenceStudy lesson long horizon
Invoke-RecurrenceStudy patrol route
Invoke-RecurrenceStudy patrol train panel 5
Invoke-RecurrenceStudy patrol control rules 5
~~~

- [Patrol interventions](patrol/anchors.md) use `python anchors.py` in the study directory. This writes the sibling table. [Evolution](kin/README.md) uses `python -B v7/notebook/P7-C013/kin/replay.py` at repository root. It regenerates and compares the tables.
- [Othello](board/replay.md), [tie handling](board/ties.md), [shared inspectors](guild/replay.md), [external simulated tasks](loads/README.md), [seasonal attention and school](season/school.md) and [rotating lessons](season/rotate.md) have separate recipes. Use the explicit scratch paths in those files. For the final coverage analysis also run `python count.py DEST` on the rotation tables.
- The [tariff argument](veto/README.md) has its implementation in [exposure](exposure/README.md). [The reading list](sources.md) identifies nearby results. Development scripts such as `ring/cells.py`, `blind/listen.py`, `studio/pre.py`, `studio/why.py` and `lesson/terms.py` are optional diagnostics, run from the respective folders. Pilots were seen before testing new panels.
- The record links the designs and adverse changes. Tables containing fits, blocks, starts and repeated tests are nested within their stated independent units. A reproduced panel does not increase the effective sample size. The separate comparisons, pilots, numerical tolerances and simultaneous bounds are local to each experiment. No global error rate or random draw of all possible worlds is claimed.

**Review.** [Both signoffs](assessment.md) include these replay and documentation choices. A clean reproduction would strengthen confidence in the stated mechanisms. It would not establish a new source of final utility.
