"""Phase 6 read-only replication and additional queries on archived fits.

Supply a local git checkout of the comparison project. Only named data
files at the fixed commit are extracted to a temporary directory. This
program never imports or runs code from that checkout.
"""
import argparse
import csv
import json
import subprocess
import tempfile
import tarfile
from pathlib import Path
import numpy as np
from game_prices import (game,ROOT,CHILD,TEST,TARGET,FOIL,CHANGES,DRAW,
                         probes,split,score_comparison,decisions,group_prize)
from scipy.stats import t
from itertools import product

REV="29507dd72a325b0ebb82159333ceaf1acc6f4efe"
BASE=Path("experiments/phase_viii")
BLOCKS=range(220,236)


def extract(repo,where):
    names=[]
    for i,k in product(BLOCKS,(0,1)):
        names.append(BASE/f"sources/tictactoe/block_{i}/data_{k}.npz")
        names.extend(BASE/f"fits/tictactoe/{i}_{k}"/f
                     for f in ("meta.json","weights_0.npz","weights_1.npz"))
    archive=where/"inputs.tar"
    subprocess.run(["git","-C",str(repo),"archive","--output",str(archive),REV,
                    "--",*[p.as_posix() for p in names]],check=True)
    with tarfile.open(archive) as source:
        source.extractall(path=where,filter="data")


def layers(weights,model):
    y=game.inputs
    states=[]
    for t in (0,1,2):
        y=y@weights[model+"_w"+str(t)]+weights[model+"_b"+str(t)]
        if t<2:
            y=np.maximum(y,0.)
        states.append(y.astype(float))
    return states


def sample(root,i,k,u):
    path=root/BASE
    folder=path/f"fits/tictactoe/{i}_{k}"
    with np.load(path/f"sources/tictactoe/block_{i}/data_{k}.npz",allow_pickle=False) as source:
        code=source["partition"]
    key="constantV_8_2_0"
    with np.load(folder/f"weights_{u}.npz",allow_pickle=False) as weights:
        a,h,z=layers(weights,key)
    ref=json.loads((folder/"meta.json").read_text())[str(u)+"_"+key]["held_mse"]
    pred=z[:,0]
    err=(pred[game.after]-game.old_target[game.after])**2
    count=np.bincount(game.parents,minlength=len(pred))
    total=np.bincount(game.parents,err,minlength=len(pred))
    use=(code==2)&game.continuing
    assert abs((total[use]/count[use]).mean()-ref)<1.e-6
    level=split(code)
    mask=(level==0)&game.continuing
    ids,valid=decisions(code)
    examples=(code[ROOT]==2)
    unseen=(level[TEST]==2).all((1,2))
    out={"block":i,"partition":k,"init":u,"mse":ref,"cases":len(ids),
         "n":int(examples.sum()),"n_decisive":int((examples&CHANGES).sum()),
         "n_fresh":int((examples&unseen).sum()),
         "queried_train":(level[TEST[examples]]==0).mean(),
         "queried_val":(level[TEST[examples]]==1).mean(),
         "oracle":DRAW[examples].max(1).mean(),"random":DRAW[examples].mean(),
         "earlier_rms":np.mean((pred[TEST[examples]]-TARGET[examples])**2)**.5}
    for key,value in score_comparison(z).items():
        out[key]=value[examples].mean()
    for key,p in probes(a,h,z,mask).items():
        out["supervised_"+key]=group_prize(p,ids,valid)
    return out


def summarize(rows):
    def col(name):
        return np.array([float(r[name]) for r in rows]).reshape(16,4).mean(1)
    for name in list(rows[0])[3:]:
        x=col(name)
        print(name,round(x.mean(),6),round(x.std(ddof=1),6))
    for a,b in [("earlier","native"),("earlier","foil"),
                ("supervised_hidden","supervised_both"),("supervised_hidden","supervised_both8"),
                ("supervised_hidden","supervised_spline"),("supervised_hidden","supervised_features")]:
        x=col(a)-col(b)
        s=x.std(ddof=1)/4
        print(a,"minus",b,np.round([x.mean(),x.mean()-t.ppf(.975,15)*s,
                                   x.mean()+t.ppf(.975,15)*s],6))


if __name__=="__main__":
    par=argparse.ArgumentParser()
    par.add_argument("repo")
    par.add_argument("out")
    a=par.parse_args()
    with tempfile.TemporaryDirectory() as temp:
        extract(Path(a.repo),Path(temp))
        rows=[sample(Path(temp),b,k,u) for b,k,u in product(BLOCKS,(0,1),(0,1))]
    with open(a.out,"x",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    summarize(rows)
