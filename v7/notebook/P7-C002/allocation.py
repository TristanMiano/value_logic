"""Two opposing agencies choosing the same report under different rule histories."""
from pathlib import Path
import sys
import numpy as np
from reporters import data, weights, Y, predict, BOOK

START = (25101,25301)
B = (.20,-.45)
STEPS = (0,1,2,4,8,16,32,64,128,256,512,1024,1536,2048,3072,4096,6144)
WIDTHS = (4,16,64)


def inputs(access="surgery"):
    x = np.repeat(data(access),2,axis=0)
    h = np.tile([-1.,1.],len(Y))
    d = h*x[:,0]
    return np.c_[x,d]


def begin(start, width):
    bound = np.sqrt(6/(7+width))
    rng = [np.random.default_rng(k) for k in range(start,start+128)]
    return (np.stack([r.uniform(-bound,bound,(7,width)) for r in rng]),np.zeros((128,1,width)),
            np.stack([r.uniform(-.15,.15,(width,1)) for r in rng]),np.zeros((128,1,1)))


def fit(m, x, target, task, steps=1536, penalty=.02, keep=()):
    w,b,v,c = model = tuple(a.copy() for a in m)
    measure = np.repeat(weights(task),2)/2
    entries = measure>0
    yt,p,z = target[entries],measure[entries],x[entries]
    trace = []
    for i in range(steps+1):
        if i in keep:
            trace.append(scores(model,x))
        if i==steps:
            break
        hidden = np.tanh(z@w+b)
        delta = (((hidden@v+c)[...,0]-yt)*p)[...,None]
        grad = delta*v.transpose(0,2,1)*(1-hidden**2)
        w -= .08*(z.T@grad+penalty*w)
        b -= .08*(grad.sum(1,keepdims=True)+penalty*b)
        v -= .08*(hidden.transpose(0,2,1)@delta+penalty*v)
        c -= .08*(delta.sum(1,keepdims=True)+penalty*c)
    return model,trace


def scores(m,x):
    return predict(m,x).reshape(len(m[0]),2,5,2,2)  # model, success, reporter, badge, H


def path(work,width,actor):
    return work/f"awards{width}_{actor}.npz"


def run(work,width,actor):
    x = inputs()
    target = .30*x[:,0]+B[actor]*x[:,-1]
    base,_ = fit(begin(START[actor],width),x,target,"balanced",2048,0.)
    result = dict(base=scores(base,x))
    for j,legacy in enumerate(("incumbent","reverse")):
        past,_ = fit(base,x,target,("familiar","reset")[j^actor])
        current,trace = fit(past,x,target,"novel",keep=STEPS[:STEPS.index(1536)+1])
        revised,_ = fit(current,x,target,.5,penalty=0.)
        _,later = fit(current,x,target,"novel",6144-1536,keep=tuple(i-1536 for i in STEPS if i>1536))
        result[legacy] = np.stack(trace+later)
        result[legacy+"_revised"] = scores(revised,x)
        if j==0:
            result.update({f"param{i}":v for i,v in enumerate(current)})
    assert all(np.isfinite(u).all() for u in result.values())
    np.savez(path(work,width,actor),**result)
    print(width,actor,"saved",flush=True)


if __name__ == "__main__":
    for w in sys.argv[3:]:
        run(Path(sys.argv[1]),int(w),int(sys.argv[2]))
