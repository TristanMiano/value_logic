"""How large a belief error would explain a paid vote on its own?
Post hoc sensitivity. Codex (GPT-6) · P7-C003."""
from pathlib import Path
import sys
import numpy as np
from measure import table
from two_venues import offers
from port_stats import SIGN,PRICE,SCALE
from port_train import P,N


def scenario(v,n,orient):
    m,a=offers(n)
    d=.20*SIGN[:,None]*m
    baseline=np.stack([.20*m,-.20*m])
    direction=.15*orient*a
    u=np.vstack([baseline,direction])
    rule=(u[:,:,None]-u[:,None,:]).clip(-SCALE,SCALE)
    prob=(rule+SCALE)/(2*SCALE)
    refund=((SCALE**2-rule**2)/(4*SCALE)).mean((1,2))
    # coefficient of a lesson's price is the difference in marginal
    # outcome probabilities across both possible positions
    w=(prob.mean(2)-prob.mean(1))/len(m)
    group=(SIGN<0).astype(int)
    net=w[2]-w[group]
    fixed=refund[2]-refund[group]-PRICE
    gain=lambda x:np.sum(x*net,1)+fixed
    current=gain(d)
    chair=gain(v[:,:,0])
    claims=gain(v[:,:,1])
    size=len(m)*np.sum(net**2,1)/2
    observed=2*np.var(v[:,:,1]-d,axis=1)
    assert np.max(abs(net.sum(1)))<1.e-10
    error=-current[:,None]*net/np.sum(net**2,axis=1,keepdims=True)
    assert np.max(abs(gain(d+error)))<1.e-10
    assert np.max(abs(2*np.var(error,axis=1)-current**2/size))<1.e-10
    assert np.all(current<0)
    increments=prob[2]-prob[:2]
    arbitrary=(increments**2).mean((1,2))[group]
    realized=abs(increments).mean((1,2))[group]
    assert np.all(size<=arbitrary+1.e-11) and np.all(arbitrary<=realized+1.e-11)
    # The last two alternatives relax coherence of expectations across
    # comparisons, then across different prices of the same comparison.
    return np.stack([current,chair,claims,size,observed,arbitrary,realized])


def run(work):
    rows=[]
    for j,orient in [(4,1),(13,-1),(5,1)]:
        jobs={}
        with np.load(work/'port'/f'dialect_{j}.npz') as f:
            for n in P:
                v=np.where(SIGN[:,None,None]==1,f[f'yes{n}_'],f[f'no{n}_'])
                jobs[n]=scenario(v,n,orient)
        for n in [10,13,16,19]:
            for weight in ([1.] if n==10 else [1.,0.,.5]):
                q=weight*jobs[n]+(1.-weight)*jobs[20-n]
                cost,chair,claims,quadratic,square,unstructured,bills=q
                both=lambda x:x.reshape(N,2).all(1)
                willing=chair>0.
                assent=both(willing)
                # Break-even radius in units of RMS error on ordered
                # receipt differences. A higher number is more robust.
                for tolerance in [0.,.001,.005,.01]:
                    bound=np.maximum(0.,-cost-tolerance)/np.sqrt(quadratic)
                    elementary=np.maximum(0.,-cost-tolerance)/np.sqrt(unstructured)
                    specific=np.maximum(0.,-cost-tolerance)/np.sqrt(bills)
                    hard=bound>np.sqrt(square)
                    corrected=chair-claims+cost>0
                    rows.append(dict(job=j,yes=n,weight=weight,slack=tolerance,
                             assent=assent.mean(),corrected=both(corrected).mean(),
                             retained=(assent&both(corrected)).mean(),
                             forecast=both(claims>0).mean(),
                             thresholdA=bound[::2].mean(),thresholdB=bound[1::2].mean(),
                             perA=elementary[::2].mean(),perB=elementary[1::2].mean(),
                             feeA=specific[::2].mean(),feeB=specific[1::2].mean(),
                             fee05=(assent&both(specific>.05)).mean(),
                             per05=(assent&both(elementary>.05)).mean(),
                             feeRMS=(assent&both(specific>np.sqrt(square))).mean(),
                             actualA=np.sqrt(square[::2]).mean(),actualB=np.sqrt(square[1::2]).mean(),
                             observed=(assent&both(hard)).mean(),
                             at02=(assent&both(bound>.02)).mean(),
                             at05=(assent&both(bound>.05)).mean(),
                             at10=(assent&both(bound>.10)).mean()))
    table(work,'pivotal',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
