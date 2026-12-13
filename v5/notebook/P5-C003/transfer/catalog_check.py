"""Exact primal and dual replay from decimal weights, without using the LP solver."""
from fractions import Fraction as F
from math import lcm
from itertools import combinations
import json
import numpy as np
from curves import BOARDS,Exact,price,cuts,ONE,HALF,ZERO
from catalog import OUT,TARGETS,MODES


def norm(values):
    a=[F(str(z[-1])) for z in values]
    total=sum(a)
    assert min(a)>=0 and total>0
    return [x/total for x in a]


def intvec(q):
    b=lcm(*(v.denominator for v in q))
    return [int(v*b) for v in q],b


class Check:
    def __init__(self,board,record):
        g=Exact(board)
        profiles=sorted({p for row in g.q for p in row})
        assert len(profiles)==record["count"]
        self.P=profiles
        S=sorted(set(cuts(profiles))|{HALF,ONE})
        self.S=S
        values=[price(p,x) for p in profiles for x in S]
        vec,self.unit=intvec(values)
        self.entries=np.array(vec,dtype=object).reshape(len(profiles),len(S))
        self.i,self.j=np.triu_indices(len(profiles),1)
        self.x=self.entries[self.i]
        self.y=self.entries[self.j]
        self.diff=abs(self.x-self.y).max(1)
        assert min(self.diff)>0
        self.forms=[]
        self.cost=[]
        self.names=[]
        for n,tag in enumerate("eun",1):
            for ix in combinations(range(len(S)),n):
                left,right=S[ix[0]],S[ix[-1]]
                if n==1:
                    cf=[ONE]
                    width=ONE
                elif n==2:
                    cf=[-ONE,ONE]
                    width=right-left
                else:
                    center=S[ix[1]]
                    cf=[(right-center)/(right-left),-ONE,(center-left)/(right-left)]
                    width=(center-left)*(right-center)/(right-left)
                vec,d=intvec(cf)
                self.forms.append(sum(self.entries[:,k]*v for k,v in zip(ix,vec)))
                self.cost.append(F(1,8*(self.unit*d)**2)/width)
                self.names.append(tag+":"+":".join(str(S[k]) for k in ix))
        assert self.names==record["names"]
        self.records=record["results"]

    def primal(self,p,t,mode,rows):
        weights=norm(p)
        if mode=="focused":
            costs=[self.cost[k] if j==-1 else F(1,4*self.unit) for k,j,w in p]
        else:
            assert all(self.names[k][0] in mode for k,w in p)
            costs=[self.cost[k] for k,w in p]
        masses,D=intvec([c*w for c,w in zip(costs,weights)])
        score=np.zeros(len(self.i),dtype=object)
        for item,a in zip(p,masses):
            k=item[0]
            if mode=="focused" and item[1]>=0:
                j=item[1]
                assert k<len(self.S)
                z=self.x[j,k]+self.y[j,k]
                x,y=self.x[:,k],self.y[:,k]
                height=abs(x-y)-abs(x+y-z)
                score+=np.maximum(height,0)*a
            else:
                v=self.forms[k]
                gap=v[self.i]-v[self.j]
                score+=gap*gap*a
        if t is None:
            return min(F(int(score[j])*self.unit**2,D*self.diff[j]**2) for j in rows)
        return F(int(min(score[rows])),D)

    def dual(self,q,t,mode,rows):
        use=[k for k,w in q]
        assert set(use)<=set(rows)
        weights=norm(q)
        if t is None:
            weights=[w*F(self.unit**2,self.diff[j]**2) for j,w in zip(use,weights)]
        ints,D=intvec(weights)
        best=ZERO
        for k,v in enumerate(self.forms):
            if self.names[k][0] not in ("e" if mode=="focused" else mode):
                continue
            val=sum((v[self.i[j]]-v[self.j[j]])**2*a for j,a in zip(use,ints))
            best=max(best,F(val,D)*self.cost[k])
        if mode=="focused":
            # Exact maximum of the sum of piecewise linear equal-prior
            # regret tents. Coordinates measured in half units.
            for k in range(len(self.S)):
                events={}
                for j,z in zip(use,ints):
                    a,b=self.x[j,k],self.y[j,k]
                    for x,y in ((2*a,z),(2*b,z),(a+b,-2*z)):
                        events[x]=events.get(x,0)+y
                slope=last=height=peak=0
                for x,y in sorted(events.items()):
                    height+=slope*(x-last)
                    peak=max(height,peak)
                    last=x
                    slope+=y
                assert slope==height==0
                best=max(best,F(peak,4*self.unit*D))
        return best

    def run(self,t):
        key=str(t) if t is not None else "relative"
        item=self.records[key]
        rows=np.arange(len(self.diff))
        if t is not None:
            rows=rows[self.diff*t.denominator>2*self.unit*t.numerator]
        assert len(rows)==item["pairs"]
        for ix in ((0,len(self.S)-1),(0,self.S.index(HALF),len(self.S)-1)):
            sc=self.primal([(k,1) for k in ix],t,"e",rows)
            assert abs(float(sc)-item[("two","three")[len(ix)-2]])<1.e-12
        answers=[]
        for mode in MODES+("focused",):
            d=item[mode]
            a=self.primal(d["design"],t,mode,rows)
            b=self.dual(d["dual"],t,mode,rows)
            assert ZERO<a<=b
            assert abs(float(a)-d["lo"])<1.e-10 and abs(float(b)-d["hi"])<1.e-10
            assert b-a<F(1,10**10), (mode,float(a),float(b))
            answers.append(float(a))
        print(key," ".join("%.9g"%v for v in answers),flush=True)

    def collide(self):
        ix=[0,self.S.index(HALF),len(self.S)-1]
        valid=(self.x[:,ix]==self.y[:,ix]).all(1)
        if not valid.any():
            return
        j=(self.diff*valid).argmax()
        k=abs(self.x[j]-self.y[j]).argmax()
        print("same-triple",self.i[j],self.j[j],"at",self.S[k],"gap",
              F(self.diff[j],self.unit))
        print([str(F(x,self.unit)) for x in self.x[j,ix]])
        for p in (self.P[self.i[j]],self.P[self.j[j]]):
            print([[str(x) for x in row] for row in p])


if __name__=="__main__":
    table=json.loads(OUT.read_text())
    for board in BOARDS:
        model=Check(board,table[board])
        print(board,len(model.S),model.unit,flush=True)
        for t in TARGETS:
            model.run(t)
        model.collide()
