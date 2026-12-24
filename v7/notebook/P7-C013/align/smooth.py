"""P7-C013. Alternative estimate using one hypothetical error and one success.
Codex (GPT-6). Full short archive law from sums and sums of squares.
"""
from collections import defaultdict
import numpy as np
from scipy.stats import binom
from option import distribution, FEE, GAP, RENT, RHO
from estimator import decide


def rows(n=2**20):
    m, mass, err = distribution(n,4)
    votes = list(range(-m,m+1,2))
    plus = binom.pmf((m+np.array(votes))//2,m,RHO)
    for h in [0., 1/6]:
        law = {(0,0): 1.}
        rates = (1-h)*plus+h*plus[::-1]
        gain = mass*(n*GAP*(err-h)-FEE)
        for b in range(1,5):
            nxt = defaultdict(float)
            for (s,v),p in law.items():
                for k,r in zip(votes,rates):
                    nxt[s+k,v+k*k] += p*r
            law = nxt
            s,v = np.array(list(law.keys())).T
            p = np.array(list(law.values()))
            assert abs(p.sum()-1)<1e-10
            g = np.sqrt(np.clip((v/b-m)/(m*(m-1)),0,.999999))
            q = np.clip(.5+s/(2*b*m*np.maximum(g,1e-10)),0,1)
            result = []
            for quality in [q,(b*q+1)/(b+2)]:
                take,ask = decide(n,m,g,quality,FEE,RENT)
                net = take*(ask@gain-RENT)
                result.extend((take@p,net@p))
            yield h,b,result


if __name__=='__main__':
    print('Error, calendars, original renewal, net, smoothed renewal, net')
    for h,b,output in rows():
        print(round(h,6), b, *(round(k,7) for k in output))
