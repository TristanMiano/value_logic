"""Scrub an unused reward on the birth that could activate it. Extend rival histories."""
from pathlib import Path
import sys
import numpy as np
from lagoon import (world,start,clone,Terms,play,rotation)
from harvest import assess,report,NAMES
from establish import HOLD,COLD

PAST = ['ordinary','latent','unlocked','returned']
BIRTH = ['ordinary','latent','reversed','unlocked']
BRANCHES = ('reset','sham')
BLOCKS = 8


def initial(k,key,foreign):
    h = start(k,-1)
    i = h.reader==(1 if key=='unlocked' else 2)
    if key in ('latent','unlocked'):
        h.reward[i] = foreign[i]
    elif key=='reversed':
        h.reward[i] = -foreign[i]
    else:
        assert key in ('ordinary','returned')
    return h


def history(h,w,k,erase=0,first=False):
    val = []
    for a,b in zip((0,*HOLD[:-1]),HOLD):
        p = Terms(adaptive=1,erase=erase)
        if a<900 and first:
            p = p._replace(receipt=.10)
        x = play(h,w,p,a,b)
        val.append(report(h,x,rotation(k),w))
    return np.stack(val)


def intervention(k,w,foreign):
    result = []
    for p,kind in enumerate(BRANCHES,1):
        fits = []
        for key in BIRTH:
            h = initial(k,key,foreign)
            score = history(h,w,k,p,False)
            if kind=='reset' and key=='ordinary':
                reference = clone(h)
            if kind=='reset' and key in ('latent','reversed'):
                # All realized choices are unchanged under a common random
                # replacement on leaving separate reading. An agent may carry
                # an unused score and its own unused correlation estimates.
                for field in ('reader','rate','explore','family','depth',
                              'memory','age','credit','stock','fertility'):
                    np.testing.assert_array_equal(getattr(reference,field),getattr(h,field))
                np.testing.assert_array_equal(reference.reward[h.reader!=2],h.reward[h.reader!=2])
                np.testing.assert_array_equal(fits[0][:,:11],score[:,:11])
            fits.append(score)
        result.append(fits)
    return np.stack(result)


def run(work,k):
    start_world = world(k,3600)
    outer = assess(world(k+100000,3600),'flip',k+100000,rotation(k+100000))[1]
    foreign = outer.reward@rotation(k+100000).T@rotation(k)
    result = intervention(k,start_world,foreign)
    d = work/'introduce'
    long = np.zeros((len(PAST),BLOCKS,4,len(NAMES)))
    group = [initial(k,key,foreign) for key in PAST]
    for block in range(BLOCKS):
        if block==0:
            w = start_world
        else:
            # Fresh seasonal phases and shocks only. Preserve population,
            # genealogies, wealth, stores, learning, and all current rules.
            w = world(k,3600,run=block,history=141)
        for j,(key,h) in enumerate(zip(PAST,group)):
            long[j,block] = history(h,w,k,first=(key=='returned' and block==0))
    orig = np.load(d/f'{k}.npz')['choice']
    for j,key in enumerate(PAST):
        np.testing.assert_allclose(long[j,0],orig[COLD.index(key)])
    np.savez(d/f'time{k}.npz',long=long,result=result)


if __name__=='__main__':
    for k in map(int,sys.argv[2:]):
        run(Path(sys.argv[1]),k)
