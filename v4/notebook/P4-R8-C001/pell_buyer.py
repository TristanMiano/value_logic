"""A downstream buyer prices early stopping on fresh prime edits from the Pell roster."""

from functools import cache

import numpy as np

from pell_work_menus import build, panel
from positive_pell import primes
from pell_handoffs import accepts_prime


STRIKES=np.array([.25,.5,.75])
FEES=(0.,.001,.005,.01,.025,.05)


def scores(bank):
    jobs=[q for q in primes(3000) if q>521 and q%4==1]
    payouts=np.array([[accepts_prime(d,u,q) for q in jobs] for d,u in bank],dtype=int)
    return jobs,payouts


def identification_purchases(tree, future, fee):
    """Optimal stop along the offered identification tree; current job and price are known."""
    def descend(node):
        if node[0]=='field':
            count=1
            totals=future[node[1]]
            stop=np.maximum(totals[:,None]-STRIKES,0)
            return count,totals,stop,np.zeros_like(stop),stop,np.zeros_like(stop)
        m0,s0,v0,k0,g0,h0=descend(node[1])
        m1,s1,v1,k1,g1,h1=descend(node[2])
        m=m0+m1
        totals=s0+s1
        stop=np.maximum(totals[:,None]/m-STRIKES,0)
        inquire=(m0*v0+m1*v1)/m-fee
        choose=inquire>stop+1e-13
        net=np.where(choose,inquire,stop)
        count=np.where(choose,1+(m0*k0+m1*k1)/m,0)
        # The one-step purchaser reconsiders after observing its receipt.
        stop0=np.maximum(s0[:,None]/m0-STRIKES,0)
        stop1=np.maximum(s1[:,None]/m1-STRIKES,0)
        short=(m0*stop0+m1*stop1)/m-fee>stop+1e-13
        greedy=np.where(short,(m0*g0+m1*g1)/m-fee,stop)
        gcount=np.where(short,1+(m0*h0+m1*h1)/m,0)
        return m,totals,net,count,greedy,gcount
    _,_,net,count,greedy,gcount=descend(tree)
    return net,count,greedy,gcount


def flexible_two(future,columns,fee):
    """Optimize one or two binary menus for the actual job and tariff."""
    n=len(future)
    @cache
    def group(mask):
        indices=np.array([i for i in range(n) if mask>>i&1])
        return len(indices),np.maximum(future[indices].mean(axis=0)[:,None]-STRIKES,0)
    @cache
    def choose(mask,depth):
        m,stop=group(mask)
        best=stop.copy()
        count=np.zeros_like(stop)
        if depth:
            for col in columns.values():
                yes=mask&col
                no=mask^yes
                if not yes or not no:continue
                my=yes.bit_count()
                a,ka=choose(yes,depth-1)
                b,kb=choose(no,depth-1)
                income=(my*a+(m-my)*b)/m-fee
                more=income>best+1e-13
                best=np.where(more,income,best)
                count=np.where(more,1+(my*ka+(m-my)*kb)/m,count)
        return best,count
    root=(1<<n)-1
    return [choose(root,k) for k in (1,2)]


def main():
    bank,cols=panel()
    tree=build((1<<len(bank))-1,cols,True)
    jobs,future=scores(bank)
    unknown=np.maximum(future.mean(axis=0)[:,None]-STRIKES,0)
    informed=np.maximum(future[:,:,None]-STRIKES,0).mean(axis=0)
    print('independent request set, fields, prior return, informed return',len(jobs),len(bank),
          unknown.mean(),informed.mean())
    for fee in FEES:
        net,c,greedy,gc=identification_purchases(tree,future,fee)
        print(f'fee {fee:.3f}, tree net {net.mean():.7f}, menus {c.mean():.4f},'
              f' full ID net {informed.mean()-fee*(9+272/648):.7f},'
              f' one-step-then-reconsider net {greedy.mean():.7f}, menus {gc.mean():.4f}')
        assert np.all(net>=greedy-1e-11)
        if fee in (.005,.025):
            for depth,(val,count) in enumerate(flexible_two(future,cols,fee),1):
                print(' job-specific menus at most',depth,'net',round(val.mean(),7),
                      'mean count',round(count.mean(),4))
            i,j=np.unravel_index(np.argmax(net-greedy),net.shape)
            print(' largest value of looking past one step: q, strike, stop, optimal, short, uses',
                  jobs[i],STRIKES[j],*(round(v,5) for v in (unknown[i,j],net[i,j],greedy[i,j],c[i,j])))
    assert abs(identification_purchases(tree,future,0.)[0].mean()-informed.mean())<1e-12


if __name__=='__main__':
    main()
