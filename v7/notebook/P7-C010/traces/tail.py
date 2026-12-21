"""C010. Near the end of the review period."""
from pathlib import Path
import sys
import numpy as np
from renew import solve, HORIZON, H, RATE, TARIFF, HOME, grade, table

KEYS = np.arange(163000,163256)
TRAJ = 512
NAMES = ('single','deadline','rolling','myopic')


def run(out):
    rows=[]
    groups={}
    qs=np.array([np.random.default_rng([k,43]).uniform(.56,.64) for k in KEYS])
    for n in (64,1024):
        pol,_=solve(n)
        rates = 0
        receipts = 0
        cash = 0
        for t in range(HORIZON):
            if t==0:
                a=np.ones((len(KEYS),len(NAMES),TRAJ))
                p=np.full_like(a,.5)
            else:
                j=(abs(z)*n/2).astype(int)
                a=np.stack((np.zeros_like(j[:,0]),pol[HORIZON-t,j[:,1]],
                            pol[HORIZON,j[:,2]],pol[1,j[:,3]]),1)
                p=.5+.5*qs[:,None,None]*(1-a)*np.clip(z/H,-1,1)
            z=np.stack([2*np.random.default_rng([k,n,800,t]).binomial(n,x)/n-1
                        for k,x in zip(KEYS,p)])
            if t==0:
                z[:]=z[:,[0]]
            rates=rates+a
            excess=z*z*.25
            receipts=receipts+RATE**t*excess
            cash=cash+RATE**t*(excess+TARIFF*a)
        for i,method in enumerate(NAMES):
            x=z[:,i]
            v=dict(neutral=(abs(x)<.1).mean(-1),magnitude=abs(x).mean(-1),
                   incumbent=(x>.1).mean(-1),opposite=(x<-.1).mean(-1),
                   fee05=(abs(x)>.05).mean(-1),fee25=(abs(x)>.25).mean(-1),
                   fee40=(abs(x)>.4).mean(-1),fee60=(abs(x)>.6).mean(-1),
                   final_payment=(x*x/4).mean(-1),review=rates[:,i].mean(-1),
                   discounted_fee=receipts[:,i].mean(-1),discounted_total=cash[:,i].mean(-1))
            groups[n,method]=v
            for label,mask in [('all',np.ones(len(KEYS),bool)),('lower',qs<.6),('higher',qs>=.6)]:
                rows.append(dict(n=n,method=method,sort=label,count=mask.sum(),
                                 **{k:y[mask].mean() for k,y in v.items()}))
    table(out,'tail',rows)
    def gain(method,metric='neutral'):
        return groups[1024,method][metric]-groups[64,method][metric]
    def gap(n,rival):
        return groups[n,'rolling']['neutral']-groups[n,rival]['neutral']
    tests = [
        ('deadline1024',gap(1024,'deadline'),'>',.25),
        ('deadline64',gap(64,'deadline'),'>',.10),
        ('raising_long',gain('rolling'),'>',.15),
        ('raising_short',-gain('myopic'),'>',.05),
        ('interaction',gain('rolling')-gain('myopic'),'>',.25),
        ('vs_single1024',gap(1024,'single'),'>',.55),
        ('vs_single64',gap(64,'single'),'>',.25),
        ('price_short',gain('myopic','magnitude'),'>',.03),
        ('price_long',-gain('rolling','magnitude'),'>',.05)]
    grade(out,'tail_tests',tests,KEYS)


if __name__=='__main__':
    run(Path(sys.argv[1]) if len(sys.argv)>1 else HOME)
