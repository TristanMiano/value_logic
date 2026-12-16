"""When does a mistaken answer still preserve the order of evidence?"""
from auction import (TRIALS,ARMS,DEPTHS,setup,cases,file,ledger,P,adverse,
                     EYE,torch,np,sys,ci,boot,Path)

def train_test(net):
    seq=cases([(0,1),(1,0),(2,3),(3,2)])
    h=file(net,seq)
    s=ledger(seq).sign()
    base=(net.sweep(h)==(s>0)[:,:,None]).all(2).all(1)
    ans=[]
    for axis in [0,1]:
        for role in [0,1]:
            x=adverse(s,role,axis,max(DEPTHS))
            z=net.gru(EYE[x],h[None].contiguous())[0][:,[d-1 for d in DEPTHS]]
            reader=z.reshape(-1,16)[:,None].expand(-1,16,-1)
            r=net.answer(reader,P[None].expand(len(reader),-1))[:,:,role].reshape(len(s),len(DEPTHS),16)
            signed=(r>0).sum(2)-8
            measure=signed*s[:,role,None]+torch.tensor(DEPTHS)
            mm=(r.sigmoid().sum(2)-8)*s[:,role,None]+torch.tensor(DEPTHS)
            ans.append(torch.stack([measure,mm],-1))
    a=torch.stack(ans,1).reshape(4,8,4,4,len(DEPTHS),2)
    return a.double().numpy(),base.reshape(4,8,4).numpy()


def metrics(a,base):
    orig,b=a[0],a[1:]
    n=np.arange(8,12)[None,None,:,None,None]
    # 3,8,4 levels,4 challenges,6 depths,2 report types.
    dif=b-n[...,None]
    cal=orig[None,...]-n[...,None]
    shift=cal.mean((1,2,3),keepdims=True)
    adjusted=(b-shift).round().clip(8,11)
    match=(b-cal.mean(2,keepdims=True)).round().clip(8,11)
    closest=np.abs(b[:,:,:,None]-orig[None,:,None]).argmin(3)+8
    u,v=np.triu_indices(4,k=1)
    g=b[:,:,v]-b[:,:,u]
    score=(g>0)+.5*(g==0)
    stars=base[1:][:,:,u]&base[1:][:,:,v]
    avg=lambda x:x.mean((0,1,2,3))
    clean=(score*stars[:,:,:,None,None,None]).sum((0,1,2,3))
    count=np.full_like(clean,stars.sum()*4)
    return np.stack([avg(score),avg(dif),avg(adjusted==n[...,None]),
                     avg(match==n[...,None]),avg(closest==n[...,None]),
                     avg(np.abs(dif)),avg(np.abs(adjusted-n[...,None])),
                     clean,count],axis=-1)


@torch.no_grad()
def detail(folder):
    result={}
    for arm in ARMS:
        x=[]
        for seed in TRIALS:
            net=setup(folder,arm,seed).float()
            x.append(metrics(*train_test(net)))
        xx=np.stack(x)
        result[arm]=xx
        print(arm,'rank bias common local gallery mae mae-adjusted given-clean coverage')
        print(np.concatenate([xx[...,0,:7].mean(0),
            (xx[...,0,7].sum(0)/xx[...,0,8].sum(0))[:,None],
            (xx[...,0,8].mean(0)/(3*8*6*4))[:,None]],1).round(4))
        print('probability count, depths 4 and 8',xx.mean(0)[[0,4],1,:7].round(4))
    y=result['late']
    z=result['early']
    for j,d in enumerate(DEPTHS):
        print(d,'rank gain',ci(y[:,j,0,0]-z[:,j,0,0],digits=4),
              'rank above half',ci(y[:,j,0,0]-.5,digits=4),
              'mae improvement',ci(y[:,j,0,5]-y[:,j,0,6],digits=4))
    return result


if __name__=='__main__':
    detail(sys.argv[1])
