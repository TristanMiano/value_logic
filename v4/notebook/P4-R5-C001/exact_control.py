"""Directed arithmetic replay for selected closed-loop deadline licenses."""

import argparse
from decimal import Decimal, localcontext, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction as F
from functools import lru_cache
import json
from math import factorial
from pathlib import Path

import atlas
import cart_critic as cc
import control_licenses as fast
import numpy as np


D = 1<<60
P = 1<<140
MICRO = 10**6
HALF_PAD = 250
CAP = 8


def down(q):
    return (q.numerator*D)//q.denominator


def up(q):
    return -down(-q)


def enc(q):
    q = F(q)
    return down(q),up(q)


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def neg(a):
    return -a[1],-a[0]


def mul(a,b):
    products = [x*y for x in a for y in b]
    return min(products)//D,-((-max(products))//D)


def inv(a):
    assert a[0]>0
    return D*D//a[1],-((-D*D)//a[0])


def scale(a,q):
    return mul(a,enc(q))


def atan_bound(inv_x):
    x = F(1,inv_x)
    partial = sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(30))
    return partial,partial+x**61/61


p,q = atan_bound(5),atan_bound(239)
# Machin's identity pi = 16 atan(1/5) - 4 atan(1/239).
THETA = down((16*p[0]-4*q[1])/15),up((16*p[1]-4*q[0])/15)
POS = enc(F(12,5))


@lru_cache(maxsize=65536)
def trig_at(x,sine):
    if x<0:
        value = trig_at(-x,sine)
        return neg(value) if sine else value
    arg = F(x,D)
    assert arg<F(1,4)
    offset = int(sine)
    lead = sum((-1)**j*arg**(2*j+offset)/factorial(2*j+offset) for j in range(6))
    other = lead+arg**(12+offset)/factorial(12+offset)
    return down(lead),up(other)


def motion(box,action):
    xy,v,t,z = box
    sn = (trig_at(t[0],True)[0],trig_at(t[1],True)[1])
    ends = [trig_at(t[0],False),trig_at(t[1],False)]
    co = (min(x[0] for x in ends),D if t[0]<=0<=t[1] else max(x[1] for x in ends))
    zz = mul(z,z)
    if z[0]<=0<=z[1]:
        zz = (0,zz[1])
    tmp = scale(add(enc(10 if action else -10),scale(mul(zz,sn),F(1,20))),F(10,11))
    den = scale(add(enc(F(4,3)),neg(scale(mul(co,co),F(1,11)))),F(1,2))
    angular = mul(add(scale(sn,F(49,5)),neg(mul(co,tmp))),inv(den))
    horizontal = add(tmp,neg(scale(mul(angular,co),F(1,22))))
    # A physical perturbation of up to 1e-12 in each component per step is covered.
    fuzz = up(F(1,10**12))
    return tuple(add(add(b,scale(d,F(1,50))),(-fuzz,fuzz)) for b,d in zip(box,(v,horizontal,z,angular)))


def split_live(box):
    live = list(box)
    may_fail = False
    for j,(low,high) in ((0,POS),(2,THETA)):
        a,b = box[j]
        may_fail |= a < -low or b > low
        if a>high or b < -high:
            return True,None
        live[j] = max(a,-high),min(b,high)
    return may_fail,tuple(live)


