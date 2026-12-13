"""T157–T159. Uniform-price design on a full continuous menu by finite reduction.
All archive inputs are reconstructed exactly. LP values are numerical certificates."""
import argparse
from itertools import combinations
from pathlib import Path
from fractions import Fraction as F
import json
from time import perf_counter
import numpy as np
from scipy.optimize import linprog
from curves import BOARDS,Exact,price,cuts,ONE,ZERO,HALF

TARGETS=(F(1,100),F(1,40),F(1,20),F(1,10),None)
MODES=("e","en","eu","enu")
OUT=Path(__file__).with_suffix(".json")


def game(matrix):
    """Maximize lower expected value on rows. Return checked probability vectors."""
    n,m=matrix.shape
    scale=1/max(1.e-14,np.min(matrix.max(1)))
    # The minimum row maximum provides a valid upper bound on the game value.
    result=linprog(np.r_[np.zeros(m),-1.],
        A_ub=np.column_stack((-matrix*scale,np.ones(n))),b_ub=np.zeros(n),
        A_eq=np.r_[np.ones(m),0.][None,:],b_eq=[1.],method="highs-ds",
        options={"dual_feasibility_tolerance":1e-9,"primal_feasibility_tolerance":1e-9})
    if not result.success:
        raise ValueError(result.message)
    def norm(v):
        w=np.maximum(v,0.)
        return w/w.sum()
    p=norm(result.x[:-1])
    q=norm(-result.ineqlin.marginals)
    assert np.abs((p@matrix.T).min()-(q@matrix).max())*scale<1e-6
    return p,q


def trim(index,values):
    return [[int(i),float(w)] for i,w in zip(index,values) if w>0]


