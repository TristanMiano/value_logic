"""Audit carried choices and the designed decisions outside the training loop."""
import numpy as np
from reports import axes
from crossover import make,NAMES
from purchase_test import twins
from cross_summary import data
import sys

def posterior(logs):
    v=np.exp(logs)
    q=np.column_stack([np.ones(len(v)),v])
    return q/q.sum(1,keepdims=True)

def inspect(path):
    runs=data(path)
    r=0
    for a,s in enumerate(range(133001,133065)):
        raw,l,correct,_,_=make(s,a%32,1,128)
        for k,key in enumerate(NAMES):
            v=(raw[0,k]*(np.arange(3)[None,:,None]<l[0,k,:,None,None])).sum(1)
            p=posterior(v@axes(s).T)
            loss0=1.-p[:,0]
            loss1=p[:,0]
            if key.startswith("direct"):
                answer=loss0>loss1
            else:
                answer=np.minimum(loss0,loss1)>.25
            assert np.array_equal(answer,correct[0,k])
            if key.endswith(("edge","center")):
                count=np.sum(answer[64:96:2]!=answer[65:96:2])
                assert count==(16 if key in ("buy_edge","direct_center") else 0)
        for k in (1,2,3,5,9):
            z,first,m=twins(s,k,512)
            post=posterior(z.sum(1))
            assert np.array_equal(first,post[:,1]>post[:,2])
            d=abs(post[:,1]-post[:,2])
            assert abs(d-m).max()<1.e-10
            for label,out in runs.items():
                def get(j):
                    return out[j+str(k)][a]
                assert get("protected")<=min(get("four"),get("old_equal"))+1.e-12
                assert get("four")<=get("acc")+1.e-12
                assert abs(get("half")-d.mean()*.5)<1.e-9
                assert abs(get("paid")-get("half")*(1.-get("fraction")))<1.e-9
                n_bad=round(len(d)*(1.-get("acc")))
                lower=np.sort(d)[:n_bad].sum()/len(d)
                upper=np.sort(d)[::-1][:n_bad].sum()/len(d)
                assert lower-1.e-9<=get("paid")<=upper+1.e-9
                r+=1
    print("All old labels in 64 full sampled batches and",r,"new-choice summaries checked.")

if __name__=="__main__":
    inspect(sys.argv[1])
