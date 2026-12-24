"""Same histories. Effect of retaining component clipping at the last review.
Additional diagnostic, not one of the frozen tests. Codex (GPT-6).
"""
from grow import N,periods,compute,G,revise,sign,COST
import numpy as np

def repeat():
    vals=[]
    for b in range(N):
        n=512
        r=np.random.default_rng([132601,b,n])
        t=r.choice([-1.,1.],size=n)
        first=compute(periods(r,n,2*n,t))
        periods(r,n,2*n,t)
        r.random(2*n)
        second=compute(periods(r,n,n//2,t),True)
        third=compute(periods(r,n,n//2,t))
        manual=sign(first)
        edited,y=revise(manual,second)
        clip=(np.clip(third,-.5,.5)*edited).mean(axis=0)
        open_score=(third*edited).mean(axis=0)
        vals.append(np.stack([y,clip,open_score,G*(t@edited)/n]))
    a=np.array(vals)
    print('Same-window clipped, fresh clipped, fresh raw and actual')
    print(a.mean(axis=0))
    print((a>COST).sum(axis=0))
    from scipy.stats import binom
    v=256
    k=np.arange(v+1)
    m=np.arange(v*(n-1)+1)
    # Partial sums at the two clipping points, including the mass at the ends.
    pk=binom.pmf(k,v,.95)
    pm=binom.pmf(m,v*(n-1),.5)
    means=[]
    for j in k:
        lo=int(v*(n-1)/2)-j
        hi=int(v*(n+1)/2)-j
        means.append(-.5*pm[:lo].sum()+.5*pm[hi:].sum()+
                     pm[lo:hi]@((m[lo:hi]+j)/v-n/2))
    print("clipped slope and predicted review",pk@means,(pk@means)*a[:,3,1].mean()/.45)
if __name__=='__main__':repeat()
