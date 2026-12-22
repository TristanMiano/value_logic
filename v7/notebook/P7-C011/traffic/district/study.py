"""Fixed district winners on fresh questions. See plan.md before reading outputs."""
from pathlib import Path
import sys

import numpy as np
import pandas as pd

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from ledgers import School, history, behavior, input_features, inferred, qscore
from trial import intervals


N = 1536
PATCH = School(mode='patch')
FREE = School(mode='random')
UNITS = (.7,1.4)


def frame(p,q=.5,r=.125):
    # Last field is masked in both of these offices.
    r,q,p = np.broadcast_arrays(r,q,p)
    return np.stack((r,p*q,p,p*0.),axis=-1)


def ranking(y,v):
    dy = y[...,1]-y[...,0]
    dv = v[...,1]-v[...,0]
    hit = .5*(1+np.sign(dy)*np.sign(dv))
    return hit.mean(),(np.abs(dy)*(1-hit)).mean()


def responses(w,x,endpoint=None):
    # Curves along q=.5, R=.125. The reference term is a function of p only.
    p = x[...,2]
    z = input_features(frame(p),PATCH)
    h = w[4:].reshape(-1,6)

    def units(t):
        return np.tanh(t@h[:,:4].T+h[:,4])*h[:,5]

    linear = z@w[:4]
    terms = units(z)
    hidden = terms.sum(axis=-1)
    curve = hidden+linear
    v = behavior(x,PATCH,w)
    if endpoint is None:
        return linear,terms
    slope,gain = endpoint
    ls = np.sign(slope[1]-slope[0])
    ds = gain[1]-gain[0]
    hs = np.sign(ds.sum())
    ix = np.argmax(np.abs(ds))
    # tanh input at the reference contract: b+(2.5 w_H + 4 w_p)(p-.5).
    crossings = np.abs(h[:,4])<=.25*np.abs(2.5*h[:,1]+4*h[:,2])
    inside = units(input_features(x,PATCH))
    assert np.allclose(curve,behavior(frame(p),PATCH,w))
    options = dict(base=v,skip=v-z[...,2]*w[2],
                   mid=v-curve,low=v-behavior(frame(p,r=.0625),PATCH,w),
                   hidden_up=v+(hs-1)*hidden,hidden_down=v-(hs+1)*hidden,
                   linear_up=v+(ls-1)*linear,linear_down=v-(ls+1)*linear,
                   subtract=v-terms[...,ix],delete=v-inside[...,ix])
    meta = dict(positive=float(np.diff(slope+gain.sum(axis=1))[0]>0),
                inside=float(crossings[ix]),n_cross=crossings.sum(),
                top_positive=float(ds[ix]>0),
                top_fraction=np.max(np.abs(ds))/np.abs(ds).sum())
    return options,meta


def boundaries(w):
    # Additional descriptive probes of learned thresholds, not fitted to Y.
    p = .25+.5*(np.arange(200)+.5)/200
    f = lambda q,r: behavior(frame(p,q,r),PATCH,w)
    laws = {'cash': f(.5,.15)>f(.5,.10), 'less_help': f(.3,.125)>f(.7,.125)}
    out = {}
    for lab,sign in laws.items():
        changes = np.flatnonzero(sign[1:]!=sign[:-1])
        out[lab+'_single'] = float(len(changes)==1 and sign[-1])
        out[lab+'_error'] = np.mean(sign!=(p>.5))
    return out


def recover(x,w):
    # Infer a local cash price from three binary choices per traffic share.
    r,h,p = (x[...,i] for i in range(3))
    v0 = behavior(frame(p,.30,.075),PATCH,w)
    l,u = np.zeros_like(p),np.full_like(p,.25)
    for _ in range(3):
        c = (l+u)/2
        v1 = behavior(frame(p,.70,.075+.4*c),PATCH,w)
        high = (v1-v0)*(p-.5)>0
        l,u = np.where(high,l,c),np.where(high,c,u)

    def solve(c):
        a = (2*p-1)/p
        return a*(r-c*(h/p-.5*c*a/(1-p)))

    return solve((l+u)/2),solve(.125)


def main_probes(u,w,raw):
    endpoint = responses(w,frame(np.array([.25,.75])))
    x = history(u,FREE)
    y = qscore(x,1)
    options,meta = responses(w,x,endpoint)
    options['local'],options['fixed'] = recover(x,w)
    options.update(raw=behavior(x,FREE,raw),traffic=x[...,2])
    out = dict(**meta,**boundaries(w))
    for lab,score in options.items():
        out[lab],out[lab+'_loss'] = ranking(y,score)
    out['diagnose'] = float(out['positive']==(out['base']>.65))
    z = history(u,PATCH)
    q = qscore(z,1)
    within,_ = responses(w,z,endpoint)
    for lab,score in within.items():
        out['same_'+lab] = ranking(q,score)[0]
        if lab!='delete':
            assert np.array_equal(np.sign(np.diff(score)),np.sign(np.diff(within['base'])))
    out['same_raw'] = ranking(q,behavior(z,FREE,raw))[0]
    return out


