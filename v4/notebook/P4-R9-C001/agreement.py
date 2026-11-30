"""Two fully editable lineages with identical stationary counts, opposite local drifts."""
from fractions import Fraction as F

from assays import boundary_profile
from pressure import phenotype


def neutral_rows(n,mu):
    rows=[]
    for k in range(n+1):
        x=F(k,n)
        parent=(1-mu)*x+mu/2
        rows.append(((1-x)*parent,x*(1-parent)))
    return rows


def stationary(rows):
    weights=[F(1)]
    for k in range(len(rows)-1):
        weights.append(weights[-1]*rows[k][0]/rows[k+1][1])
    return [w/sum(weights) for w in weights]


def metropolis(weights):
    rows=[]
    for k,w in enumerate(weights):
        up=min(1,weights[k+1]/w)/F(2) if k+1<len(weights) else F(0)
        down=min(1,weights[k-1]/w)/F(2) if k>0 else F(0)
        rows.append((up,down))
    return rows


def phase(law,n,mu,gap,steps):
    rows=[]
    for k in range(n+1):
        x=k/n
        _,red,blue=phenotype(x,gap,.2,0)
        parent=(1-mu)*x*red/(x*red+(1-x)*blue)+mu/2
        rows.append(((1-x)*parent,x*(1-parent)))
    for _ in range(steps):
        next_law=[0.]*(n+1)
        for k,(v,(up,down)) in enumerate(zip(law,rows)):
            next_law[k]+=v*(1-up-down)
            if k<n:
                next_law[k+1]+=v*up
            if k:
                next_law[k-1]+=v*down
        law=next_law
    assert abs(sum(law)-1)<1e-12
    return law


def main():
    n=20;mu=F(1,50)
    rows=neutral_rows(n,mu)
    pi=stationary(rows)
    other=metropolis(pi)
    assert stationary(other)==pi
    print("stationary mass at unanimity / at least 90 percent agreement / center",
          *(round(float(x),6) for x in (pi[0]+pi[-1],sum(pi[:3]+pi[-3:]),pi[n//2])))
    for name,chain in (("copy and innovate",rows),("restoring chain",other)):
        odds=[down/up for up,down in chain[1:10]]
        h=boundary_profile(odds)
        up,down=chain[5]
        print(name,"up/down at five",round(float(up),6),round(float(down),6),
              "hit zero before ten from five",round(float(1-h[5]),6))
    for start in (2,18):
        for gap in (0,.1,.4):
            law=[float(i==start) for i in range(n+1)]
            for g in (0,gap,-gap,0):
                law=phase(law,n,float(mu),g,20*n)
                print(start,gap,g,"mean red/consensus",
                      round(sum(v*k/n for k,v in enumerate(law)),5),round(law[0]+law[-1],5))


if __name__=="__main__":
    main()
