"""Numerical checks by direct enumeration of small games, including all off-path script entries."""
import itertools
from scipy.optimize import minimize_scalar
from weather import *
from seasons import generated


def verify_bids(w,A):
    o=auction(w,A)
    for i,v in enumerate(A):
        for j,r in enumerate(o.x[:,i]):
            def objective(x):
                return expit(w.beta*(x-r))*(w.g+v*x-.5*x*x)
            result=minimize_scalar(lambda a:-objective(a),bounds=[0.,1.],method='bounded',
                                   options=dict(xatol=1.e-11))
            assert max(objective(0.),objective(1.),-result.fun)<objective(o.x[i,j])+1.e-10


def check(w,A,layer=True):
    h=len(A)
    I=list(range(h))
    z=I[h//2]
    f,r,t,s=.00025,.00025,.000125,.000125
    o,u,v=[auction(Q,A) for Q in w]
    pay=o.revenue
    alt=[u,v]
    # tuple (last worker, own cash, opponent cash), independent of standing worker
    # until surcharges are computed. Index by weather, rival standing order.
    def decide(a,op,wk,score):
        # Each day: choose temporary or keep own standard.
        def assess(i):
            return a.revenue[i,op]+score*a.aid[i,op]-t*(i!=wk)
        return max([wk]+I,key=assess)
    qa=[];qf=[];qw=[];qq=[];qc=[];ql=[];qt=[]
    allrules=list(itertools.product(I,repeat=h*2))
    for x in I:
        # Evaluate all bound rules on every available response.
        def run(table,coin=False):
            profits=[]
            for p in [z]+[i for i in I if i!=z]:
                fc=oc=0.
                for j,o3 in enumerate(alt):
                    indexes=[0,1] if coin else [j]
                    for l in indexes:
                        i=table[2*p+l]
                        factor=.5/len(indexes)
                        fc+=factor*(o3.revenue[i,p]-t*(i!=x))
                        oc+=factor*o3.revenue[p,i]
                for now in [p]+[i for i in I if i!=p]:
                    if p!=z and now!=p and not layer:
                        continue
                    profits.append((oc+pay[now,x]-f*(p!=z)-t*(now!=p),fc+pay[x,now]))
            # At equal profit prefer unchanged standing authority then ascending quote.
            later=max(profits,key=lambda pair:pair[0])[1]
            options=[x]+I if layer or x==z else [x]
            today=max(pay[h0,z]-t*(x!=h0) for h0 in options)-f*(x!=z)
            return today+later
        for a,weight in enumerate(A):
            table=tuple(decide(day,p,x,weight) for p in I for day in alt)
            outcome=run(table)-r*(a!=z)
            qa.append(outcome)
            if a==z:ql.append(outcome)
            if a==x:qt.append(outcome)
        for a,b in itertools.product(I,repeat=2):
            table=(a,b)*h
            qw.append(run(table)-s)
            qq.append(run(table,True)-s)
            if a==b:qf.append(qw[-1])
        qc.extend([run(table)-s for table in allrules])
    result=agenda(w,A,layer=layer)
    for name,arr in [('paid',qa),('retained',ql),('tied',qt),('coin',qq+ql),
                     ('fix',qf+ql),('learn',qw+ql),('unlimited',qc+ql)]:
        assert abs(max(arr)-result[name])<1.e-9,(name,max(arr),result[name])


if __name__=='__main__':
    for x in [Market(.4,6.),generated(0),generated(21)]:
        verify_bids(x,STAFF)
        for family in calendar_cases(x).values():
            for layer in [False,True]:
                check(family,np.array([-.27,0.,.07]),layer)
    print("Best replies, script maxima and both firms' authority options agree.")
