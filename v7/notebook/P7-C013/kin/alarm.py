"""Pressure versus biased production of dormant judgments. Codex (GPT-6)."""
import argparse
from pathlib import Path

import numpy as np

from cases import Law, RULES, MENU, W, DECK, outcomes
from evolve import reproduce, save

N, M, FIRST, NEXT, LAST = 640, 160, 256, 128, 32
SEED = 541073
START = dict(H=(7,0.,False), L=(1,.52,False), J=(4,0.,False),
             P=(4,.52,False), S=(4,0.,True))
TESTS = [('F','H',None,.80), ('F','L',None,.80), ('Y','H','L',.04), ('Y','J','S',.018),
         ('Y','Lf','Hf',.20), ('Y','Lf','Lr',.14), ('Y','Hr','Hf',.035)]


def tickets(b):
    # Of 1024 equally likely tickets, 256 reach the joint file. Each of four
    # active tables has 64 of these. Two independent octal digits per table.
    card = np.repeat(np.arange(64),16)
    joint = np.arange(256)
    flag = (joint%8 < b).astype(int) + 2*((joint//8)%8 < b)
    card[768:] = 48 + joint//64 + 4*flag
    rows = MENU[DECK[card[768:]]]
    assert (rows[:,0]==3).all()
    assert np.all(rows[:,3:5].sum(axis=0)==32*b)
    assert (rows[:,3]*rows[:,4]).sum()==4*b*b
    assert np.all(np.bincount(rows[:,1]+2*rows[:,2])==64)
    if b==4:
        assert np.all(np.bincount(card)==16)
    return card


class Variants:
    """Use the same population process, changing only the source of writer cards."""
    def __init__(self):
        self.stream = np.random.default_rng(SEED)
        self.random = self.stream.random
        self.exponential = self.stream.exponential

    def integers(self,low,high,size):
        if high==64:
            assert low==0 and size==(2,N,M)
            return self.deck[self.stream.integers(0,1024,size)]
        assert high==16
        return self.stream.integers(low,high,size)


def rates(law):
    values = outcomes(law)
    trigger = np.zeros_like(values['R'])
    for r in range(2):
        for h in range(2):
            card = MENU[RULES[r^h]]
            new = (card[:,r+1]==0) & (card[:,r+3]==1)
            assert (card[new,0]>1).all()
            trigger += new/4
    y = values['F']*trigger
    assert y.max()==.5
    np.testing.assert_array_equal(trigger,values['R']-values['paired'])
    return np.exp(8*values['net']),dict(A=values['A'], F=values['F'], Y=y,
                                         R=values['R'], new=trigger, net=values['net'])


def run(unit):
    base = unit[0]
    b,wage,split = START[base]
    rng = Variants()
    a = rng.integers(0,16,(N,M))*W**2
    stats = {}
    for label,length,k,draw in [(base,FIRST,9,b),(base+'r',NEXT,9,4)]:
        if length==NEXT and len(unit)==1:
            break
        if length==NEXT and unit[1]=='f':
            k = 1
        pressure,data = rates(Law(k,.5,split=split,bonus=wage))
        rng.deck = tickets(draw)
        stats = {key:np.zeros(N) for key in data}
        for t in range(length):
            a = reproduce(a,pressure,rng)
            if t>=length-LAST:
                for key,col in data.items():
                    stats[key] += col[a].sum(1)/(LAST*M)
    return stats


def main(folder):
    folder.mkdir(parents=True,exist_ok=True)
    sample = {label:run(label) for label in (*START,'Hr','Hf','Lr','Lf')}
    rows = [dict(arm=label,**{k:x.mean() for k,x in data.items()})
            for label,data in sample.items()]
    save(folder,'alarm.csv',rows)
    radius = np.sqrt(np.log(len(TESTS)/.05)/(2*N))
    paired = []
    bounds = []
    for key,arm,base,margin in TESTS:
        delta = sample[arm][key]-(sample[base][key] if base else 0.)
        low = delta.mean()-radius
        bounds.append(dict(test=key+'_'+arm+('-'+base if base else ''),
                           mean=delta.mean(), lower=low, margin=margin,
                           cleared=int(low>margin),SD=delta.std(ddof=1)))
        paired.append(delta)
    save(folder,'alarm_bounds.csv',bounds)
    units = np.stack(paired,axis=1)*M*LAST*4
    assert np.max(np.abs(units-np.rint(units)))<1e-8
    with (folder/'alarm_pairs.csv').open('w',encoding='utf8',newline='') as f:
        np.savetxt(f,np.rint(units).astype(int),fmt='%d',delimiter=',',comments='',
                   header=','.join(row['test'] for row in bounds))


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('out',type=Path)
    main(parser.parse_args().out)
