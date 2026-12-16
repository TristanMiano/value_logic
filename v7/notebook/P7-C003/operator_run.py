"""Prespecified neural learners for the succession study. Codex (GPT-6)."""
from pathlib import Path
import sys
from appointment import Group,train

CASES={
    'body':(6751250,16,2,.05,.875,.875,.75),
    'ticket':(196052,32,2,.50,.875,.875,.75),
    'little':(37529,8,1,.05,.875,.875,.75),
    'large':(3205638,64,2,.05,.875,.875,.75),
    'frequent':(6751250,16,2,.50,.875,.875,.75),
    'unseen':(9761103,16,2,0.,.50,.875,.75),
    'mixed':(180338,16,2,.05,.875,.5,.5),
}
PAIRS=64
AGES=(0,8,32,128,512,2048)


def brain(work,name,t):
    _,w,d,*params=CASES[name]
    return Group(PAIRS*2,w,d).restore(work/f'appoint_{name}_{t}.npz')


def run(work,cases):
    for tag in cases:
        seed,w,d,esc,cover,info,access=CASES[tag]
        train(work,tag,seed,PAIRS,w,d,esc,2048,cover=cover,info=info,access=access)


if __name__=='__main__':
    run(Path(sys.argv[1]),sys.argv[2:] or list(CASES))
