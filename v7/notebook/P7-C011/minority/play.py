"""Early experiment in salary correction, using pilots only.

Current correction compares a single day's salary contrast with the lifetime
fee. A correction also carries into later days. crew.py instead uses historical
estimates of both criteria over uncertain records, before the job assignment.
"""
import numpy as np
import numba


@numba.njit
def run(key,n=192,gen=600,life=6,k=16,r=.63,err=.10,fee=.03,allow=True,sel=True,
        learn=0,mode=0,trace=False):
    np.random.seed(key)
    q=np.random.random(n)
    p=.5
    rows=np.zeros((gen*life,12))
    table=np.empty((gen,n))
    w=np.empty(n)
    base=np.empty(n)
    person=np.empty(n)
    actions=np.empty(n)
    profit=np.empty(n)
    for g in range(gen):
        table[g]=q
        price=q.copy()
        w[:]=.16
        for j in range(life):
            edits=0
            cost=0.
            for i in range(n):
                seen=np.random.binomial(k,p)/k
                # compare following q vs r
                diff=(r-seen)*(1.-2*err)
                swap=allow and (((price[i]>seen)!=(r>seen)) and abs(diff)>fee)
                base[i]=1 if price[i]>seen else 0
                if swap:
                    edits+=1
                    cost+=fee
                    price[i]=r
                    w[i]-=fee
                u=np.random.random()
                person[i]=1 if price[i]>seen else 0
                actions[i]=1-person[i] if u<err else person[i]
            old=p
            p=actions.mean()
            profit=np.where(actions>0,r*(1-p),(1-r)*p)
            w+=profit/life
            for i in range(n):
                rows[g*life+j,0]=old
                rows[g*life+j,1]=p
                rows[g*life+j,2]=profit.mean()
                rows[g*life+j,3]=edits/n
                rows[g*life+j,4]=(price<.25).mean()
                rows[g*life+j,5]=(price>.75).mean()
                rows[g*life+j,6]=(q<.25).mean()
                rows[g*life+j,7]=(q>.75).mean()
                rows[g*life+j,8]=price.mean()
                rows[g*life+j,9]=q.mean()
                rows[g*life+j,10]=price.std()
                rows[g*life+j,11]=q.std()
                break
        cum=np.cumsum(w)
        y=price if learn else q
        out=np.empty(n)
        for i in range(n):
            u=np.random.random()
            pub=np.searchsorted(cum,u*cum[-1]) if sel else i
            shift=np.random.random()
            val=np.random.random()
            d=np.random.randn()
            if shift<.02: out[i]=val
            else: out[i]=max(0,min(1,y[pub]+.04*d))
        q=out
    return rows,table
