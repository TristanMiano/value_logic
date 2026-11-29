"""A whole seven-dimensional break-even face, tested using cash and original native gates."""

import argparse
import json
from pathlib import Path

import atlas
import numpy as np
import option_units as op
import torch


L=.8
RADII=(.015,.03,.06,.12)
SAMPLE=8192
FAMILY=len(atlas.SEEDS)*len(op.TARGETS)*len(RADII)*3
# Density for one coordinate of a uniform point in the seven-dimensional unit ball.
DENSITY=35/32
# Between the breaks the integrand has degree seven, so four Gauss nodes suffice.
NODES,WEIGHTS=np.polynomial.legendre.leggauss(4)


def integral(b,tangent,normal,r):
    band=abs(normal)*r
    if band<=1e-14:
        return 0.
    span=L*tangent
    if span<1e-13:
        return max(0,1-abs(b)/band)
    cuts=[-1.,1.]
    cuts.extend(np.clip((np.array([-band,0.,band])-b)/span,-1,1))
    cuts=np.unique(cuts)
    result=0.
    for lo,hi in zip(cuts,cuts[1:]):
        v=(lo+hi)/2+NODES*(hi-lo)/2
        height=np.maximum(0.,1-abs(b+span*v)/band)
        result+=(hi-lo)/2*np.dot(WEIGHTS,DENSITY*(1-v**2)**3*height)
    return result


def trial(W,b,head,direction,points,r):
    normal=direction@W
    tangents=W-direction[:,None]*normal
    length=np.linalg.norm(tangents,axis=0)
    curve=head*abs(normal)
    weights=np.array([integral(bj,t,n,r) for bj,t,n in zip(b,length,normal)])
    active=(abs(b)<L*length+abs(normal)*r)&(abs(normal)>1e-13)
    A=np.maximum(curve[active],0).sum()
    capacity=np.maximum(curve,0).sum()
    signed=curve@weights
    # Public forward values at three legal settings. All extra affine terms cancel.
    pre=points@W+b
    cash=[np.maximum(0,pre+k*r*normal)@head for k in (-1,0,1)]
    sample=(cash[0]+cash[2]-2*cash[1])/r
    width=abs(curve).sum()
    padding=width*np.sqrt(np.log(FAMILY/.01)/(2*SAMPLE))
    lower=sample.mean()-padding
    true=np.linalg.norm(op.NORM[0])
    ratio=np.divide(length,abs(normal),out=np.full_like(length,np.inf),where=abs(normal)>1e-13)
    near=np.sqrt(.93**-2-1)
    def claim(D,positive):
        # A gate failing either the angular or offset criterion has a bounded
        # average triangle. The offset bound optimizes over every tangent slope.
        angular=DENSITY*r/(L*near)
        displaced=DENSITY*r/(.15-r)*(6/7)**3/np.sqrt(7)
        bad=min(1.,max(angular,displaced))
        mass_both=max(0.,(D-bad*positive)/(1-bad)) if bad<1 else 0.
        if D<=1e-12:
            return dict(cosine_lower=0.,mass_at_93=0.,mass_both=0.)
        slope=DENSITY*positive*r/(L*D)
        mass=max(0.,D-DENSITY*positive*r/(L*near))
        return dict(cosine_lower=float(1/np.hypot(1,slope)),mass_at_93=float(mass/true),mass_both=float(mass_both/true))
    exact=claim(signed,A)
    blackbox=claim(lower,capacity)
    hit=(curve>0)&active
    actual=max(1/np.hypot(1,ratio[hit])) if hit.any() else 0.
    near_mass=sum(curve[hit&(ratio<=near)])
    aligned=hit&(ratio<=near)&(abs(b)<=.15*np.linalg.norm(W,axis=0))
    actual_both=curve[aligned].sum()
    assert true*exact["mass_both"]<=actual_both+2e-9
    assert exact["cosine_lower"]<=actual+2e-9
    assert true*exact["mass_at_93"]<=near_mass+2e-9
    return dict(curvature=float(signed/true),sample_curvature=float(sample.mean()/true),
                statistical_lower=float(lower/true),sampling_pad=float(padding/true),capacity=float(capacity),
                best_actual_cosine=float(actual),actual_both=float(actual_both/true),geometric=exact,output_only=blackbox)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache",type=Path,required=True)
    ap.add_argument("--output",type=Path,default=Path("whole_face.json"))
    args=ap.parse_args()
    rng=np.random.default_rng(89033)
    panels=[]
    for vec in op.NORM:
        direction=vec/np.linalg.norm(vec)
        z=rng.normal(size=(SAMPLE,8))
        z-=((z@direction)[:,None]*direction)
        z/=np.linalg.norm(z,axis=1)[:,None]
        z*=L*rng.uniform(size=(SAMPLE,1))**(1/7)
        assert np.max(abs(z))+max(RADII)<1
        panels.append((direction,z))
    rows=[]
    for seed in atlas.SEEDS:
        for kind in op.TARGETS:
            net=atlas.make_model((24,),seed,inputs=8,outputs=1)
            net.load_state_dict(torch.load(args.cache/f"option-separate-shallow-{seed}-{kind}.pt",weights_only=True))
            (w,b),(head,_)=atlas.affines(net)
            for i,(direction,points) in enumerate(panels):
                for r in RADII:
                    rows.append(dict(seed=seed,training=kind,right=i,radius=r,
                                     **trial(op.ROT@w,b,head[:,0],direction,points,r)))
    args.output.write_text(json.dumps(dict(sample=SAMPLE,family=FAMILY,rows=rows),indent=2)+"\n",
                           encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
