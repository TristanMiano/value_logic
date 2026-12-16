"""How much is a common choice worth? Exploratory within the Phase IX archive."""
import csv
from pathlib import Path
import sys
import numpy as np
from scipy.stats import rankdata, t
from prior import ARMS


def concordance(m):
    # m[..., candidate, target]. Exact agreement in prize at 10 decimals is a tie.
    r = rankdata(m, axis=-2, method="average")
    x = r - r.mean(-2, keepdims=True)
    return (x[..., 0] * x[..., 1]).sum(-1) / np.sqrt((x*x).sum(-2).prod(-1))


def lower(v, k):
    return v.mean(0) - t.ppf(1-.05/k, len(v)-1)*v.std(0, ddof=1)/np.sqrt(len(v))


def analyze(base, repo):
    base = Path(base)
    tab = Path(repo) / "experiments/phase_ix_extension/summary/per_target.tsv"
    with tab.open(encoding="utf-8") as f:
        data = list(csv.DictReader(f, delimiter="\t"))
    rng = np.random.default_rng(732019)
    for game, arm in ARMS:
        with np.load(base / f"{game}_{arm}.npz") as archive:
            s = archive["scores"]
            names = archive["teachers"]
        literal = np.array([float(r["score"]) for r in data
                            if r["game"] == game and r["arm"] == arm]).reshape(37, 44)
        np.testing.assert_allclose(s.mean(0), literal, atol=2e-12, rtol=0)
        weights = rng.multinomial(len(s), np.full(len(s), 1/len(s)), size=4000)/len(s)
        for j in (0, 2, 4):
            pair = np.arange(j, j+2)
            ix = np.delete(np.arange(32), pair)
            scores = s[:, :, pair]
            menu = scores[:, ix]
            m = menu.mean(0)
            rho = concordance(literal[ix][:, pair])
            boots = (weights @ menu.reshape(len(s), -1)).reshape(-1, len(ix), 2)
            quant = np.quantile(concordance(boots.round(10)), [.025, .975])
            winners = ix[m.argmax(0)]
            # Fraction of resamples with at least one shared maximizer, allowing ties.
            tops = boots.round(10) == boots.round(10).max(1, keepdims=True)
            same = tops.all(2).any(1).mean()
            row = dict(game=game, arm=arm, target=names[j], rho=rho,
                       tie_rho=concordance(m.round(10)), rho025=quant[0], rho975=quant[1],
                       top0=names[winners[0]], top1=names[winners[1]],
                       shared_top_boot=same, minimax_gap=(m.max(0)-m).max(1).min(),
                       span0=np.ptp(m[:,0]), span1=np.ptp(m[:,1]))
            # Disjoint groups for selecting the teacher and scoring the comparison.
            fit, test = np.split(scores, 2)
            fm = fit.mean(0)
            for label, peers in [("cell", [32]), ("random", [34]), ("controls", list(range(32,37))),
                                 ("expanded", [*range(32,37),*pair])]:
                ci = ix[(fm[ix]-fm[peers].max(0)).min(1).argmax()]
                gaps = test[:, ci:ci+1, :] - test[:, peers, :]
                w = gaps.mean(0)
                row.update({label+"_pick": names[ci], label+"_margin": w.min(),
                            label+"_a": w[:,0].min(), label+"_b": w[:,1].min(),
                            label+"_lower": lower(gaps, 12*(1+1+5+7)*2).min()})
            # Reopen the menu including the pair, and compare with all five controls.
            row["full_a"], row["full_b"] = names[fm.argmax(0)]
            for a in range(2):
                wh = fm[:,a].argmax()
                row["outside_"+str(a)] = names[np.r_[32:37,pair][fm[np.r_[32:37,pair],a].argmax()]]
                row["full_transfer_"+str(a)] = (test[:,wh,1-a]-test[:,fm[:,1-a].argmax(),1-a]).mean()
            yield row


if __name__ == "__main__":
    rows = list(analyze(*sys.argv[1:3]))
    with open(sys.argv[3], "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k: format(v, ".8g") if isinstance(v, (float, np.floating)) else v
                        for k, v in row.items()})