def exchange(u,gen,w,raw):
    # Outside the office all public questions are identical in both tasks.
    def posted(d,law):
        x = history(d,law)
        x[...,0] = .045+.105*d[...,2]
        x[...,3] = 0.
        return x

    def private(x,m):
        y = x.copy()
        y[...,0] /= m
        assert np.min(y[...,0])>=.03 and np.max(y[...,0])<=.22
        return y

    def values(x):
        # Analyst calculates both candidate lists given public data alone.
        return np.stack([x[...,0]-m*inferred(private(x,m)) for m in UNITS])

    def prefers_second(x,m):
        v = behavior(private(x,m),PATCH,w)
        return int(v[1]>v[0])

    menu = posted(u,FREE)
    r = gen.random(4)
    p,q1,q2,r1 = .28+.06*r[0],.29+.05*r[1],.66+.05*r[2],.065+.02*r[3]
    c = p*(1-p)*np.log(p/(1-p))/(4*(2*p-1))
    ask = frame(p,[q1,q2],[r1,r1+(q2-q1)*1.05*c])
    ordinary = posted(gen.random((1,2,5)),PATCH)[0]
    guess = values(ordinary).argmax(axis=-1)
    assert np.array_equal(values(ask).argmax(axis=-1),np.array([0,1]))
    y = values(menu)
    assert np.all(np.sign(np.diff(y,axis=-1)))
    blind = y.mean(axis=0)
    out = dict(conflict=np.mean(y[0].argmax(axis=1)!=y[1].argmax(axis=1)),
               passive_split=float(guess[0]!=guess[1]))
    for i,m in enumerate(UNITS):
        answer = prefers_second(ask,m)
        seen = prefers_second(ordinary,m)
        # A paired receipt rounded to cents identifies the unit without the network.
        native = np.round(r1/m,2)
        assert np.argmin(abs(r1/np.asarray(UNITS)-native))==i
        passive = blind if guess[0]==guess[1] else y[int(guess[1]==seen)]
        options = dict(blind=blind,passive=passive,ask=y[answer],quote=y[i],
                       internal=behavior(private(menu,m),PATCH,w),
                       mixed=behavior(private(menu,m),FREE,raw))
        rec = dict(resolved=float(answer==i))
        for lab,v in options.items():
            rec[lab],rec[lab+'_loss'] = ranking(y[i],v)
        for k,a in rec.items():
            out[k] = out.get(k,0.)+a/2
    assert abs(out['blind']-(1-out['conflict']/2.))<1.e-10
    return out


def evaluate(path):
    f = np.load(path)
    names = list(f['names'])
    assert np.array_equal(f['keys'],np.arange(53001,53385))
    assert f['stages'][-1]==768
    g = f['genome'][-1].astype(float)
    rows = []
    for i,key in enumerate(f['keys']):
        w = g[names.index('district'),i]
        raw = g[names.index('raw'),i]
        gen = np.random.default_rng([int(key),875312])
        u = gen.random((N,2,5))
        rows.append(dict(key=key,batch=i//6,**main_probes(u,w,raw),**exchange(u,gen,w,raw)))
    return pd.DataFrame(rows)


def test(b):
    d = b.hidden_up-b.hidden_down
    return intervals([
        ('diagnosis',b.diagnose,.89),
        ('hidden',d,.28),
        ('specific',d-(b.linear_up-b.linear_down),.12),
        ('unit',b.same_subtract-b.same_delete,.12),
        ('anchor',b.low-b.base,.23),
        ('point',b.low-b.mid,.16),
        ('local',b.local,.955),
        ('fixed',b.local-b.fixed,-.008),
        ('reverse',b.fixed-b.local,-.008),
        ('units',b.resolved,.97),
        ('value',b.ask-b.blind,.10),
        ('passive',b.ask-b.passive,.08),
        ('mixed',b.ask-b.mixed,.02),
        ('earnings',b.blind_loss-b.ask_loss,.001),
    ])


def save(d,folder):
    folder.mkdir(exist_ok=True,parents=True)
    b = d.drop(columns='key').groupby('batch').mean()
    checks = test(b)
    print(checks.round(6).to_string(index=False))
    for tag,frame in [('batches',b.reset_index()),('tests',checks),('means',b.mean().to_frame('mean').reset_index()),
                      ('orientation',d.groupby('positive')[['base','diagnose','low','local']].agg(['mean','size']))]:
        if tag=='orientation':
            frame.columns = ['_'.join(k) for k in frame.columns]
            frame = frame.reset_index()
        frame.to_csv(folder/(tag+'.csv'),index=False,float_format='%.10g',lineterminator='\n')


if __name__=='__main__':
    save(evaluate(Path(sys.argv[1])),Path(sys.argv[2]))
