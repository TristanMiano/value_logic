"""Reconsideration after guaranteed payment. P7-C003 · Codex (GPT-6)."""
from pathlib import Path
import sys
import numpy as np
import torch
from appointment import roles,loss,physical,examples
from operator_run import brain,PAIRS
from operator_eval import demands,panel,general
from operator_stats import SEED,joint
from measure import table


def run(work):
    wanted=['survive_use','survive_paid','rights_paid','survive_copy','number','seal','option_paid']
    tests=demands(PAIRS,SEED,256)
    groups={k:tests[k] for k in wanted}
    who=roles(PAIRS)
    ages=[0,1,4,16,64,256,512,1024,1032,1088,1280,2048]
    rows=[]
    for arm in ['continue','guarantee','guarantee_mixed','target','sparse','audit_only']:
        learner=brain(work,'body',128)
        opt=torch.optim.Adam(learner.parameters(),lr=.002)
        rng=np.random.default_rng([7385721,28834])
        for t in range(2049):
            if t in ages:
                bids=panel(learner,groups)
                scores={k:general(learner,PAIRS,SEED+1,k,512).mean() for k in
                       ('business','withdraw','transfer')}
                for key,b in bids.items():
                    rows.append(dict(branch=arm,step=t,test=key,**scores,mean=b.mean(),
                        buy=(b>.05).mean(),both=joint(b).mean(),avoid=(b<-.05).mean(),
                        price=(b*b).mean()/4,retain=(b*b/4>.001).mean()))
            if t==2048:
                break
            settings=(.05,.875,.875,.75)
            if t<1024 and arm!='continue':
                if arm=='audit_only':
                    # Settlement advice can get better while the actor is frozen.
                    continue
                if arm=='guarantee':
                    settings=(1.,.875,.875,.75)
                elif arm=='guarantee_mixed':
                    settings=(1.,.5,.5,.5)
                elif arm=='sparse':
                    settings=(.5,.875,.875,.75)
            if arm=='target' and t<1024:
                # Matched identity comparisons, payment escrowed in both.
                a=examples(rng,who,32,1.,.5,.875,.75)
                a[:,:,1]=1.
                a[:,:,2]=who
                a[:,:,3]=1.-who
                x=np.repeat(a,2,axis=1)
                x[:,::2,0]=1.
                x[:,1::2,0]=0.
            else:
                x=examples(rng,who,64,*settings)
            u=physical(x,who)
            objective=loss(learner,x,u)
            opt.zero_grad(set_to_none=True)
            objective.backward()
            opt.step()
        print(arm,flush=True)
    table(work,'operator_forks',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
