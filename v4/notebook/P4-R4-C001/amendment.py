"""Voluntary investigation of a judge's own inherited ruling with one persistent bit."""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import cache
from math import ceil, expm1, log, log1p

S = .75
FILING = .10
KAPPA = 1/3
CAP = .10


@dataclass(frozen=True)
class Trial:
    overturn_wrong: float
    overturn_right: float
    reads_wrong: float
    reads_right: float
    slots_wrong: float
    slots_right: float
    max_slots: float


def run_of(m,p):
    return p**m,(1-p**m)/(1-p)


def flagged_stages(m,p):
    survive = 1.
    reads = slots = 0.
    for j in range(1,m+1):
        blocks = 2**j
        match_block = p**j
        passed = -expm1(blocks*log1p(-match_block))
        reads += survive*((1-match_block)/(1-p))*passed/match_block
        slots += survive*j*blocks  # release at the end of the first failed or last stage
        survive *= passed
    return survive,reads,slots


def limited_tally(m,p,deadline):
    # Absorb on +m, -1, or expiry. Only a hit at +m changes the ruling.
    alive = [1.]+[0.]*(m-1)
    won=used=0.
    for _ in range(deadline):
        used += sum(alive)
        won += p*alive[-1]
        more = [0.]*m
        for j,mass in enumerate(alive):
            if j+1<m:
                more[j+1] += p*mass
            if j>0:
                more[j-1] += (1-p)*mass
        alive = more
    return won,used


@cache
def trial(kind,m):
    if kind=="unanimity":
        a,nw = run_of(m,S)
        b,nr = run_of(m,1-S)
        return Trial(a,b,nw,nr,nw,nr,m)
    if kind=="flags":
        a,nw,sw = flagged_stages(m,S)
        b,nr,sr = flagged_stages(m,1-S)
        return Trial(a,b,nw,nr,sw,sr,(m-1)*2**(m+1)+2)
    if kind=="capped tally":
        cap = 8*m
        a,nw = limited_tally(m,S,cap)
        b,nr = limited_tally(m,1-S,cap)
        assert abs(b/a-3.**(-m))<1e-12
        return Trial(a,b,nw,nr,nw,nr,cap)
    if kind!="tally":
        raise ValueError(kind)
    a = (1-1/3)/(1-3.**(-m-1))
    b = a*3.**(-m)
    nw,nr = ((m+1)*a-1)/(2*S-1),(1-(m+1)*b)/(2*S-1)
    return Trial(a,b,nw,nr,nw,nr,float("inf"))


def design(e,kind,kappa=KAPPA):
    if kind=="flags":
        m=1
        while (1-e)*trial(kind,m).overturn_right>kappa*e*trial(kind,m).overturn_wrong:
            m+=1
    else:
        m=max(1,ceil(log((1-e)/(kappa*e),3)-1e-13))
    return m,trial(kind,m)


@dataclass
class Step:
    depth: int
    buy: float
    correction: float
    false_change: float
    reads: float
    slots: float
    read_fees: float
    amend_fees: float
    ceiling: float


def step(e,kind,cap=CAP,power=1.,filing=FILING,kappa=KAPPA):
    m,v = design(e,kind,kappa)
    true_change,false_change = e*v.overturn_wrong,(1-e)*v.overturn_right
    gain,changes = true_change-false_change,true_change+false_change
    reads = e*v.reads_wrong+(1-e)*v.reads_right
    slots = e*v.slots_wrong+(1-e)*v.slots_right
    cutoff = max(0.,min(cap,(gain-filing*changes)/reads))
    buy = (cutoff/cap)**power
    fee = power/(1+power)*cutoff*reads
    return Step(m,buy,buy*gain,buy*false_change,buy*reads,buy*slots,
                buy*fee,buy*filing*changes,v.max_slots)


def evolve(kind,dates=(10,100,1000,10000,100000),hazard=0.):
    e=.5
    totals = [0.]*6
    for date in range(1,max(dates)+1):
        prior = hazard+(1-2*hazard)*e
        st=step(prior,kind)
        e=prior-st.correction
        for j,amount in enumerate((st.buy,st.reads,st.slots,st.false_change,st.read_fees,st.amend_fees)):
            totals[j]+=amount
        if date in dates:
            print(kind,"hazard, date, error, funded inquiries, reads, slots, wrong changes, read & filing fees, last depth",
                  hazard,date,round(e,9),*[round(z,5) for z in totals],st.depth)
        if not hazard:
            assert totals[-2]+totals[-1]<=.5-e+1e-11
    return e,totals


def exact_flags(m,p):
    """Independent finite-state evolution using the public slots and four local modes."""
    # Modes are dead campaign, satisfied stage, intact block, spoiled block.
    mass=(Q(0),Q(0),Q(1),Q(0))
    reads=slots=Q(0)
    for j in range(1,m+1):
        dead,satisfied,intact,spoiled=mass
        assert spoiled==intact==0 or j==1
        if j>1:
            intact,satisfied = satisfied,Q(0)
        slots += (1-dead)*j*2**j
        for _ in range(2**j):
            intact,spoiled=intact+spoiled,Q(0)
            for _ in range(j):
                reads+=intact
                intact,spoiled=p*intact,spoiled+(1-p)*intact
            satisfied,intact=satisfied+intact,Q(0)
        dead,spoiled=dead+spoiled,Q(0)
        mass=dead,satisfied,intact,spoiled
        assert sum(mass)==1
    return mass[1],reads,slots


def main():
    for m in (1,2,3,4):
        for p in (Q(1,4),Q(3,4)):
            x=exact_flags(m,p)
            y=flagged_stages(m,float(p))
            assert all(abs(float(a)-b)<1e-10 for a,b in zip(x,y))
    print("eight exact four-mode state evolutions agree with the closed form")
    for kind in ("unanimity","tally","capped tally","flags"):
        evolve(kind)
        for e in (.1,.01,.001,.00001):
            st=step(e,kind)
            print("at inherited error",e,kind,st)
    for h in (.01,.001,.0001):
        for kind in ("tally","flags"):
            evolve(kind,(20000,),h)


if __name__=="__main__":
    main()
