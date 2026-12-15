"""A held-out assay for a join with closed state domain."""
from multiprocessing import Pool
import csv,argparse
from scale_fit import Device,ARMS,rng,axes,np,train_scale,twins,checking
from scipy.special import softmax

def post(x):
    return softmax(np.column_stack((np.zeros(len(x)),x)),axis=1)

def pressure(seed,k=5,n=384):
    # Same kind of terminal odds as the Gaussian bridge. One large
    # positive contrast now faces two smaller negative ones.
    g=rng(seed,18083)
    tau=g.uniform(.7,.9,n)
    w=g.uniform(.85,1.15,n)
    end=np.log(w[:,None]*np.stack((tau,1-tau),1))
    q=end[:,0]-end.mean(1)
    big=g.uniform(2.,3.,n)
    c=g.normal(size=(n,k))
    c+=((end.mean(1)-c.sum(1))/k)[:,None]
    v=np.column_stack((big+q,-big/2,-big/2,np.zeros((n,k-3))))
    z=c[...,None]+v[...,None]*np.array([1.,-1.])
    assert np.allclose(z.sum(1),end)
    return np.vstack((z,z[:,:,::-1])),np.repeat([True,False],n),np.tile(w*(2*tau-1)/(1+w),2)

def metrics(m):
    out={}
    q=rng(m.seed,16182)
    n=1536
    v=q.normal(scale=1.65,size=(n,3,2))
    for k in (1,2,3):
        state=m.history(v[:,:k])
        exact=v[:,:k].sum(1)
        price=checking(exact)-.25
        out["old"+str(k)]=np.mean(abs(price)*(m.answer(state)!=(price>0)))
        if k==2 and m.arm!="sum":
            p=post(m.internal(state))
            out["tv"]=np.abs(p-post(exact)).sum(1).mean()*.5
            out["cause"]=np.mean((p[:,1]>p[:,2])==(exact[:,0]>exact[:,1]))
    u=m.encode(v[:,0])
    b=m.encode(v[:,1])
    c=m.encode(v[:,2])
    ab=m.merge(u,b)
    left=m.answer(m.merge(ab,c))
    out["disagree"]=np.mean(left!=m.answer(m.merge(u,m.merge(b,c))))
    sh=q.normal(scale=1.45,size=(n,1))*np.ones(2)
    out["move"]=np.mean(m.answer(m.merge(ab,m.encode(sh)))!=
                        m.answer(m.merge(m.encode(v[:,0]+sh),b)))
    for tag,(z,truth,gain) in (("five",twins(m.seed,5,n=384)),("skew",pressure(m.seed))):
        state=m.history(z)
        query=m.encode(np.broadcast_to(np.log(np.array([1.75,.25])/3.),(len(z),2)))
        def choose(x):
            return m.answer(m.merge(x,query))
        prediction=choose(state)
        out[tag]=np.mean(gain*(prediction!=truth))
        out[tag+"_ok"]=np.mean(prediction==truth)
        if m.arm!="sum":
            exact=z.sum(1)
            out[tag+"_tv"]=.5*np.mean(abs(post(m.internal(state))-post(exact)).sum(1))
            # Exchange real sensor components. Both are still attainable.
            r=axes(m.seed)
            raw=state@r.T
            center=raw.mean(1,keepdims=True)
            honest=m.encode(exact)@r.T
            core=honest.mean(1,keepdims=True)
            repaired=choose((honest-core+center)@r)
            level=choose((raw-center+core)@r)
            out[tag+"_contrast"]=np.mean(gain*(repaired!=truth))
            out[tag+"_common"]=np.mean(gain*(level!=truth))
            out[tag+"_whole"]=np.mean(gain*(choose(m.encode(exact))!=truth))
    return out

def run(seed):
    rows=[]
    for tag,w in zip(ARMS,train_scale(seed)):
        scores=metrics(Device(w,tag,seed))
        assert np.isfinite(list(scores.values())).all()
        rows.append(dict(seed=seed,name=tag,**{k:format(v,".12g") for k,v in scores.items()}))
    print(seed,flush=True)
    return rows

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("output")
    p.add_argument("--start",type=int,default=216501)
    p.add_argument("--n",type=int,default=64)
    p.add_argument("--workers",type=int,default=6)
    args=p.parse_args()
    with open(args.output,"x",newline="") as f,Pool(args.workers) as pool:
        writer=None
        for rows in pool.imap(run,range(args.start,args.start+args.n)):
            if writer is None:
                writer=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n")
                writer.writeheader()
            writer.writerows(rows)
            f.flush()
