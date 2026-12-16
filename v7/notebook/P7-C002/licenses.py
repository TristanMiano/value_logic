"""Long retention under equal charges. Reverse the pressure dynamics at transfer."""
from pathlib import Path
import sys
import numpy as np
from retainer import (TRAIN,COMPARE,records,features,PAY,choose,
                      evaluate,evidence)

SEED=6622091
HORIZON=2048
PAIRS=128
RATES=[.12,.88]


def transfer(work,schools,sign,n,y,who,mu,best,hidden):
    start=TRAIN+COMPARE
    # Post-test mechanism audit. Save just the selected conditional predictor.
    params=[np.where((best>=2).reshape((len(best),)+(1,)*(a.ndim-1)),b,a)
            for a,b in zip(schools[0].params,schools[1].params)]
    np.savez(work/f'state_{hidden}.npz',*params,first=sign[start].repeat(2),choice=best)
    rows=np.arange(len(who))
    flip=[2,3,0,1,4,7,8,5,6,9]
    assert list(np.array(flip)[flip])==list(range(10))
    # Independent coin flips with complementary reversal probability.
    # Exchange price rows on the odd time steps to couple the new world.
    output=[]
    x=[schools[0].x.copy() for _ in range(2)]
    for t in range(start,len(sign)):
        rotate=int((t-start)%2==0)
        live=PAY[(sign[t]^rotate).repeat(2),who]
        num,hits=n[t],y[t]
        if rotate:
            num,hits=num[:,:,::-1],hits[:,:,::-1]
        data=[]
        for j in (0,1):
            u=x[j][:,flip] if j else x[j]
            vs,b=evidence(schools[0].read(u)[1],schools[1].read(u)[1])
            bid=b[best,rows]
            take=choose(bid)
            net,realized,nn,ss=evaluate(vs[best,rows],bid,take,live,mu,num,hits)
            x[j]=features(nn,ss,take,'full')
            data.append([net,realized,take])
        output.append(data)
    np.savez(work/f"reverse_{hidden}.npz",path=np.array(output,dtype=np.float32))


if __name__=="__main__":
    records(Path(sys.argv[1]),RATES,PAIRS,96,int(sys.argv[2]),SEED,'license',
            HORIZON,transfer)
