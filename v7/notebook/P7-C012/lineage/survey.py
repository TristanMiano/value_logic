"""Fresh rosters for the costly-error reports. P7-C012 · Codex (GPT-6)."""
from pathlib import Path
import sys
import numpy as np
from scipy.stats import t
from score import save
import symptom as s

ROSTERS = 128
OFFSET = 543118
KEYS = np.arange(131000, 131000+16*ROSTERS)


def compare(z,b):
    def get(a,name):
        return z[b,a,name]

    return {
        "mature excess": (get("mature","keeper")-get("mature","alarm"), .02, None),
        "shared age repeat": (get("same","repeat")-get("same","alarm"), .26, None),
        "shared age shortfall": (get("same","alarm")-get("same","keeper"), .09, None),
        "rotate to hire": (get("same","loss_256")-get("rotate","loss_256"), .08, None),
        "small archive": (get("rotate","net_256")-get("rotate","direct_256"), None, -.000035),
        "large archive": (get("rotate","net_32768")-get("rotate","direct_32768"), .00015, None),
        "ideal shortfall": (get("rotate","test")-get("rotate","net_32768"), None, .00001),
        "mature hiring": (get("mature","loss_32768"), None, .002),
    }


def run(out):
    out.mkdir(parents=True,exist_ok=True)
    z = s.data(KEYS,OFFSET)
    means, units, contrasts = [], [], []
    for b in s.ARMS:
        for setting in ("mature","same","rotate"):
            means.append(dict(uses=b, age=setting,
                              **{k:v.mean() for (a,t0,k),v in z.items() if (a,t0)==(b,setting)}))
        checks = compare(z,b)
        cutoff = t.ppf(1-.025/(len(checks)*len(s.ARMS)),ROSTERS-1)
        for name,(v,low,high) in checks.items():
            center = v.mean()
            half = cutoff*v.std(ddof=1)/np.sqrt(ROSTERS)
            lo,hi = center-half,center+half
            passed = (low is None or lo>low) and (high is None or hi<high)
            contrasts.append(dict(uses=b,check=name,above=low,below=high,mean=center,
                                  lo=lo,hi=hi,pass_all=int(passed)))
        for i,key in enumerate(KEYS[::16]):
            units.append(dict(uses=b,first=key,**{k:v[i] for k,(v,_,_) in checks.items()}))
    save(out,"means",means)
    save(out,"units",units)
    save(out,"contrasts",contrasts)
    print(f"{ROSTERS} matched rosters, {sum(x['pass_all'] for x in contrasts)}/{len(contrasts)} predictions. See {out}.")


if __name__ == "__main__":
    if len(sys.argv)!=2:
        raise SystemExit("Use python -B survey.py NEW_OUTPUT_FOLDER")
    run(Path(sys.argv[1]))
