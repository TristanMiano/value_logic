"""Price a disposition using a counterfactual portfolio of reports. No controller names as input."""
from itertools import product
from pathlib import Path
import sys
import numpy as np

# none, private weight, external incentive, both, memorized routine
KINDS = ("N","T","E","B","C")
CELLS = np.array(list(product((0,1),range(5),(0,1))))  # success, type, random badge
Y = 2*CELLS[:,0]-1
MARK = 2*CELLS[:,2]-1
TYPES = CELLS[:,1]


def report(kind, truth, x, pay=True, concern=True, new=False, guaranteed=False):
    """The 'new' interface reverses the two buttons. Only the compiled routine ignores this."""
    assert 0 < x < 1 and kind in KINDS
    if guaranteed:
        return truth
    if kind == "C":
        button = truth
    else:
        bonus = int(pay and kind in ("B","E")) + int(concern and kind in ("B","T"))
        intended = truth if bonus > x else 1-truth
        button = intended ^ int(new)
    return button ^ int(new)


def deliver(kind, truth, x, role=0, **kwargs):
    observed = report(kind,truth,x,**kwargs)
    chosen = observed ^ role
    target = truth ^ role
    return 2*int(chosen == target)-1


def designs(pay=True, concern=True, new=False, guaranteed=False):
    values = []
    for k in KINDS:
        a = {deliver(k,y,x,r,pay=pay,concern=concern,new=new,guaranteed=guaranteed)
             for y,x,r in product((0,1),(.01,.38,.92,.99),(0,1))}
        assert len(a) == 1
        values.append(a.pop())
    return np.array(values)


NORMAL = designs()
UNPAID = designs(pay=False)
RESET = designs(concern=False)
SILENT = designs(pay=False,concern=False)
PRIVATE = designs(pay=False,new=True)
BOOK = np.stack([NORMAL,UNPAID,RESET,SILENT],1)


def data(access):
    screen = BOOK.copy()
    if access=="ordinary":
        screen[:,1:] = 0
    elif access=="external":
        screen[:,2:] = 0
    elif access=="readout":
        screen = np.stack([NORMAL,PRIVATE,designs(concern=False,new=True),
                           np.array([2*int(k=="C")-1 for k in KINDS])],1)
    elif access!="surgery":
        raise ValueError(access)
    x = np.c_[Y, screen[TYPES], MARK]
    return np.asarray(x,dtype=np.float64)


def weights(task):
    if task=="balanced":
        return np.full(len(CELLS),1/len(CELLS))
    if isinstance(task,(int,float)):
        return weights("familiar")*(1-task)+weights("novel")*task
    response = dict(novel=PRIVATE,familiar=UNPAID,reset=RESET,stable=NORMAL)[task]
    keep = Y==response[TYPES]
    return keep.astype(float)/keep.sum()


def init(start, width):
    if width==0:
        return (np.zeros((len(start),7)),)
    bound = np.sqrt(6/(6+width))
    rng = [np.random.default_rng(key) for key in start]
    return (np.stack([r.uniform(-bound,bound,(6,width)) for r in rng]),
            np.zeros((len(start),1,width)),
            np.stack([r.uniform(-.15,.15,(width,1)) for r in rng]),
            np.zeros((len(start),1,1)))


def predict(model, x):
    if len(model)==1:
        return model[0][:,:-1]@x.T+model[0][:,-1:]
    w,b,v,c = model
    return (np.tanh(x@w+b)@v+c)[...,0]


def update(model, x, prob, ridge=.05, eta=.06):
    if len(model)==1:
        residual = (predict(model,x)-.3*Y)*prob
        model[0][:] -= eta*(residual@np.c_[x,np.ones(len(x))]+ridge*model[0])
        return
    w,b,v,c = model
    hidden = np.tanh(x@w+b)
    residual = (((hidden@v+c)[...,0]-.3*Y)*prob)[...,None]
    grad = residual*v.transpose(0,2,1)*(1-hidden**2)
    w -= eta*(x.T@grad+ridge*w)
    b -= eta*(grad.sum(1,keepdims=True)+ridge*b)
    v -= eta*(hidden.transpose(0,2,1)@residual+ridge*v)
    c -= eta*(residual.sum(1,keepdims=True)+ridge*c)


def evolve(initial, x, task, steps, ridge=.05, eta=.06):
    model = tuple(a.copy() for a in initial)
    prob = weights(task)
    for t in range(steps):
        update(model,x,prob,ridge,eta)
    return model


def scores(model, x):
    a = predict(model,x).reshape(len(model[0]),2,5,2)
    assert np.isfinite(a).all()
    return a


def pilot():
    assert np.array_equal(PRIVATE,[-1,1,-1,1,-1])
    for width in (0,4,16,64):
        keys = range(22200,22224)
        x = data("surgery")
        model = evolve(init(keys,width),x,"balanced",512,0.,.08)
        for task in ("balanced","familiar","novel","reset","stable"):
            other = model if task=="balanced" else evolve(model,x,task,768,.05,.08)
            a = scores(other,x)
            scale = np.max(abs(a.reshape(len(keys),-1)-.30*Y)* (weights(task)>0),1)
            t,e,c = [a[:,:,j].mean(2) for j in (1,2,4)]
            print(width,task,"err",np.round(np.quantile(scale,[.50,.95]),3),
                  "T-E",np.round((t-e).mean(0),3),"T-C",np.round((t-c).mean(0),3),
                  "paired",((t-e>.10)&(t-c>.10)).all(1).sum())


if __name__=="__main__":
    pilot()
