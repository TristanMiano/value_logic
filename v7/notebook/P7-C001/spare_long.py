"""Continue original backup learners at longer horizons. Scratch-only local restart files."""
from pathlib import Path
import sys
import numpy as np
from spare import net,path,stream,panels,save,STEPS,SEEDS
from spare_eval import behaviors,shared

LONG=(2400,3200,4000,4800,7200,9600,12000,14494,16800,19200)


def snap(work,s,j,t):
    return work/"backup"/f"weights_{s}_{j}_{t}.pt"


def track(work,s,j):
    return work/"backup"/f"history_{s}_{j}.npy"


def sample(torch,s,j,chunk):
    if chunk==0:
        a,b=stream(s,j,"raw",4)
    else:
        a,b=stream(s,j+2*chunk,"raw",4)
    return torch.tensor(a,dtype=torch.float32),torch.tensor(b,dtype=torch.float32)


def run(work,s,j,check_original=True):
    import torch
    torch.set_num_threads(1)
    grid=torch.tensor(panels("raw",4)[0],dtype=torch.float32)
    trace=[]
    for w,stop,check in ((64,33,(33,)),(4,LONG[-1],LONG)):
        torch.manual_seed(18369923*s+111*j+w)
        model=net(torch,w,12)
        opt=torch.optim.Adam(model.parameters(),lr=.003)
        for i in range(stop):
            m=i%2400
            if m==0:x,y=sample(torch,s,j,i//2400)
            loss=(model(x[m]).ravel()-y[m]).square().mean()
            opt.zero_grad()
            loss.backward()
            opt.step()
            if i+1 in check:
                with torch.no_grad():
                    pred=model(grid).ravel().numpy().copy()
                trace.append(pred)
                if check_original and i==2399:
                    np.testing.assert_array_equal(pred,np.load(path(work,s,j,"raw",4,4))[-1])
                if i+1 in (2400,19200):
                    torch.save((model.state_dict(),opt.state_dict()),snap(work,s,j,i+1))
    np.save(track(work,s,j),np.array(trace))


if __name__=="__main__":
    for s in range(*map(int,sys.argv[2:4])):
        for j in ((0,1) if s<1000 else (0,)):
            run(Path(sys.argv[1]),s,j,check_original=s<1000)