class Prices:
    def __init__(self,board):
        g=Exact(board)
        self.profiles=sorted({v for row in g.q for v in row})
        points=sorted(set(cuts(self.profiles))|{HALF,ONE})
        self.points=points
        self.rat=[[price(v,x) for x in points] for v in self.profiles]
        self.a=np.array(self.rat,float)
        self.x=x=np.array(points,float)
        self.i,self.j=np.triu_indices(len(self.a),1)
        delta=np.abs(self.a[self.i]-self.a[self.j]).max(1)
        assert delta.min()>1.e-10
        self.dist=delta
        names=[]
        values=[]
        def col(tag,indices,vector):
            names.append(tag+":"+":".join(str(points[i]) for i in indices))
            values.append(vector)
        for i in range(len(points)):
            col("e",(i,),self.a[:,i])
        for i,k in combinations(range(len(points)),2):
            col("u",(i,k),(self.a[:,k]-self.a[:,i])/np.sqrt(x[k]-x[i]))
        for i,j,k in combinations(range(len(points)),3):
            l=x[j]-x[i]
            r=x[k]-x[j]
            b=l*r/(l+r)
            y=(r*self.a[:,i]+l*self.a[:,k])/(l+r)-self.a[:,j]
            assert np.min(y)>-1e-12 and np.max(y)<=b+1e-12
            col("n",(i,j,k),y/np.sqrt(b))
        self.names=names
        self.B=np.array(values).T
        self.G=((self.B[self.i]-self.B[self.j])**2)/8

    def setup(self,t):
        use=np.ones(len(self.i),dtype=bool)
        if t is not None:
            use=self.dist>float(2*t)
            for idx in np.where(abs(self.dist-float(2*t))<=1.e-10)[0]:
                a,b=self.i[idx],self.j[idx]
                use[idx]=max(abs(x-y) for x,y in zip(self.rat[a],self.rat[b]))>2*t
        self.rows=np.flatnonzero(use)
        self.factor=1/self.dist[use]**2 if t is None else np.ones(use.sum())
        self.values=self.G[use]*self.factor[:,None]
        self.a1=self.a[self.i[use]]
        self.a2=self.a[self.j[use]]

    def uniform(self,mode):
        cols=np.array([i for i,name in enumerate(self.names) if name[0] in mode])
        A=self.values[:,cols]
        rows=np.unique(np.r_[np.argsort(A.max(1))[:16],np.argsort(A.mean(1))[:16]])
        for _ in range(500):
            p,q=game(A[rows])
            pay=A@p
            lo=pay.min()
            hi=(q@A[rows]).max()
            if hi<=lo*(1+2e-10)+1e-13:
                return dict(lo=lo,hi=hi,design=trim(cols,p),dual=trim(self.rows[rows],q))
            missed=np.setdiff1d(np.where(pay<hi)[0],rows)
            if not len(missed):
                raise ValueError((mode,lo,hi))
            rows=np.unique(np.r_[rows,missed[np.argsort(pay[missed])[:16]]])
        raise RuntimeError("constraint generation")

    def tent(self,i,z):
        a,b=self.a1[:,i],self.a2[:,i]
        return np.maximum(0,np.minimum(z-np.minimum(a,b),np.maximum(a,b)-z))*.5*self.factor

    def challenger(self,rows,q):
        # For the equal-prior Bayes certificate only. A weighted sum of tents
        # can attain its maximum at one of their peaks.
        use=rows[q>0]
        weight=q[q>0]*self.factor[use]
        best=[]
        for i in range(len(self.points)):
            a,b=self.a1[use,i,None],self.a2[use,i,None]
            z=((a+b)/2.).T
            terms=np.maximum(0,np.minimum(z-np.minimum(a,b),np.maximum(a,b)-z))
            v=.5*(weight@terms)
            j=v.argmax()
            best.append((v[j],i,int(self.rows[use[j]]),float(z[0,j])))
        return sorted(best,reverse=True)

    def focused(self):
        # Also allow the optimally mixed uniform entry questions. For those
        # equal-prior Bayes cost and worst-case two-file cost coincide.
        A=self.values[:,:len(self.points)].copy()
        rows=np.unique(np.r_[np.argsort(A.max(1))[:16],np.argsort(A.mean(1))[:16]])
        col=[(i,-1) for i in range(len(self.points))]
        for it in range(500):
            p,q=game(A[rows])
            pay=A@p
            lo=pay.min()
            v=(q@A[rows]).max()
            rivals=self.challenger(rows,q)
            hi=max(v,rivals[0][0])
            if hi<=lo*(1+2.e-7)+1e-14:
                return dict(lo=lo,hi=hi,steps=it,design=[
                    [int(i),int(r),float(w)] for (i,r),w in zip(col,p) if w>0],
                    dual=trim(self.rows[rows],q))
            missed=np.setdiff1d(np.where(pay<v)[0],rows)
            rows=np.unique(np.r_[rows,missed[np.argsort(pay[missed])[:8]]])
            add=[]
            for gain,i,row,z in rivals:
                if gain>v+1.e-13 and (i,row) not in col:
                    col.append((i,row))
                    add.append(self.tent(i,z))
            if add:
                A=np.column_stack((A,*add))
        raise RuntimeError("focused")

    def all(self,focus=True):
        data={}
        for t in TARGETS:
            self.setup(t)
            key="relative" if t is None else str(t)
            row={mode:self.uniform(mode) for mode in MODES}
            if focus:
                row["focused"]=self.focused()
            n=len(self.points)
            half=self.points.index(HALF)
            row["two"]=self.values[:,[0,n-1]].mean(1).min()
            row["three"]=self.values[:,[0,half,n-1]].mean(1).min()
            row["pairs"]=len(self.rows)
            data[key]=row
            print(key,len(self.rows),[round(float(row[k]["lo"])*1e6,5)
                  for k in MODES+(("focused",) if focus else ())],flush=True)
        return dict(results=data,names=self.names,count=len(self.a))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--board",choices=BOARDS)
    p.add_argument("--skip-focused",action="store_true")
    args=p.parse_args()
    data={}
    for name in ([args.board] if args.board else BOARDS):
        clock=perf_counter()
        g=Prices(name)
        print(name,len(g.a),len(g.points),g.G.shape,flush=True)
        data[name]=g.all(not args.skip_focused)
        print("seconds",round(perf_counter()-clock,3),flush=True)
    if not (args.board or args.skip_focused):
        OUT.write_text(json.dumps(data,sort_keys=True,separators=(",",":"))+"\n",
                       encoding="utf-8")
