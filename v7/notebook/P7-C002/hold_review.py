"""Control path without a discount and longer continuation with identical shocks."""
from pathlib import Path
import sys
from renewal import run, WORLDS

SEED=650001
SIZE=192
BLOCKS=256
BATCH=96


def cycle(work,key):
    run(work,key,SEED,SIZE,BLOCKS,BATCH)


def long(work,treat):
    path=list(WORLDS)[:7]+['withdraw']*7+['return','return']
    if not treat:
        path[5]='minus'
    # Same latent jobs and priors up to the discount, same tests thereafter.
    d=work/('sale' if treat else 'normal')
    d.mkdir(exist_ok=True)
    run(d,'greedy',SEED,SIZE,BLOCKS,BATCH,stages=path)


if __name__=='__main__':
    name=sys.argv[2]
    if name in ('sale','normal'):
        long(Path(sys.argv[1]),name=='sale')
    else:
        cycle(Path(sys.argv[1]),name)
