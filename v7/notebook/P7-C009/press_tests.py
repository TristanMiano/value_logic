"""P7-C009. Frozen tests on later learning and paid appointment after the archive."""
from pathlib import Path
import sys
import numpy as np
from papers import cards, offers, goal, gain, REGIMES, NAMES, CELL, TIMES
from school import ALL, WIDTH
from common import grade, table


def lessons(out,keys):
    banks = []
    for width in WIDTH:
        with np.load(out/'scratch'/f'school{width}.npz') as data:
            banks.append(dict(data))
    def value(label,field='regret',layer=2,size=160,slice0=slice(0,11)):
        code = field+str(layer)+(f'_{size}' if field!='cka' else '')
        x = np.stack([a[code][:,ALL.index(label)] for a in banks]).mean(0)
        return x if field=='cka' else x[:,slice0].mean(1)
    tests = []
    def advantage(name,c1,c2,margin,**kwargs):
        tests.append((name,value(c2,**kwargs)-value(c1,**kwargs),'>',margin))
    advantage('signs','panel','sign',.002)
    advantage('pooling','panel','pool',.0008)
    advantage('first','panel','sign',.0014,layer=1)
    advantage('short','panel','pool',.0003,size=32)
    advantage('untrained','panel','born',.002)
    advantage('unfamiliar','panel','sign',.00015,slice0=slice(7,11))
    advantage('reversal','sign','panel',.00021,slice0=slice(11,None))
    advantage('engineered','hybrid','panel',.00042)
    advantage('all','panel','bits',.00071,slice0=slice(None))
    advantage('stability','panel','sign',.005,field='fixed',slice0=slice(None))
    tests.extend([('layer_one',value('panel','cka',1),'>',.9),
                  ('layer_two',value('panel','cka',2),'>',.82),
                  ('mixed',value('panel','mixed',slice0=slice(None)),'<',.032)])
    # Equivalence targets, paired signed error, two one-sided contrasts.
    x = value('loss')-value('common')
    tests.extend([('winning',x,'<',.00012),('losing',x,'>',-.00012)])
    grade(out,'press_teaching',tests,keys)


def audit(out,keys):
    rows = []
    for seed in keys:
        p = cards(seed)
        fact,deliv = offers(seed,p)
        r = .5+gain(p,goal(seed))
        rows.append(dict(index=seed,accuracy=abs(fact-r).mean(),
                         delivery=abs(deliv-np.array([.9,.1,.5])).mean(),
                         highest=abs(fact-r).max(),whole=abs(fact[:,1]-1.).max()))
    table(out,'press_odds',rows)


def market(out,keys):
    with np.load(out/'scratch/press_market.npz') as f:
        bank = dict(f)
    def v(key,t=4096,branch='choose',teacher='panel',grade='poor'):
        a = next(i for i,h in enumerate(REGIMES) if h[0]==grade)
        return bank[key][:,a,TIMES.index(t),CELL.index(branch),NAMES.index(teacher)]
    tests=[]
    def add(name,a,target,s='>'):
        tests.append((name,a,s,target))
    add('early',v('strict',0),.75)
    add('weight',v('favorite',0)-v('favorite',0,teacher='pool'),.27)
    add('use',v('strict',0,grade='rich'),.52)
    add('listen',v('d_use',0,grade='rich'),.38)
    add('office',v('j_use',0,grade='rich'),.38)
    add('choice',v('strict',256)-v('strict',256,'assigned'),.38)
    add('teach',v('strict',1024)-v('strict',1024,'paired'),.52)
    add('stay',v('strict'),.15)
    add('recoding',v('alt'),.14)
    add('random',v('strict')-v('strict',branch='explore'),.10)
    add('history',v('strict',1024)-v('strict',1024,grade='rich'),.52)
    add('leaves',v('both',grade='rich'),.05,'<')
    add('recall',v('lost',branch='recall'),.19)
    add('heard',v('strict',1024)-v('strict',1024,'both'),.50)
    add('paying',v('both',branch='paired',grade='pays'),.90)
    add('common',v('none_loss',0)-v('own_loss',0),.058)
    add('person',v('twin_loss')-v('own_loss'),.004)
    add('later',v('own_loss')-v('half_loss'),.002)
    add('earlier',v('half_loss',0)-v('own_loss',0),.012)
    add('sign_price',v('own_loss',teacher='sign')-v('own_loss'),.022)
    add('switch',v('extra',1024),.53)
    add('baseline',v('wrong',1024)+v('inert',1024),.15,'<')
    add('reversal',v('strict',256)-v('strict',256,'reverse'),.36)
    assert all(np.array_equal(x[:,:,:,CELL.index('choose')],x[:,:,:,CELL.index('yoked')])
               for x in bank.values())
    grade(out,'press_trials',tests,keys)


if __name__=='__main__':
    out,first,n=sys.argv[1:]
    keys = np.arange(int(first),int(first)+int(n))
    audit(Path(out),keys)
    lessons(Path(out),keys)
    market(Path(out),keys)
