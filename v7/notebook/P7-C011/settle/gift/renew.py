"""Does a cheaper operating service also create new sequences on the old menus?"""
from services import *


def offered(bank, broad=True):
    fees=np.full(18,PRICE)
    fees[[0,6]]=0.
    val=bank-fees[None,None,None,:,None]
    cols=np.arange(18) if broad else np.array([0,1,2,6,7,8])
    a=val[:,:,:,cols[cols<6],:].mean(axis=2).max(axis=2)
    b=val[:,:,:,cols,:].max(axis=3)
    heads=[]
    for i in (0,1):
        before=a[:,:,i]
        after=b[:,:,:,i]
        static=before[:,1]-FEE
        direct=before[:,0]
        x,y=after[:,0],after[:,1]
        best=np.maximum(x,y-FEE).mean(-1)-QUOTE
        gain=static-np.maximum(direct,best)
        restore=x-y-FEE
        heads.append(np.minimum(gain[:,None],restore))
    return np.stack(heads,axis=1)


def all_menus(root):
    with np.load(root/'founders'/'flex.npz') as f:
        pops=f['cov']
    with np.load(root/'catalog.npz') as f:
        val,bids=f['val'],f['bids']
    ids=np.array([(k,j,v) for k in KEYS for j in range(64) for v in (1,2)])
    base=[]
    partial=[]
    full0=[]
    for start in range(0,len(ids),1024):
        part=ids[start:start+1024]
        file=root/('services_%05d.npy'%start)
        if not file.exists():
            data=full(part,pops,False)
            np.save(file,data)
        else:
            data=np.load(file)
        check=np.stack([val[k-KEYS[0],j,2,[0,v],:,:,:] for k,j,v in part])
        assert np.max(np.abs(data[:,:,:,[0,6],:]-check)) < 1.e-8
        base.append(np.stack([eligible(decision(check[...,i],FEE,QUOTE)) for i in range(2)],axis=1))
        partial.append(offered(data,False)>EPS)
        full0.append(offered(data))
        print(start,'of',len(ids),'menus complete',flush=True)
    return pops,bids,ids,np.concatenate(base),np.concatenate(partial),np.concatenate(full0)


def main(root):
    pops,bids,ids,baseline,partial,full0=all_menus(root)
    active=full0>EPS
    is_new=active&~baseline
    print('total broad, also initial, new',active.sum(),(active&baseline).sum(),is_new.sum(),flush=True)
    index=np.flatnonzero(active.any(axis=(1,2)))
    print('rechecking',len(index),'menus',flush=True)
    score2=np.zeros_like(full0)
    if len(index):
        score2[index]=offered(full(ids[index],pops,True))
    stable=active&(score2>EPS)
    rows=[]
    for i,c,r in np.argwhere(active):
        key,j,v=ids[i]
        vals=bids[key-KEYS[0],j,[0,v]]
        a,b=vals
        u,w=np.triu_indices(4,1)
        strict=(np.abs(a[u]-a[w])>EPS)&(np.abs(b[u]-b[w])>EPS)
        rank=bool((strict&((a[u]-a[w])*(b[u]-b[w])<0)).any())
        rows.append(dict(key=key,slot=j,source=KINDS[v-1],office=SCORE[c],role=r,
                         old=int(baseline[i,c,r]),margin=full0[i,c,r],
                         repeat=score2[i,c,r],rank=int(rank)))
    report=[]
    for c in range(2):
        for v in (1,2):
            ix=ids[:,2]==v
            s=baseline[ix,c]
            p=partial[ix,c]
            q=active[ix,c]
            z=stable[ix,c]
            report.append(dict(office=SCORE[c],source=KINDS[v-1],opportunities=s.size,
                               base=s.sum(),prefix=p.sum(),stay_prefix=(p&s).sum(),broad=q.sum(),
                               stay_broad=(q&s).sum(),repeat=z.sum(),stay_repeat=(z&s).sum()))
    out=pd.DataFrame(report)
    print(out.to_string(index=False))
    out.to_csv(HERE/'tables'/'expanded.csv',index=False,lineterminator='\n')
    pd.DataFrame(rows).to_csv(HERE/'tables'/'renewed.csv',index=False,lineterminator='\n',float_format='%.10g')


if __name__=='__main__':
    main(Path(sys.argv[1]))
