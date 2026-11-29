"""Which actual signed hidden terms pay for the competition between two options?"""

import argparse
from fractions import Fraction as F
import json
from itertools import combinations,product
from pathlib import Path

import atlas
import exclusive_gap as gap
import numpy as np
import option_units as op
import torch


POINTS = ((-1,0),(0,-1),(1,1),(0,0),(-.5,-.5),(0,.5),(.5,0))
COEF = np.array([1,1,1,3,-2,-2,-2])


def contrast_limit():
    points=[tuple(map(F,p)) for p in POINTS]
    corners=list(product((F(-1),F(1)),repeat=2))
    basis=sorted(set(points+corners))
    orientations={gap.line(a,b) for a,b in combinations(basis,2)}
    ratios=[]
    for line in orientations:
        for sign in (-1,1):
            A,B,C=(sign*v for v in line)
            def hinge(p): return max(0,A*p[0]+B*p[1]+C)
            span=max(map(hinge,corners))-min(map(hinge,corners))
            if span:
                contrast=sum(int(a)*hinge(p) for a,p in zip(COEF,points))
                assert contrast>=0
                ratios.append((contrast/span,(A,B,C)))
    return max(ratios)


def evaluate(w,b,head,final_bias,market,rng):
    scale=.6
    # The third option stays unprofitable. Its factual attributes and the two
    # nuisance channels range over 256 legal contexts.
    anchor=rng.uniform(-1,1,(256,8))
    anchor[:,2],anchor[:,5]=np.minimum(anchor[:,2],anchor[:,5]),np.maximum(anchor[:,2],anchor[:,5])
    physical=np.tile(anchor[:,None,:],(1,len(POINTS),1))
    for i in (0,1):
        z=np.array(POINTS)[:,i]*(scale/.7)
        physical[:,:,i]=z
        physical[:,:,i+3]=-z
    assert abs(physical).max()<=1
    h=np.maximum(0.,physical@w+b)
    each=(h*head).transpose(0,2,1)@COEF
    numerical=(h@head+final_bias)@COEF
    assert np.max(abs(numerical-each.sum(1)))<1e-12
    # Hlawka sign holds separately for every unit in every context.
    assert np.min(each*np.sign(head)[None,:])>=-1e-12
    true=op.economic(physical.reshape(-1,8),market)[-1].reshape(len(anchor),-1)
    ideal=true@COEF
    pred=h@head+final_bias
    eps=abs(pred-true).max(1)
    negative=-each[:,head<0].sum(1)
    positive=each[:,head>0].sum(1)
    assert np.all(negative>=-ideal-12*eps-1e-10)
    return dict(true_contrast=float(ideal.mean()),mean_contrast=float(numerical.mean()),
                negative_monetary_terms=float(negative.mean()),positive_monetary_terms=float(positive.mean()),
                fraction_negative_net=float(np.mean(numerical < -1e-8)),
                mean_largest_single_negative_fraction=float(np.mean(np.max(-each,axis=1)/np.maximum(negative,1e-12))),
                max_error_mean=float(eps.mean()),fraction_beating_positive_floor=float(np.mean(eps<scale/12)))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache",type=Path,required=True)
    ap.add_argument("--output",type=Path,default=Path("competition_cost.json"))
    args=ap.parse_args()
    out=[]
    for market in op.MARKETS:
        for seed in atlas.SEEDS:
            for training in op.TARGETS:
                net=atlas.make_model((24,),seed,inputs=8,outputs=1)
                net.load_state_dict(torch.load(args.cache/f"option-{market}-shallow-{seed}-{training}.pt",weights_only=True))
                (w,b),(a,bb)=atlas.affines(net)
                out.append(dict(seed=seed,market=market,training=training,
                                **evaluate(op.ROT@w,b,a[:,0],bb[0],market,np.random.default_rng(87193))))
    ratio,line=contrast_limit()
    obj=dict(largest_contrast_per_unit_range=str(ratio),witness=line,rows=out)
    args.output.write_text(json.dumps(obj,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
