"""Which earlier crop judgments survive the loss of the shared environment key?"""

from collections import defaultdict

import numpy as np
from scipy import sparse
from scipy.optimize import linear_sum_assignment, linprog

from field_trials import DEFAULT, TRAITS, blocks, load_plots


def matched_mean(cost, groups, highest):
    total=0.
    for rr,cc in groups:
        a=cost[np.ix_(rr,cc)]
        if len(rr)==1:
            total+=a[0,0]
        else:
            ii,jj=linear_sum_assignment(a,maximize=highest)
            total+=a[ii,jj].sum()
    return total/cost.shape[0]


class Register:
    def __init__(self):
        means,ids,self.names=load_plots(DEFAULT)
        all_blocks=blocks(means,ids,TRAITS)
        self.keys=sorted(k for k in all_blocks if k[0]<=2017)
        self.n=len(self.keys)
        panel=np.array([all_blocks[k] for k in self.keys])/(2*(len(ids)-1))
        order=np.random.default_rng(71129).permutation(self.n)
        self.match=np.argsort(order)   # held only by adjudicator
        self.right_keys=[self.keys[i] for i in order]
        self.y=panel[:,:,0]
        self.p=panel[order,:,1]
        self.pay=np.minimum(self.y[:,None,:],self.p[None,:,:]).transpose(2,0,1)
        self.paired=self.pay[:,np.arange(self.n),self.match].mean(axis=1)
        later=np.array([v for k,v in all_blocks.items() if k[0]>=2018])/(2*(len(ids)-1))
        self.later=np.min(later,axis=2).mean(axis=0)

    def groups(self, fields=(), known=()):
        indices=defaultdict(lambda:[[],[]])
        known=set(known)
        left_known={int(self.match[e]):e for e in known}
        for i,k in enumerate(self.keys):
            key=("match",i) if i in known else tuple(k[j] for j in fields)
            indices[key][0].append(i)
        for i,k in enumerate(self.right_keys):
            key=("match",left_known[i]) if i in left_known else tuple(k[j] for j in fields)
            indices[key][1].append(i)
        return [(np.array(r),np.array(c)) for r,c in indices.values()]

    def ranges(self,groups):
        # Rearrangement gives sharp bounds for a pure genotype even though one common
        # environment permutation must serve the whole catalog.
        vals=np.zeros((2,len(self.names)))
        for r,c in groups:
            yy=np.sort(self.y[r],axis=0)
            pp=np.sort(self.p[c],axis=0)
            vals[0]+=np.minimum(yy,pp[::-1]).sum(axis=0)
            vals[1]+=np.minimum(yy,pp).sum(axis=0)
        return vals/self.n

    def risk(self,i,groups,ranges):
        lo,hi=ranges
        best=(0.,i)
        for j in np.argsort(-hi):
            if hi[j]-lo[i]<=best[0]+1e-12:
                break
            if j!=i:
                regret=matched_mean(self.pay[j]-self.pay[i],groups,True)
                if regret>best[0]+1e-12:
                    best=(regret,int(j))
        return best

    def mixture(self,groups):
        g=len(self.names)
        pairs=[(int(i),int(j)) for rs,cs in groups for i in rs for j in cs]
        r,c=np.array(pairs).T
        idx=np.arange(len(pairs))
        assign=sparse.coo_matrix((np.ones(2*len(pairs)),(np.tile(idx,2),np.r_[r,c+self.n])),
                                 shape=(len(pairs),2*self.n))
        mat=sparse.hstack((-self.pay[:,r,c].T,assign),format="csr")
        equality=np.r_[np.ones(g),np.zeros(2*self.n)][None,:]
        target=np.r_[np.zeros(g),np.full(2*self.n,-1/self.n)]
        bounds=[(0,1)]*g+[(None,None)]*(2*self.n)
        for _,cs in groups:
            bounds[g+self.n+cs[0]]=(0,0)
        ans=linprog(target,A_ub=mat,b_ub=np.zeros(len(pairs)),A_eq=equality,b_eq=[1.],
                    bounds=bounds,method="highs")
        if not ans.success:
            raise ValueError(ans.message)
        w=np.maximum(ans.x[:g],0.)
        w/=w.sum()
        feasible=matched_mean(np.tensordot(w,self.pay,axes=1),groups,False)
        assert abs(feasible+ans.fun)<1e-7
        return w,feasible

    def report(self,fields):
        group=self.groups(fields)
        ranges=self.ranges(group)
        robust=int(ranges[0].argmax())
        rr=np.array([self.risk(i,group,ranges)[0] for i in range(len(self.names))])
        minimax=int(rr.argmin())
        w,floor=self.mixture(group)
        print("keys",fields,"linked groups",len(group),"avg/max pure ambiguity",
              float(np.diff(ranges,axis=0).mean()),float(np.diff(ranges,axis=0).max()))
        for label,i in (("pure maximin",robust),("minimax regret",minimax)):
            print(label,self.names[i],"old range",ranges[:,i].round(5).tolist(),"max regret",
                  round(rr[i],5),"true old/later",round(self.paired[i],5),round(self.later[i],5))
        print("mixed guaranteed/old/later",round(floor,5),round(w@self.paired,5),round(w@self.later,5),
              "holdings",[(self.names[i],round(w[i],3)) for i in np.flatnonzero(w>1e-5)])

    def acquire(self, order=None):
        known=[]
        while True:
            groups=self.groups(known=known)
            bounds=self.ranges(groups)
            i=int(bounds[0].argmax())
            risk,j=self.risk(i,groups,bounds)
            if risk<=.02+1e-12:
                return len(known),i,risk
            if order is None:
                remaining=next((r,c) for r,c in groups if len(r)>1)
                r,c=remaining
                gaps=(self.pay[j]-self.pay[i])[np.ix_(r,c)]
                chosen=int(r[np.argmax(np.ptp(gaps,axis=1))])
            else:
                chosen=int(order[len(known)])
            known.append(chosen)


def main():
    r=Register()
    mean_choice=int(np.minimum(r.y.mean(axis=0),r.p.mean(axis=0)).argmax())
    paired_choice=int(r.paired.argmax())
    print("min of means and paired old choices",[(r.names[i],r.paired[i],r.later[i])
                                                 for i in (mean_choice,paired_choice)])
    for fields in ((),(0,),(1,),(2,),(1,2),(0,1,2)):
        r.report(fields)
    num,i,risk=r.acquire()
    print("active keys to .02 certificate",num,r.names[i],risk,"later",r.later[i])
    rand=np.random.default_rng(9982)
    counts=[]; incomes=[]
    for _ in range(100):
        t,i,_=r.acquire(rand.permutation(r.n))
        counts.append(t); incomes.append(r.later[i])
    print("random key counts, min/mean/max; mean later income", min(counts),np.mean(counts),max(counts),
          np.mean(incomes))


if __name__=="__main__":
    main()
