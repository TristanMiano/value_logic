"""Which full inspection files can lie behind an admissible staged amendment?"""
from fractions import Fraction as Q
from collections import defaultdict

from amendment import design
from bird_challenges import guard_paths

S=Q(3,4)
F=Q(1,10)


def files(e,kind,depth,limit):
    combined=defaultdict(lambda:[Q(0),Q(0)])
    for (n,k,passed),multiplicity in guard_paths(kind,depth,limit).items():
        row=combined[passed,2*k-n]
        row[0]+=e*multiplicity*S**k*(1-S)**(n-k)
        row[1]+=(1-e)*multiplicity*(1-S)**k*S**(n-k)
    assert sum(g+b for g,b in combined.values())==1
    return combined


def price(e,kind):
    m,tr=design(float(e),kind)
    limit=int(tr.max_slots)
    rows=files(e,kind,m,limit)
    passed=[(j,g,b) for (yes,j),(g,b) in rows.items() if yes]
    g,b=(sum(r[i] for r in passed) for i in (1,2))
    mass=g+b
    worst=min(x/(x+y) for _,x,y in passed)
    harmful=[(x,y) for _,x,y in passed if x-y<F*(x+y)]
    refined=sum(max(Q(0),x-y-F*(x+y)) for _,x,y in passed)
    coarse=max(Q(0),g-b-F*mass)
    extra=(refined-coarse)/mass
    print("prior, method, depth, qualifying probability, positive posterior, worst file",
          e,kind,m,round(float(mass),6),round(float(g/mass),6),round(float(worst),8))
    print("qualifying mass with harmful switch (conditional), value of net tally per pass",
          round(float(sum(x+y for x,y in harmful)/mass),6),round(float(extra),8))
    for threshold in (Q(11,20),Q(3,4)):
        all_margin=g-threshold*mass
        floor=sum(min(Q(0),x-threshold*(x+y)) for _,x,y in passed)
        share=(-floor/(all_margin-floor) if floor<0 and all_margin>=0 else Q(int(all_margin<0)))
        assert all_margin>=0
        print("desired posterior, least independent custody",threshold,round(float(share),6))
    if kind=="flags":
        minimal=m*(m+1)//2+m-(2**(m+1)-2)
        assert min(j for j,_,_ in passed)==minimal
    else:
        assert len(passed)==1 and extra==0


def main():
    for e in (Q(1,4),Q(1,10),Q(3,100),Q(1,100)):
        for kind in ("unanimity","capped tally","flags"):
            price(e,kind)


if __name__=="__main__":
    main()
