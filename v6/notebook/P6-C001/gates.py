"""Choose a predicate with a single offer, after both states have been joined."""
import csv
import argparse
from multiprocessing import Pool
from and_test import np, TABLE, Model, fit, NAMES, rng, state, readout

GATES=("and","or","xor")
TRUTH=np.stack([op(TABLE[:,None,:],TABLE[None,:,:])
                for op in (np.logical_and,np.logical_or,np.logical_xor)])
GAINS=np.array([-.24,0.,.24])
CODES={"middle":3**(4/3),"wide":.96/.135,"close":3**.8}
def offers(r,direct,shifts=GAINS):
    scale=np.array([r**.5 if direct else 1.,r**1.5 if direct else r**.5,r**1.5 if direct else r])
    # dimensions gate, shift, addressed field, cause
    diag=np.eye(2)[None,:,:]
    order=diag*scale[:,None,None]+.03*(1.-diag)
    return np.log(order[:,None])+shifts[None,:,None,None]

def compile_states(m,r,n):
    # identical banks across arms and across code distances
    g=rng(m.seed,61058)
    left,right=[],[]
    for side in (left,right):
        target=np.log(np.where(TABLE,1.,1./r))
        noise=g.normal(size=(n,1,1,2))
        first=target[None,:,None,:]/2+noise
        pair=np.concatenate([first,target[None,:,None,:]-first],2)
        source=state(m,pair)
        bits=readout(m,source)
        clean=target if m.key=="add" else m.encode(target)
        ret=np.log(np.where(bits,1.,1./r))
        side.extend([clean[None],source,ret if m.key=="add" else m.encode(ret)])
    return left,right

def circuit(m,u,v,r):
    # size N, 4 vectors in each of two banks. No access to new test labels.
    a=np.repeat(u[:,:,None,:],4,axis=2)
    b=np.repeat(v[:,None,:,:],4,axis=1)
    joint=a+b if m.key=="add" else m.merge(a,b)
    follow=offers(r,m.key.startswith("direct"))
    # Keep a direct path prediction for the two-question comparator.
    out=[]
    for job in follow.reshape(-1,2):
        z=np.broadcast_to(job,(*joint.shape[:-1],2))
        w=m.encode(joint+z) if m.key=="add" else m.merge(joint,m.encode(z))
        out.append(m.read(w)>0)
    bin_out=np.stack(out).reshape(3,3,2,len(u),4,4).transpose(0,1,3,4,5,2)
    return bin_out

def record(pred):
    # gate, common gain error, banks, left bits, right bits, addressed field
    ok=pred==TRUTH[:,None,None]
    stats={}
    for i,k in enumerate(GATES):
        stats[k]=ok[i].mean()
        stats[k+"_full"]=ok[i].all((0,2,3,4)).mean()
        stats[k+"_center"]=ok[i,1].mean()
    stats["fraction"]=ok.mean()
    stats["full"]=ok.all((0,1,3,4,5)).mean()
    stats["center"]=ok[:,1].all((0,2,3,4)).mean()
    two=pred[1]&~pred[0]
    stats["outside"]=(two==TRUTH[2]).mean()
    return stats

def row(seed):
    data=[]
    for name,net in zip(NAMES,fit(seed,width=4)):
        m=Model(net,name,seed)
        for tag,r in CODES.items():
            left,right=compile_states(m,r,32)
            for mode,u,v in zip(("single","joined","return"),left,right):
                if tag!="middle" and mode!="single":
                    continue
                pred=circuit(m,u,v,r)
                values=record(pred)
                data.append(dict(seed=seed,name=name,code=tag,mode=mode,
                                 **{k:format(x,".12g") for k,x in values.items()}))
    print(seed,flush=True)
    return data

if __name__=="__main__":
    q=argparse.ArgumentParser()
    q.add_argument("output")
    q.add_argument("--start",type=int,default=183501)
    q.add_argument("--n",type=int,default=64)
    q.add_argument("--workers",type=int,default=6)
    args=q.parse_args()
    with open(args.output,"x",newline="") as f,Pool(args.workers) as pool:
        writer=None
        for rows in pool.imap(row,range(args.start,args.start+args.n)):
            if writer is None:
                writer=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n")
                writer.writeheader()
            writer.writerows(rows)
            f.flush()
