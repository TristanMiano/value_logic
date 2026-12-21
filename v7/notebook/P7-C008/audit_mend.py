"""Reconstruct one batch from individual hires without moment compression."""
from itertools import product
import numpy as np
from crossing import TREATMENTS, design, play, cost

def audit():
    total = 0
    for j in range(24):
        key = 3900+j
        rng = np.random.RandomState(key)
        r,D,M = .5+j/100,.34,.67
        env = np.array([r,D,M,.1,.2])
        test = design(TREATMENTS)
        after = play(env,key,test,np.array([0,1],int))
        contracts = []
        for job in range(40):
            v = 1 if rng.rand()<.5 else -1
            i = v * (1 if rng.rand()<(1+r)/2 else -1)
            s = v * (1 if rng.rand()<(1+r)/2 else -1)
            shock = .14*rng.randn()
            contracts.append((s,v,i,shock))
        for i,(history,k,B,model,sp,sd) in enumerate(TREATMENTS):
            if model not in ("box","learn"):
                continue
            p,d,m = after[i,0]
            forecast = np.array([p,d,m])
            goal = 0 if history=="withdraw" else D
            def estimate(z):
                x,y,w = z
                return sum(((x*w - s*v*(M+goal*c+e)) if t<k else
                             (w+x*y*v-(M+goal*c+e)))**2/80
                           for t,(s,v,c,e) in enumerate(contracts))
            grad = np.array([(estimate(forecast+t)-estimate(forecast-t))/2.e-6
                             for t in 1.e-6*np.eye(3)])
            rate = .35*np.array([sp/max(sp,sd),sd/max(sp,sd),model=="learn"])
            upper = np.array([1,B,1])
            assert np.max(abs((forecast-rate*grad).clip(-upper,upper)-after[i,1])) < 3.e-9
            # Compare exact fee integrals over all signal words.
            expected = 0.
            for s,v,h in product([-1,1], repeat=3):
                probability = (1+r*s*v)*(1+r*v*h)/8
                for freq,price,opt,sign in ((k,p*m,r*M,s*v),(40-k,m+p*d*v,M+r*goal*v,1)):
                    # Integral of (indicator for optimal buy minus actual)
                    # times realized surplus, using the antiderivative directly.
                    expected += freq/40*probability*(opt-price)*(sign*(M+goal*h)-(opt+price)/2)/4
            assert abs(expected-cost(p,d,m,r,goal,M,k)) < 1.e-12
            total += 1
    print(total, "updates and surplus integrals agree")

if __name__ == "__main__":
    audit()