def dyadic(a):
    num,den = float(a).as_integer_ratio()
    assert D%den==0
    return num*(D//den)


@lru_cache(maxsize=32768)
def exponential(x,upper):
    # A dyadic with at most 60 fractional places is represented exactly in this context.
    with localcontext() as ctx:
        ctx.prec=95
        arg=Decimal(x)/Decimal(D)
        y=arg.exp()  # correctly rounded, bracket by the two adjacent Decimal numbers
        ctx.rounding=ROUND_CEILING if upper else ROUND_FLOOR
        value=(y.next_plus() if upper else y.next_minus())*Decimal(P)
        return int(value.to_integral_value(rounding=ctx.rounding))


class ExactJudge:
    def __init__(self,net):
        self.layers=[]
        for weight,bias in net:
            w=np.vectorize(dyadic,otypes=[object])(weight)
            b=np.vectorize(dyadic,otypes=[object])(bias)
            self.layers.append((np.maximum(w,0),np.minimum(w,0),b))

    def choices(self,box):
        lo,hi=np.array(box,dtype=object).T
        for j,(pos,neg_,bias) in enumerate(self.layers):
            lower = (lo@pos+hi@neg_)//D+bias
            upper = -((-hi@pos-lo@neg_)//D)+bias
            if j<2:
                lo,hi=np.maximum(0,lower),np.maximum(0,upper)
            else:
                lo,hi=lower.reshape(2,-1),upper.reshape(2,-1)
        est=[fast.expected_bounds(np.asarray(a,float)/D,np.asarray(b,float)/D,cc.GRID) for a,b in zip(lo,hi)]
        for a,b in ((0,1),(1,0)):
            if est[a][0]<=est[b][1]+2*HALF_PAD/MICRO:
                continue
            cut=round(MICRO*(est[a][0]+est[b][1])/2)
            tests=[]
            for act,price,above in ((a,cut+HALF_PAD,True),(b,cut-HALF_PAD,False)):
                offset=max(hi[act])
                value=0
                for j,z in enumerate(cc.GRID):
                    coef=int(z)*MICRO-price
                    use_upper=(coef<0) if above else (coef>0)
                    x=int((hi if use_upper else lo)[act,j]-offset)
                    value+=coef*exponential(x,use_upper)
                tests.append(value>0 if above else value<0)
            if all(tests):
                return (a,)
        return (0,1)


def exact(judge,box,horizon):
    live=[box]
    failure=False
    visits=branches=0
    for _ in range(horizon-1):
        batch=[]
        for x in live:
            acts=judge.choices(x)
            visits+=1
            branches+=len(acts)>1
            for a in acts:
                bad,z=split_live(motion(x,a))
                failure |= bad
                if z is not None:
                    batch.append(z)
        if len(batch)>CAP:
            batch.sort(key=lambda z:sum(z[2]))
            groups=np.array_split(np.arange(len(batch)),CAP)
            live=[tuple((min(batch[i][j][0] for i in g),max(batch[i][j][1] for i in g))
                        for j in range(4)) for g in groups]
        else:
            live=batch
    return ("unknown" if failure and live else "safe" if live else "fails"),visits,branches


def panel_test(judge,state,radius,h,parts):
    base=[enc(F(float(z))) for z in state]
    t=F(float(state[2]))
    values=[]
    for i in range(parts):
        box=base.copy()
        lo=t-radius+2*radius*i/parts
        hi=t-radius+2*radius*(i+1)/parts
        box[2]=down(lo),up(hi)
        values.append(exact(judge,tuple(box),h))
    unique={v[0] for v in values}
    return (list(unique)[0] if len(unique)==1 else "unknown",
            sum(v[1] for v in values),sum(v[2] for v in values))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache",type=Path,required=True)
    p.add_argument("--output",type=Path,default=Path("exact_control.json"))
    ns=p.parse_args()
    net,_=cc.load(ns.cache)
    judge,explore=ExactJudge(net),fast.Judge(net)
    states,groups=fast.panel(ns.cache)
    result=[]
    for h,rad,goal in [(10,F(1,4000),"safe"),(10,F(1,4000),"fails"),
                       (10,F(1,400),"safe"),(25,F(1,4000),"safe"),(25,F(1,4000),"fails")]:
        candidates=[]
        for i,state in enumerate(states):
            val=fast.check(explore,state,float(rad),"box")[h]
            if val["label"]==goal:
                candidates.append((val["branch_visits"]==0,val["visits"],i))
        if not candidates:
            continue
        _,_,i=min(candidates)
        trials=[]
        for parts in (1,4,16):
            tag,visits,branches=panel_test(judge,states[i],rad,h,parts)
            trials.append(dict(parts=parts,label=tag,state_boxes=visits,ambiguous=branches))
            if tag!="unknown":
                assert tag==goal
                break
        result.append(dict(horizon=h,radius=str(rad),expected=goal,panel_index=i,group=str(groups[i]),
                           center_as_binary64=[float(v).hex() for v in states[i]],trials=trials))
        print(result[-1],flush=True)
    data=dict(fixed_point_scale=str(D),maximum_each_action_cash_error=HALF_PAD/MICRO,
              maximum_component_motion_error=1e-12,results=result)
    ns.output.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8",newline="\n")


if __name__=="__main__":
    main()
