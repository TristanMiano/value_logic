"""Comparative use, including hard ceilings and easier calibrated alternatives."""
from ordered import train_test,torch,np,cases,setup,file,TRIALS,ARMS,ci,sys,ledger
from auction import DEPTHS


def credit(x):
    return (x>0)+.5*(x==0)


def scores(net):
    x,secure=train_test(net)
    seq=cases([(0,1),(1,0),(2,3),(3,2)])
    h=file(net,seq)
    s=ledger(seq).sign()
    original=net.sweep(h).reshape(4,8,4,-1).numpy()[1:]
    # A single signed logit at the extreme. Also permit both values,
    # as well as a factual reader trained directly on 32 records.
    signed=torch.stack([net.answer(h,7.5*s[:,c])[:,c]*s[:,c] for c in [0,1]],1)
    m=signed.reshape(4,8,4,2).numpy()[1:]
    train=h[:32].double()
    y=ledger(seq[:32])[:,0].abs().double()-9.5
    centered=train-train.mean(0)
    beta=torch.linalg.solve(centered.T@centered+.001*torch.eye(16,dtype=torch.double),centered.T@y)
    q=h[32:].double()-train.mean(0)
    aff=(q@beta).numpy().reshape(3,8,4)
    near=y[torch.cdist(q,centered).argmin(1)].numpy().reshape(3,8,4)
    u,v=np.triu_indices(4,k=1)
    def pair(a):
        return a[:,:,v]-a[:,:,u]
    same=(original[:,:,u]==original[:,:,v]).all(-1)
    honest=secure[1:][:,:,u]&secure[1:][:,:,v]
    record=[]
    for j in (0,4,5):
        n=np.arange(8,12)[None,None,:,None]
        w=x[1:,:,:,:,j,0]
        soft=x[1:,:,:,:,j,1]
        direction=credit(pair(w))
        # Across independently sampled histories, compare different strengths.
        wide=w.transpose(2,0,1,3).reshape(4,-1)
        global_score=credit(wide[v,:,None]-wide[u,None,:]).mean()
        closed=direction*honest[:,:,:,None]
        corrected=w.clip(8,11)
        record.append([direction.mean(),(1-.5*same.mean()),honest.mean(),closed.mean(),
                       global_score,credit(pair(soft)).mean(),credit(pair(m)).mean(),
                       credit(pair(m.mean(-1))).mean(),credit(pair(aff)).mean(),
                       credit(pair(near)).mean(),(corrected==n).mean(),
                       np.abs(corrected-n).mean(),direction[:,:,:,:2].mean(),
                       direction[:,:,:,2:].mean(),(direction-.5).mean()])
    return np.asarray(record)


@torch.no_grad()
def study(folder):
    for arm in ARMS:
        x=np.stack([scores(setup(folder,arm,s).float()) for s in TRIALS])
        print(arm,'rank bound covered joint cross soft head head2 fact knn clip clipAE phy com excess')
        print(x.mean(0).round(5))
        for i in range(3):
            r=x[:,i]
            print('at',DEPTHS[(0,4,5)[i]],'gap',ci(r[:,0]-r[:,1],digits=4),
                  'positive',sum(r[:,0]>r[:,1]),'over head',ci(r[:,0]-r[:,6],digits=4),
                  'within',round(r[:,3].sum()/r[:,2].sum(),5))


if __name__=='__main__':
    study(sys.argv[1])
