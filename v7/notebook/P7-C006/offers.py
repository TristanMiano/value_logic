"""Frozen exchange sequences trained on C005 only. The old teaching grid
calibrates this particular contract. New data supply no prices to the proposer.
"""
from pathlib import Path
import sys
from charges import np, norm, closed, loss, slopes
from syllabus import MAIN,B,F,R,N,START,BLOCKS,SIZES
from support import table,grade

PREVIOUS=Path(__file__).with_name('old_school.csv')
MARGINS=np.array([.007,.005,.004])
STEPS=['without_first','without_flips','without_narrow']


def prior():
    a=np.loadtxt(PREVIOUS,delimiter=',',skiprows=1)
    assert np.array_equal(a[:,1],np.tile(np.arange(26),2))
    assert np.array_equal(a[:,0],np.repeat(SIZES,26))
    return a[:,2:].reshape(2,26,3)


def schedule(a):
    r,_,moves,_=closed(a)
    reserve=loss(a,moves)
    fees=reserve-MARGINS
    assert abs(fees.sum()+MARGINS.sum()-r)<1.e-10
    d=np.column_stack((moves,-moves.sum(1)))
    path=np.vstack((np.zeros(3),d.cumsum(0)))
    start=-path.min(0)
    start+=(1.-start.sum())/3.
    portfolios=start+path
    assert abs(portfolios[0]-portfolios[-1]).max()<1.e-12
    assert portfolios.min()>=-1.e-12 and abs(portfolios.sum(1)-1).max()<1.e-12
    return d,fees,portfolios


def test(work):
    from audience import inputs,primary
    from scipy.stats import t
    terms=[]
    samples=[]
    runs=[]
    records=[]
    for n,ref in zip(SIZES,prior()):
        r=primary(inputs(work,n)).transpose(0,2,1)[:,:,MAIN]
        xunit={}
        for case,idx in [('exchange',[B,F,N]),('pivot',[R,F,N])]:
            d,fee,positions=schedule(ref[idx])
            assert (fee.min()<0)==(case=='pivot')
            x=r[:,idx]
            gain=d@x.transpose(0,2,1)
            payoff=gain-fee[:,None]
            proceed=(payoff>0).sum(2)>1
            # Smallest increment in each voter's own utility if they
            # commit through all three, net of all transfers.
            assert abs(payoff.sum(1)+fee.sum()).max()<1.e-10
            for j in range(3):
                records.append(dict(size=n,rule=case,step=j,initial_C=positions[j,0],
                    initial_L=positions[j,1],initial_M=positions[j,2],next_C=positions[j+1,0],
                    next_L=positions[j+1,1],next_M=positions[j+1,2],fee=fee[j],
                    mass=abs(d[j]).sum()*.5,support_rate=proceed[:,j].mean()))
                for who in range(3):
                    if j!=who:
                        v=payoff[:,j,who]
                        lower=v.mean()-t.isf(.025,len(v)-1)*v.std(ddof=1)/len(v)**.5
                        xunit[f'{case}_{j}_{who}']=v
                        terms.append(dict(size=n,rule=case,step=j,client=idx[who],
                               estimate=v.mean(),lower=lower,clear=int(lower>0.)))
            vote=(payoff.mean(0)>0).sum(-1)>1
            price=np.median(gain.mean(0),axis=-1)
            maxprice=closed(x.mean(0))[0]
            runs.append(dict(size=n,rule=case,total=fee.sum(),approved=int(vote.all()),
                      ownmerit=price.sum(),best=maxprice,
                      never_rebate=int((fee>0).all()),
                      single=proceed.all(1).mean(),start=proceed[:,0].mean(),
                      both=proceed[:,:2].all(1).mean()))
        samples.extend(dict(size=n,seed=START+i,**{name:z[i] for name,z in xunit.items()})
                           for i in range(len(r)))
    for tag,items in [('terms',terms),('runs',runs),('units',samples),('design',records)]:
        table(work,'offers_'+tag,items)
    print('offer tests', {r:min(t['lower'] for t in terms if t['rule']==r)
                           for r in ('exchange','pivot')})


if __name__=='__main__':
    if sys.argv[1]=='check':
        from hunt import archive
        old=archive(Path(sys.argv[2])).mean(1)[:,MAIN].transpose(0,2,1)
        assert np.max(abs(old-prior()))<1.e-12
        for s,y in zip(SIZES,old):
            for idx in ([B,F,N],[R,F,N]):
                d,fee,x=schedule(y[idx])
                print(s,idx,fee,fee.sum(),x.min())
    else:
        test(Path(sys.argv[1]))
