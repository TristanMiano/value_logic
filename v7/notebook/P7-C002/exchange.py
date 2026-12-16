"""What is the value of exchanging the service name along with the file?"""
from pathlib import Path
import sys
import numpy as np
from weather import PAY
from chain import local,occupancies
from licenses import HORIZON, RATES, PAIRS
from school import save


def converted():
    # The initial band reversal is implicit. s is the virtual sign here.
    model=PAY.copy()
    for s in range(2):
        for q in (0,1):
            for y in (0,1):
                # Conditional joint distribution over band and success.
                out=np.zeros((2,2))
                for b in (0,1):
                    p=PAY[s,0,1-q,b,y]
                    for h,p0 in enumerate([1-p,p]):
                        a=1-h
                        if y:
                            out[b,a]+=p0/2
                        elif q==0:
                            out[b,a]+=p0/2*(15/17)
                            out[1-b,1-a]+=p0/2*(2/17)
                        else:
                            out[b,a]+=p0/2*(33/37)
                            out[b,0]+=p0/2*(4/37)
                assert np.allclose(out.sum(1),.5)
                model[s,0,q,:,y]=out[:,1]*2
                model[s,1,q,:,y]=out[:,0]*2
    assert np.allclose(model[:,:,:1],PAY[:,:,:1])
    assert np.allclose(model[:,:,:,:,1],PAY[:,:,:,:,1])
    assert np.allclose(model[:,0,1,:,0]-.33,(PAY[:,0,1,:,0]-.33)*33/37)
    return model


def evaluate(work,w,model,variant):
    first,method,k,u=local(work,w,model)
    n=len(first)
    flip=int(variant!='old')
    exchange=variant not in ('old','correct_rows')
    rates=np.repeat(RATES,n//2)
    col=np.arange(6)
    same=col[:,None]//3==(col[None,:]//3^flip)
    t=np.where(same,1.-rates[:,None,None],rates[:,None,None])
    perm=[1,0,2] if exchange else [0,1,2]
    m=t*np.tile(k[:,:,perm],(1,1,2))
    assert np.allclose(m.sum(2),1.)
    # Compare over a long new deployment. Start with a fair sign and a
    # missing file. The entrant can decide to buy or refuse.
    init=np.broadcast_to([0.,0.,.5,0.,0.,.5],(n,1,6))
    a=occupancies(m,init,HORIZON)/HORIZON
    for j in (0,1,2):
        assert np.allclose(m[:,:,j::3].sum(2),k[:,:,perm[j]])
    return (a*u[:,:,0]).sum(1),a


def comparisons(work,h):
    methods=dict(old=PAY,correct_rows=PAY,ideal=PAY,convert=converted(),
                 invert=1.-PAY[:,:,::-1],rename=PAY[:,:,::-1])
    values={}
    for name,model in methods.items():
        if name in ('old','correct_rows','ideal') and name!='old':
            # Use the identical local simulation at the three unchanged kernels.
            assert model is PAY
        net,weights=evaluate(work,h,model,name)
        values[name]=net
        if name=='old':
            values['asymmetry']=np.abs(weights-weights[:,[4,3,5,1,0,2]]).sum(1)/2
    values['lift']=values['convert']-values['correct_rows']
    values['residual']=values['convert']-values['old']
    values['approximation']=values['convert']-values['ideal']
    values['wins']=values['lift']>0.
    values['close']=np.abs(values['residual'])<np.abs(values['old']-values['correct_rows'])
    for i,r in enumerate(RATES+['both']):
        idx=slice(i*PAIRS*2,(i+1)*PAIRS*2) if i<2 else slice(None)
        def se(y):
            pair=y[idx].reshape(-1,PAIRS,2).mean(2)
            return np.sqrt(pair.var(axis=1,ddof=1).sum()/PAIRS)/len(pair)
        yield dict(width=h,rate=r,**{k:v[idx].mean() for k,v in values.items()},
                   se_lift=se(values['lift']),se_residual=se(values['residual']))


if __name__=="__main__":
    root,out=map(Path,sys.argv[1:])
    save(out/'exchange.csv',(row for h in (1,8) for row in comparisons(root,h)))
