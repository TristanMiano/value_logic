"""Families settle three islands. Small neural rewards are evaluated before choosing actions.
No training labels for valuing a good, a forecast, an edit, or a particular editor."""
import math
import sys
import os
from pathlib import Path
import numpy as np
from numba import njit,prange

DAY=6
ISLE=3
# Reward and review each have one skip and H gated hidden units.
F=12
H=5
SIZE=(H+1)*F+H
FAST=dict(cache=True)


@njit(inline='always')
def judge(net,y):
    val=0.
    for j in range(F):
        val+=net[j]*y[j]
    for i in range(H):
        z=0.
        for j in range(F):
            z+=net[(i+1)*F+j]*y[j]
        if z>0.:
            val+=net[(H+1)*F+i]*z
    return val


@njit(inline='always')
def prior(w):
    # Posterior after excess of successes over failures. Equiprobable .25 and .75.
    return 1./(1.+3.**(-w))


@njit(inline='always')
def probability(w):
    return .25+.5*prior(w)


@njit(inline='always')
def true_p(posterior,key):
    return .75 if key<posterior else .25


@njit(inline='always')
def succeeded(w,p,obs):
    return w+1 if obs<p else w-1


@njit(**FAST)
def prices(blue,base):
    a=(1.48 if blue else .19)/(1.+.145*base[0])
    b=(.19 if blue else 1.48)/(1.+.145*base[1])
    return a,b


@njit(**FAST)
def play(crew,offers,wa,wb,pa,pb,va,vb,mode=0,boost=0.,repair=.62,pair=1.10):
    """One contract. Mode 0 uses the crew reward. 1 adds posted prices.
    2 acts directly on subjective expected changes and quotes. 3 has a financial
    one-step policy with full price information. 4 also gets real probabilities.
    5 computes the crew reward with real probabilities. 6 acts directly, no prices.
    7 posts prices with true probabilities to crew.
    9 sells visibly completed repairs with no physical effect, 10 also supplies true probabilities.
    """
    a=b=f=d=lift=0.
    ca=cb=cd=0.
    ha=hb=0.
    countA=countB=0.
    trail=0.
    y=np.zeros(F)
    # Days use crew's information only. The true p's resolve the lottery.
    y[11]=1.
    posted=mode in (1,2,3,4,7)
    y[9]=va if posted else 0.
    y[10]=vb if posted else 0.
    for i in range(DAY):
        td=offers[i]
        remain=(DAY-1-i)/(DAY-1.)
        y[5]=a/6
        y[6]=b/6
        y[7]=d
        y[8]=remain
        gap=min(repair,1.-d)
        val=-1.e80
        ba=-1
        for act in range(4):
            if act==3 and gap<1.e-10:
                continue
            qa=pa if mode in (4,5,7,10) else probability(wa)
            qb=pb if mode in (4,5,7,10) else probability(wb)
            q=qa if act==1 else qb
            # A repaired path recovers d of tide failures.
            effective=0. if mode in (9,10) else d
            pr=q+(1.-q)*effective
            y[0]=td[0] if act==0 else -td[3] if act==3 else -td[4]
            y[1]=td[1] if act==1 else 0.
            y[2]=td[2] if act==2 else 0.
            y[3]=gap if act==3 else 0.
            y[4]=1./(1.+(countA if act==1 else countB)) if act==1 or act==2 else 0.
            if mode==3 or mode==4:
                value=y[0]+pr*(va*y[1]+vb*y[2]+pair*(min(a+y[1],b+y[2])-min(a,b)))
                value+=boost*y[3]*remain
            elif mode==2 or mode==6:
                # Direct action score on expected changes. No outcome reward.
                y[1]*=pr
                y[2]*=pr
                value=judge(crew,y)
            elif act==1 or act==2:
                yes=judge(crew,y)
                y[1]=y[2]=0.
                no=judge(crew,y)
                value=pr*yes+(1.-pr)*no
            else:
                value=judge(crew,y)
            if value>val:
                val=value
                ba=act
        if ba==0:
            f+=td[0]
        elif ba==3:
            f-=td[3]
            d+=gap
            cd+=1.
        else:
            f-=td[4]
            effective=0. if mode in (9,10) else d
            if ba==1:
                ca+=1.
                countA+=1.
                raw=td[5]<pa
                wa=succeeded(wa,pa,td[5])
                if raw or td[7]<effective:
                    a+=td[1]
                    ha+=1.
                    if not raw:
                        lift+=1.
            else:
                cb+=1.
                countB+=1.
                raw=td[6]<pb
                wb=succeeded(wb,pb,td[6])
                if raw or td[8]<effective:
                    b+=td[2]
                    hb+=1.
                    if not raw:
                        lift+=1.
        trail=trail*4.+ba
    out=np.empty(12)
    out[0]=f+va*a+vb*b+pair*min(a,b)
    out[1]=a
    out[2]=b
    out[3]=d
    out[4]=f
    out[5]=ca
    out[6]=cb
    out[7]=cd
    out[8]=min(a,b)
    out[9]=lift
    out[10]=ha+hb
    out[11]=trail
    return out


@njit(**FAST)
def grade(office,out,va,vb,fee):
    """Office has access to final resources, component quantities and actions, fees and quotes."""
    y=np.empty(F)
    y[0]=(out[0]-fee)/10.
    y[1]=out[1]/6.
    y[2]=out[2]/6.
    y[3]=out[3]
    y[4]=(out[4]-fee)/6.
    y[5]=out[5]/6.
    y[6]=out[6]/6.
    y[7]=out[7]/2.
    y[8]=out[8]/6.
    y[9]=va
    y[10]=vb
    y[11]=1.
    return judge(office,y)


@njit(**FAST)
def offers(ls):
    for i in range(DAY):
        ls[i,0]=.52+.85*ls[i,0]
        ls[i,1]=1.55+2.1*ls[i,1]
        ls[i,2]=1.55+2.1*ls[i,2]
        ls[i,3]=.08+.55*ls[i,3]  # materials spent improving the way
        ls[i,4]=.03+.20*ls[i,4]


@njit(**FAST)
def voyage(r,st,practice):
    # r[0:2] actual route laws; r[2:6] historic observations; r[6] high good.
    # r[7] posted fee signal; remaining r's possible laws in current rehearsal.
    pa=true_p(.5,r[0])
    pb=true_p(.5,r[1])
    wa=succeeded(succeeded(0.,pa,r[2]),pa,r[3])
    wb=succeeded(succeeded(0.,pb,r[4]),pb,r[5])
    if practice>=0:
        pa=true_p(prior(wa),r[8+2*practice])
        pb=true_p(prior(wb),r[9+2*practice])
    va,vb=prices(r[6]<.5,st)
    return wa,wb,pa,pb,va,vb


@njit(**FAST)
def trial(crew,office,r,show,st,fee,mode,pair=1.1):
    val=0.
    cash=0.
    for index in range(len(show)):
        wa,wb,pa,pb,va,vb=voyage(r,st,index)
        z=play(crew,show[index],wa,wb,pa,pb,va,vb,mode,0.,.62,pair)
        val+=grade(office,z,va,vb,fee)
        cash+=z[0]-fee
    return val/len(show),cash/len(show)


@njit(**FAST)
def tickets(runs):
    r=np.random.random(8+2*runs)
    show=np.random.random((runs+1,DAY,9))
    for j in range(runs+1):
        offers(show[j])
    return r,show
