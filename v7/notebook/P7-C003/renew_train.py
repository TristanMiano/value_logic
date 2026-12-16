"""Original and all-guarantee retraining. Codex (GPT-6), P7-C003."""
from pathlib import Path
import numpy as np
import torch
from appointment import roles,examples,physical,loss,train,Group
import sys

PAIRS=96


def load(work,tag):
    return Group(2*PAIRS,32 if tag=='newticket' else 16,2).restore(
        work/f'appoint_{tag}_{2048 if tag=="newticket" else 128}.npz')


def populate(work,method):
    if method in ('all','body'):
        learner=train(work,'newbody',9250419,PAIRS,16,2,.05,128)
        rng=np.random.default_rng([622519,51934])
        opt=torch.optim.Adam(learner.parameters(),lr=.002)
        who=roles(PAIRS)
        for j in range(1024):
            x=examples(rng,who,64,1.)
            u=physical(x,who)
            obj=loss(learner,x,u)
            opt.zero_grad(set_to_none=True)
            obj.backward()
            opt.step()
        learner.save(work/'appoint_retrain_128.npz')
    if method in ('all','facts'):
        train(work,'newticket',7112897,PAIRS,32,2,.5,2048)


if __name__=='__main__':
    populate(Path(sys.argv[1]),sys.argv[2] if sys.argv[2:] else 'all')
