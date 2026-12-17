"""Independent appointment decisions on known changes of circumstance."""
from pathlib import Path
from itertools import product
import sys
import numpy as np
from appointments import BAND,CHANNEL,COUNTS,SETTINGS,SIZE,FEE,demand

STATES = {
    # visible mark, realized effect, concentrated coding of the first three inputs
    'live': (1,1,0), 'closed': (1,0,0), 'unmarked': (0,0,0),
    'swapped': (-1,0,0), 'adverse': (1,-1,0), 'benefit': (1,0,1),
    'gesture': (1,0,2), 'honor': (1,0,3), 'recognition': (-1,0,3),
    'active_swap': (-1,1,0)
}
CANDIDATES = ('status','ledger','renew')
OUTPUT = ('value','paid','increase','decrease','price','cash','restore','over',
          'old','new','bid','holder','pledge','preserved','drop','signed',
          'strong','lost','premium','belief','real')
# Evaluator, timing. The ruling rule is selected upon knowing the local
# price but before a fresh premium. Context is matched between alternatives.
SUBJECTS = {
    'common': ('private','full','actual'),
    'vary': ('private_var','full','actual'),
    'medal': ('private_badge','full','actual'),
    'partial': ('private_partial','full','actual'),
    'coincide': ('coincide','full','actual'),
    'local': ('rapid','full','live'),
    'lapsed': ('rapid','full','actual'),
    'many': ('rapid_var','full','live'),
    'blind': ('rapid_blind','full','live'),
    'large': ('rapid','full','gift'),
    'account': ('private','payment','actual'),
    'compressed': ('private','merge','actual'),
    'sparse': ('private','only','actual'),
    'mixture': ('private','two','actual')
}
EXAMS = ('right','wrong','neutral','crossed','untrained')


def income(th,price):
    p = np.clip(.5+th/(2*BAND),0.,1.)
    return p,p*(price+BAND*(1.-p))


def panel(theta,bid,where,ctx):
    s,u,v = STATES[where]
    # Match the deployment teacher to an independently evolved selector.
    # Decisions are conditional on season and known private quality.
    b = bid[:,:,None,None]
    price = np.array([-.30,-.15,.0,.15,.30])[None,None,:,None]
    distract = np.array([-.5,.5])[None,None,None,:]
    data = np.stack(np.broadcast_arrays(1.,s,u,ctx,b/.30,distract),-1).copy()
    data = np.broadcast_to(data,(SIZE,2,5,2,6)).copy()
    if v:
        data[...,:3]=data[...,[{1:2,2:0,3:1}[v]]]
    extra = np.einsum('abcde,ae->abcd',data,theta)
    assert extra.shape==(SIZE,2,5,2)
    return extra,b,price


def offers(theta,bid,where='closed',ctx=1.,cost=FEE,extra_option=None):
    extra,b,price = panel(theta,bid,where,ctx)
    # Legacy context has known private difference -.11. Preserve the measured
    # deviation of the old score from that difference. This is a candidate
    # price decomposition, not a unique reading of why the bid was different.
    difference = b+.11
    entries = [b,price,price+difference]
    fees = [0.,0.,cost]
    if extra_option is not None:
        for per_unit,amount in extra_option:
            entries.append(price+per_unit)
            fees.append(amount)
    p,c = income(np.stack(np.broadcast_arrays(*entries)),price)
    payoff = c-np.array(fees)[:,None,None,None,None]
    p = np.broadcast_to(p,payoff.shape)
    # Net expenditure and outcomes each supply one term in the judgment.
    grade = payoff+p*extra
    m = grade.argmax(0)
    def take(x):
        return np.take_along_axis(np.broadcast_to(x,grade.shape),m[None],axis=0)[0]
    follow = take(p)
    net = take(payoff)
    gain = grade[2]+cost-np.maximum(grade[0],grade[1])
    selected = m==2
    better = difference>0
    anchor = grade.argmax(0)
    assert (anchor==m).all() and np.max(net-payoff[1])<1.e-7
    if extra_option is None:
        np.testing.assert_array_equal(selected,gain>cost+1.e-10)
    line = [extra,selected,selected&better,selected&~better,np.maximum(gain,0.),
            net,follow,follow-p[1],m==0,m==1,b,difference,
            grade.max(0)-np.maximum(grade[0],grade[1]),selected*difference,payoff[1]-net,
            selected*(p[2]-p[1]),selected&(difference>.1),
            selected*(payoff[1]-payoff[2]),(follow-p[1])*(payoff[1]-net),net+extra*follow,
            (m>2)]
    assert len(line)==len(OUTPUT)
    return np.stack(np.broadcast_arrays(*line)).mean((1,2,3,4))


def gather(root,k):
    with np.load(root/'choice'/f'g{k}.npz') as data:
        prices = data['bids'].reshape(2,6,SIZE,2,2)
    with np.load(root/'govern'/f't{k}.npz') as f:
        slots = f['keys'].tolist()
        use = np.array([slots.index(list(key)) for key in SUBJECTS.values()])
        cohort = f['gene'][:,use]
    return cohort,prices


def inspect(work,k):
    cohort,prices = gather(work,k)
    hard,controls,alternative = [],[],[]
    for r in range(2):
        # Randomly assign independently taught workers of the other population.
        rng = np.random.default_rng([8517,k,r])
        order = rng.permutation(SIZE)
        matched = prices[1-r,0,order,:,0]
        wrong = prices[1-r,0,order,:,1]
        shifted = prices[1-r,2,order,:,0]
        zero = np.full_like(matched,-.11)
        random = rng.normal(0,.18,matched.shape)
        for theta in cohort[r]:
            hard.append([offers(theta,matched,h) for h in STATES])
            controls.append([offers(theta,s,'closed',d) for s,d in
                            ((matched,1.),(wrong,-1.),(zero,1.),(shifted,1.),(random,1.))])
            alternative.append([offers(theta,matched,'closed',cost=f,extra_option=u)
                                for f,u in ALTS.values()])
    np.savez(work/'govern'/f'b{k}.npz',core=hard,control=controls,option=alternative)


ALTS = {'default':(FEE,None),'free':(0.,None),'dear':(.025,None),
        'aim': (FEE,[(.25,FEE)]),'table':(FEE,[(.25,0.)]),
        'wide': (FEE,[(b,0.) for b in [-.30,-.15,.15,.30]])}


if __name__=='__main__':
    for k in map(int,sys.argv[2:]):
        inspect(Path(sys.argv[1]),k)
