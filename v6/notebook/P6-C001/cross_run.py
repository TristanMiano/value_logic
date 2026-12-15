"""Fresh crossover test on 5+1 messages and shorter and longer controls."""
from reports import rng,signal,np,train,FEES,prob,checking,Model
from crossover import NAMES,LINEAR,make,fit
from purchase_test import twins
import argparse,csv
from multiprocessing import Pool

def evaluate(seed,name,weights,n=512):
    model=Model(weights,name,seed)
    direct=name.startswith("direct")
    out={}
    def loss(z):
        truth=z.sum(1)
        a=prob(truth)
        gap=2*a-1 if direct else np.minimum(a,1-a)-.25
        agree=model.score(z)>0
        return np.mean(abs(gap)*(agree!=(gap>0)))
    for k in (1,2,3,5,9):
        z,truth,margin=twins(seed,k,n)
        total=z.sum(1)
        assert np.max(abs(total[:n]-total[n:,::-1]))<1.e-10
        old=model.score(z)>0
        assert np.max(abs(checking(total[:n])-checking(total[n:])))<1.e-10
        # The outside assay can supply a raw sensor message for any
        # public odds change. At no time does it inspect the accumulated
        # evidence or apply a fitted label reader to make the new choice.
        answers=[]
        before=model.summarize(z)
        for rev in (False,True):
            assay=model.offer(rev)
            goal=total+assay
            good=prob(goal)>.5 if direct else checking(goal)>.25
            assert np.all(good==(truth^rev))
            act=model.task(z,rev)
            answers.append(act)
            # Whole-state exchange with the actual later assay kept fixed.
            # For additive control intervene on its raw sensor aggregate.
            other=np.roll(before,n,axis=0)
            if name=="add":
                val=model.encode(np.roll(total,n,axis=0)+assay)
            else:
                val=model.merge(other,model.encode(np.broadcast_to(assay,(len(z),2))))
            assert np.array_equal(model.read(val)>0,np.roll(act,n))
        first,second=answers
        both=(first==truth)&(second!=truth)
        allfour=both[:n]&both[n:]
        cash=margin*(first!=truth)
        g=rng(seed,3020+k)
        bulk=g.normal(scale=1.6,size=(n*2,k,2))
        # A separate contrast preserving orientation, from another real row.
        neighbor=np.roll(first[:n],1)!=first[:n]
        other_neighbor=np.roll(first[n:],1)!=first[n:]
        terms={"ordinary":loss(bulk),"matched":loss(z),
               "acc":(first==truth).mean(),"paid":cash.mean(),"half":.5*margin.mean(),
               "fraction":1-cash.mean()/(.5*margin.mean()),
               "four":allfour.mean(),"old_equal":(old[:n]==old[n:]).mean(),
               "same":.5*(neighbor.mean()+other_neighbor.mean()),
               "opposite":(first[:n]!=first[n:]).mean(),
               "protected":(allfour&(old[:n]==old[n:])).mean()}
        out.update({j+str(k):v for j,v in terms.items()})
    return out

def run(seed):
    weights=fit(seed,width=4)
    ans=[]
    for name,net in zip(NAMES,weights):
        obs=evaluate(seed,name,net)
        ans.append(dict(seed=seed,name=name,**{k:format(v,".12g") for k,v in obs.items()}))
    print(seed,flush=True)
    return ans

def main():
    p=argparse.ArgumentParser()
    p.add_argument("output")
    p.add_argument("--first",type=int,default=133001)
    p.add_argument("--n",type=int,default=64)
    p.add_argument("--workers",type=int,default=6)
    arg=p.parse_args()
    with open(arg.output,"x",newline="") as f, Pool(arg.workers) as pool:
        w=None
        for rows in pool.imap(run,range(arg.first,arg.first+arg.n)):
            if w is None:
                w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n")
                w.writeheader()
            w.writerows(rows)
            f.flush()

if __name__=="__main__":
    main()
