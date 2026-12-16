"""Digit readers trained on UCI optical or pen samples. See data.md for credits."""
import hashlib
import io
from pathlib import Path
import sys
import urllib.request
from zipfile import ZipFile

import numpy as np

HASH = {
    'pen': ('e2b9eb9f0d0467e2b64a4816a3420edf2b8043447576f4b84337aba44a9f97d3',
            '8bd03229c5c5291fefe43e45465dd948d2645bf23328b9d993e0b777666b2015'),
    'opt': ('e1b683cc211604fe8fd8c4417e6a69f31380e0c61d4af22e93cc21e9257ffedd',
            '6ebb3d2fee246a4e99363262ddf8a00a3c41bee6014c373ed9d9216ba7f651b8'),
}
SITE = 'https://archive.ics.uci.edu/static/public/'
SOURCE = {'opt': '80/optical', 'pen': '81/pen+based'}


def samples(work, source):
    name = source+'digits'
    path = work/(name+'.zip')
    if not path.exists():
        url = SITE+SOURCE[source]+'+recognition+of+handwritten+digits.zip'
        with urllib.request.urlopen(url,timeout=90) as r:
            blob = r.read()
        with ZipFile(io.BytesIO(blob)) as z:
            assert z.testzip() is None
        path.write_bytes(blob)
    arrays = []
    with ZipFile(path) as z:
        for e,h in zip(('.tra','.tes'),HASH[source]):
            raw=z.read(name+e)
            assert hashlib.sha256(raw).hexdigest()==h
            a=np.loadtxt(io.BytesIO(raw),delimiter=',',dtype=np.int64)
            arrays.append((a[:,:-1]/(16. if source=='opt' else 100.), a[:,-1]))
    return arrays


def reader(x, y, width, epochs, rng, observer=None):
    # Single-hidden-layer tanh, cross entropy, Adam. No holdout tuning.
    dim=x.shape[1]
    params=[rng.normal(size=(dim,width))/np.sqrt(dim),np.zeros(width),
            rng.normal(size=(width,10))/np.sqrt(width),np.zeros(10)]
    mom=[np.zeros_like(a) for a in params]
    sq=[np.zeros_like(a) for a in params]
    it=0
    y10=np.eye(10)[y]
    for _ in range(epochs):
        order = rng.permutation(len(y))
        for start in range(0,len(y),64):
            i=order[start:start+64]
            a,b,c,d=params
            h=np.tanh(x[i]@a+b)
            p=h@c+d
            p=np.exp(p-p.max(1,keepdims=True))
            g=(p/p.sum(1,keepdims=True)-y10[i])/len(i)
            hgrad=(g@c.T)*(1-h*h)
            it+=1
            for w,m,v,grad in zip(params,mom,sq,
                      [x[i].T@hgrad,hgrad.sum(0),h.T@g,g.sum(0)]):
                m *= .9
                m += .1*grad
                v *= .999
                v += .001*grad**2
                w -= .01*(m/(1-.9**it))/(np.sqrt(v/(1-.999**it))+1.e-8)
            if observer is not None:
                observer(it,params)
    def score(test):
        a,b,c,d=params
        return np.tanh(test@a+b)@c+d
    return score


def build(work,source,width,epochs,begin,end):
    (x,y),(u,v)=samples(work,source)
    for seed in range(begin,end):
        tr,archive = np.array_split(np.random.default_rng(seed).permutation(len(y)),2)
        mean=x[tr].mean(0)
        scale=np.maximum(x[tr].std(0),.1)
        apply=reader((x[tr]-mean)/scale,y[tr],width,epochs,
                     np.random.default_rng(10000+seed))
        pred=apply((x[archive]-mean)/scale)
        # All digits of every test writer stay together in the last split.
        test=apply((u-mean)/scale)
        np.savez(work/f'read_{source}_{width}_{epochs}_{seed}.npz',
                 y=y[archive],a=pred,v=v,b=test)


if __name__=='__main__':
    build(Path(sys.argv[1]),sys.argv[2],*map(int,sys.argv[3:]))
