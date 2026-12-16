"""A common panel of roles. Values are gain over a fair coin, before fees."""
import argparse
from pathlib import Path
import os
import time
import numpy as np
from panel import Panel, BUYERS, CANDIDATES, TEACH, votes, pairs, M, NAMES

SIZES = [16, 64, 256, 512]
K = len(BUYERS)


def role_panel(p):
    # Each pair has the same physical outcomes for either side. The buyer
    # chooses once, then both sides play uniformly. A sign can be learned
    # from observed move values even when a trusted source is inverted.
    out = dict(p.source_stats())
    out.update(teachers=np.array(TEACH), buyers=np.array(BUYERS), n=SIZES,
               views=CANDIDATES, seed=p.seed, name=p.name, world=p.world,
               width=p.width, depth=p.depth, steps=p.steps, twin=p.twin)
    for part, tr in zip(("m", "t"), p.trades):
        l, r, w = tr
        # Gain per decision relative to a uniform choice of the two offered moves.
        d = (p.pay[l]-p.pay[r])/2
        source = votes(p.q, tr)
        out[part+"_opt"] = w @ np.abs(d)
        out[part+"_cmd"] = (d*w[:,None]).T @ source
        lessons = np.zeros((len(SIZES), K, len(CANDIDATES)))
        orient = np.zeros((len(SIZES),K,M))
        agree = np.zeros((len(SIZES),K//2,len(CANDIDATES)))
        for j, n in enumerate(SIZES):
            for k in range(K):
                pred = p.predictions(k,n)
                vote = votes(pred,tr)
                lessons[j,k] = (d[:,k]*w) @ vote
                if k%2 == 0:
                    plus = vote
                else:
                    agree[j,k//2] = w @ ((1+plus*vote)/2)
                lab_pair = pairs(p.g,p.indices[k][:n])
                a,b,x = lab_pair
                gain = ((p.pay[a,k]-p.pay[b,k])*x/2) @ votes(p.q, lab_pair)
                orient[j,k] = np.where(gain < -1e-12,-1,1)
        out[part+"_fit"] = lessons
        out[part+"_same"] = agree
        out[part+"_sign"] = orient
        out[part+"_adv"] = out[part+"_cmd"][None,:,:] * orient
    np.testing.assert_allclose(out["t_cmd"][::2], -out["t_cmd"][1::2], atol=1e-10)
    assert np.all(np.abs(out["t_fit"]) <= out["t_opt"][None,:,None]+1e-10)
    return out


def path(dest, name, world, width, seed, twin=False):
    return Path(dest) / (f"{name}_{world}_{width}_{int(twin)}") / f"b{seed}.npz"


def write(args):
    start = time.monotonic()
    for i in range(args.count):
        seed = args.first+i
        f = path(args.dest, args.name, args.world, args.width, seed, args.twin)
        if f.exists():
            continue
        p = Panel(args.name, seed, args.world, args.width, args.steps, args.depth, args.twin)
        z = role_panel(p)
        f.parent.mkdir(parents=True, exist_ok=True)
        tmp = f.with_suffix(".new.npz")
        np.savez_compressed(tmp, **z)
        os.replace(tmp, f)
        print(f.name, "elapsed", round(time.monotonic()-start,1), flush=True)


def read(dest, name="lines", world="control", width=32, first=1, count=8, twin=False,
         steps=400, depth=3):
    data = []
    for i in range(first, first+count):
        with np.load(path(dest,name,world,width,i,twin)) as z:
            assert z["seed"] == i and z["steps"] == steps and z["depth"] == depth
            assert z["name"] == name and z["world"] == world and z["width"] == width
            assert list(z["n"]) == SIZES and list(z["views"]) == CANDIDATES
            data.append({k:z[k] for k in z.files if k.startswith(("m_", "t_", "best","learn"))})
    return {k:np.stack([d[k] for d in data]) for k in data[0]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dest", type=Path)
    parser.add_argument("name", choices=NAMES[:4])
    parser.add_argument("world", choices=["chance","control"])
    parser.add_argument("width", type=int)
    parser.add_argument("first", type=int)
    parser.add_argument("count", type=int)
    parser.add_argument("--steps",type=int,default=400)
    parser.add_argument("--depth",type=int,default=3)
    parser.add_argument("--twin",action="store_true")
    write(parser.parse_args())
