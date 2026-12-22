"""P7-C010. Paired estimates, assisted and unaided self-control."""
import sys
from pathlib import Path
import numpy as np
from base import table,grade,check_finite
from remap import ACTS,family
from cross import prices,trades,WORLDS

KEYS=np.arange(11200,11456)
ALL=WORLDS+((4,4),)
AFTER=(0,16,64,128,256,512)


def metrics(y,a,b):
    z=prices(y,a,b)
    t=trades(y,a,b)
    z.update(t)
    for u,p,v in (('','bad','other'),('alt','other','bad')):
        np.testing.assert_allclose(z[u+'wastemean'],z[p],atol=1.e-7,rtol=1.e-7)
        for h in (.5,.95):
            gain=(1-h)*.4*z[u+'use']-.1*h*z[u+'waste']
            z[u+'gain'+str(int(100*h))]=gain
    return z


def generate(out,chunk=64):
    dest=out/'scratch'
    dest.mkdir(exist_ok=True,parents=True)
    for a,b in ALL:
        for i in range(0,len(KEYS),chunk):
            keys=KEYS[i:i+chunk]
            g=family(keys,a,b,128,AFTER)
            z=[metrics(g[arm],a,b) for arm in ACTS]
            e=np.max(abs(g['stay'][0]-g['grow'][0]),axis=-1)
            data={t:np.stack([r[t] for r in z]) for t in z[0]}
            check_finite(*data.values())
            np.savez(dest/f'split{a}{b}_{i}.npz',**data,keys=keys,initial=e)
            print(a,b,i,flush=True)


def collect(out,chunk=64):
    rows=[]
    raw={}
    for a,b in ALL:
        group=[]
        for i in range(0,len(KEYS),chunk):
            with np.load(out/'scratch'/f'split{a}{b}_{i}.npz') as f:
                np.testing.assert_array_equal(f['keys'],KEYS[i:i+chunk])
                group.append({k:f[k] for k in f if k!='keys'})
        z={k:np.concatenate([r[k] for r in group],-1) for k in group[0]}
        raw[a,b]=z
        for i,arm in enumerate(ACTS):
            for j,t in enumerate(AFTER):
                rows.append(dict(a_len=a,b_len=b,lesson=arm,extra=t,
                            **{k:v[i,j].mean() for k,v in z.items() if k!='initial'}))
    table(out,'forks',rows)
    equal=[]
    measures=('bad','other','waste','use','altwaste','altuse')
    for a,b in ALL:
        z=raw[a,b]
        equal.append(dict(a_len=a,b_len=b,score_error=z['initial'].max(),
                 **{k:abs(z[k][0,0]-z[k][1,0]).max() for k in measures}))
    table(out,'initial',equal)
    return raw


def score(out):
    raw=collect(out)
    tests=[]
    rows=[]
    def ask(tag,x,c):
        tests.append((tag,x.reshape(-1,2).mean(1),'>',c))
    def get(i,k,arm,t=256):
        return raw[ALL[i]][k][ACTS.index(arm),AFTER.index(t)]
    def grow(i,k='bad',t=256):
        return get(i,k,'grow',t)-get(i,k,'stay',t)
    ask('drop',-grow(0),.10)
    ask('rise',grow(1),.09)
    ask('error1',-grow(0,'rmse'),.045)
    ask('error2',-grow(1,'rmse'),.012)
    ask('early',grow(2,t=128),.065)
    ask('late',-grow(2,t=512),.035)
    ask('cue',get(1,'bad','give_self')-get(1,'bad','sham'),.10)
    ask('two',get(1,'bad','give_self')-get(1,'bad','both'),.12)
    # Swap roles within a trained sibling and also reverse which physical
    # route was illuminated. Keep two buyers as one independent unit.
    def armval(k,s,t=256):
        k2='other' if k=='bad' else 'alt'+k
        if s=='lit':
            return (get(3,k,'give_self',t)+get(3,k2,'give_auto',t))*.5
        if s=='dark':
            return (get(3,k,'give_auto',t)+get(3,k2,'give_self',t))*.5
        return (get(3,k,s,t)+get(3,k2,s,t))*.5
    def change(k):
        return armval(k,'lit')-armval(k,'dark')
    ask('premium',change('bad'),.16)
    ask('bothbuy',change('wastepair'),.50)
    ask('gain',change('gain50'),.08)
    ask('loss',-change('gain95'),.025)
    ask('benefit',armval('gain95','both')-armval('gain95','lit'),.04)
    grade(out,'fork_tests',tests,KEYS[::2])
    for t in AFTER:
        def difference(k):
            return (armval(k,'lit',t)-armval(k,'dark',t)).mean()
        u,d=difference('use'),difference('waste')
        h=.4*u/(.4*u+.1*d) if u*d>0 else ''
        for s in ('stay','lit','dark','both','grow','sham'):
            rmse=(get(3,'rmse','give_self',t)+get(3,'rmse','give_auto',t))*.5 if s in ('lit','dark') else get(3,'rmse',s,t)
            vals={k:armval(k,s,t).mean() for k in ('bad','use','waste','wastepair','gain50','gain95')}
            rows.append(dict(extra=t,view=s,rmse=rmse.mean(),**vals,break_even=h))
    table(out,'lamps',rows)


if __name__=='__main__':
    out=Path(sys.argv[1])
    if len(sys.argv)==2:
        generate(out)
    score(out)
