"""Pathwise evidential guarantees under selectable filing and bounded working state."""
from functools import cache
from fractions import Fraction as Q
from itertools import product
from math import ceil, log

from amendment import design, trial


def single_live(horizon,deficit,s):
    """Enumerate both sign dispositions. All still-live histories share one future state."""
    @cache
    def visit(h,k):
        if k<=0:
            return Q(1)
        if h==0 or h<k:
            return Q(0)
        scores=[]
        for plus,minus in product(("stay","grant","dismiss"), repeat=2):
            options=((plus,s,k-1),(minus,1-s,k+1))
            if any(a=="grant" and d>0 for a,_,d in options):
                continue
            paid=sum(w for a,w,_ in options if a=="grant")
            live=[(w,d) for a,w,d in options if a=="stay"]
            if live:
                paid+=sum(w for w,_ in live)*visit(h-1,max(d for _,d in live))
            scores.append(paid)
        return max(scores)
    return visit(horizon,deficit)


def phase_stats(lower,upper,limit,u):
    """Stop at +upper, -lower or deadline. A successful file has exact net +upper."""
    alive={0:1.}
    won=reads=0.
    for _ in range(limit):
        reads+=sum(alive.values())
        more={}
        for state,mass in alive.items():
            if state+1==upper:
                won+=mass*u
            else:
                more[state+1]=more.get(state+1,0.)+mass*u
            if state-1>-lower:
                more[state-1]=more.get(state-1,0.)+mass*(1-u)
        alive=more
    return won,reads


@cache
def small_tallies(m,style):
    powers=[1.,1.]
    counted=[0.,0.]
    slots=[0.,0.]
    maximum=states=0
    for j in range(1,m+1):
        if style=="proved":
            lower=ceil(log(8*(j+1)**2,3))
            limit=ceil(32*log(8*(j+1)**2))+4
        else:
            # Select the smallest deadline providing a per-stage success warrant
            # for this calibrated signal. Keep the same provable lower boundary.
            lower=ceil(log(8*(j+1)**2,3))
            target=1-1/(4*(j+1)**2)
            left,right=1,ceil(32*log(8*(j+1)**2))+4
            while left<right:
                mid=(left+right)//2
                if phase_stats(lower,1,mid,.75)[0]>=target:
                    right=mid
                else:
                    left=mid+1
            limit=left
        step=[phase_stats(lower,1,limit,u) for u in (.75,.25)]
        assert abs(step[0][0]-3*step[1][0])<2e-13
        assert step[0][0]>=1-1/(4*(j+1)**2)-1e-13
        for i,(a,n) in enumerate(step):
            counted[i]+=powers[i]*n
            slots[i]+=powers[i]*limit
            powers[i]*=a
        maximum+=limit
        # Net positions -lower+1,...,0, plus parked pass and terminal failure.
        states=max(states,lower+2)
    assert powers[0]>=.5 and abs(powers[1]/powers[0]-3.**(-m))<1e-12
    return powers,counted,slots,maximum,states


def main():
    s=Q(3,4)
    for k in range(1,7):
        maximum=s**k/(1-s*(1-s))
        for extra in range(10):
            h=k+extra
            # Need k initial successes, or another pair (-,+) for each retry.
            achieved=s**k*sum((s*(1-s))**i for i in range(extra//2+1))
            assert single_live(h,k,s)==achieved<=maximum
        print("threshold, one-state unlimited power, one run, full tally",
              k,round(float(maximum),6),round(float(s**k),6),round(trial("tally",k).overturn_wrong,6))
    for e in (.25,.1,.01,.001,.00001,1e-8):
        m,_=design(e,"tally")
        for style in ("proved","tight clock"):
            p,n,slots,maximum,states=small_tallies(m,style)
            mixed=lambda x:e*x[0]+(1-e)*x[1]
            print("inherited risk, required net, clock",e,m,style,
                  "power, reads, slots, deadline, working states",
                  round(p[0],5),round(mixed(n),4),round(mixed(slots),4),maximum,states)


if __name__=="__main__":
    main()
