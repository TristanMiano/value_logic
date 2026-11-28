"""Which transition rule is worth identifying when measurements are costly?"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import ceil
import numpy as np


R, W = F(4,5), F(4,5)
A = W*W/8
FEE = F(7,5)*A
N = 4


def odds_update(z, d, y):
    return (z+y*d)/(1+y*d*z)


def averaged(z, d, fun):
    return sum((1+y*d*z)*fun(odds_update(z,d,y))/2 for y in (-1,1))


def odd_weight(n,r=R):
    return sum(r**(2*k) for k in range(1,n,2))


def paid(n,z,r=R):
    return A*(sum(r**(2*k) for k in range(0,n,2))+z*z*odd_weight(n,r))


def comparison(z, n=N, r=R):
    early,late = r**(n-1),r**(n+1)
    nolearning = paid(n-1,z,r)+paid(n+1,z,r)-2*paid(n,z,r)
    current = paid(n-1,z,r)+averaged(z,early,lambda y: paid(n+1,y,r))-2*paid(n,z,r)
    future = averaged(z,early,lambda a: averaged(a,late,lambda y: paid(n,y,r)))-paid(n,z,r)
    assert nolearning == A*r**(2*n-2)*(r*r-z*z)
    return nolearning,current,future


@lru_cache(maxsize=None)
def optimal(z, horizon):
    if not horizon:
        return F(0), 0
    best = (paid(horizon,z), horizon)
    for n in range(1,horizon):
        if n % 2:
            continuation = averaged(z,R**n,lambda y: optimal(y,horizon-n)[0])
        else:
            continuation = optimal(z,horizon-n)[0]
        value = paid(n,z)-FEE+continuation
        if value>best[0]:
            best = value,n
    return best


def verify():
    checks = 0
    for r,z,n in product((F(1,3),F(2,3),R), (F(0),F(1,3),F(-3,5),F(7,8)),(2,4)):
        delta = comparison(z,n,r)[1]
        # Enumerate all transitions through both inspection intervals. Test
        # forecast surplus against the realized state, not just mean squares.
        value = F(0)
        for direction in (-1,1):
            prior = (1+direction*z)/2
            for steps in product((-1,1),repeat=2*n):
                prob = prior
                states = [1]
                for jump in steps:
                    prob *= (1+direction*r*jump)/2
                    states.append(states[-1]*jump)
                def work(first, second):
                    result, origin, bias = F(0),0,z
                    for interval in (first,second):
                        for j in range(interval):
                            pred = states[origin]*r**j*(bias if j%2 else 1)
                            result += A*(2*states[origin+j]*pred-pred*pred)
                        if interval%2:
                            bias = odds_update(bias,r**interval,states[origin+interval]*states[origin])
                        origin += interval
                    return result
                value += prob*(work(n-1,n+1)-work(n,n))
                checks += 1
        assert value==delta
    return checks


def public_replay(pool, markets=1024, cycles=4096):
    rng = np.random.default_rng(76861)
    r = float(R)
    n = N
    q = r*r
    z = np.zeros(markets)
    state = np.where(rng.random(markets)<.5,1,-1)
    costs = np.zeros(markets)
    counts = np.zeros(markets)
    def var(z,d):
        return d*d*(1-z*z)**2/(1-(z*d)**2)
    e1,e2 = r**(n-1),r**(n+1)
    for _ in range(cycles):
        gain1 = var(z,e1)
        zp, zm = odds_update(z,e1,1), odds_update(z,e1,-1)
        gain2 = (1+e1*z)/2*var(zp,e2)+(1-e1*z)/2*var(zm,e2)
        now = q**(n-1)*(q-z*z) + float(odd_weight(n+1))*gain1
        later = float(odd_weight(n))*(gain1+gain2)
        demand, first, second = rng.random((3,markets))
        owned = (1-demand)**(-.5)-1 if pool=="varying" else float(pool)
        shift = now+owned*later>0
        counts += shift
        costs += np.where(shift,float(A)*q**(n-1)*(1-q),0)
        for d,draw in ((e1,first),(e2,second)):
            y = np.where(draw < (1+state*d)/2,1,-1)
            z = np.where(shift,odds_update(z,d,y),z)
    print(f"B={pool} shifted_pairs={np.mean(counts):.3f} mean_conf={np.mean((1+abs(z))/2):.5f} "
          f"rate_right={np.mean((z*state>0)+.5*(z==0)):.5f} "
          f"ideal_schedule_opportunity_cost={np.mean(costs):.5f}")


if __name__=="__main__":
    print("enumerated transition histories",verify())
    for n in range(2,8):
        print("known interval",n,"net per date",float((paid(n,F(1))-FEE)/n))
    for z in (F(0),F(1,2),F(4,5),F(9,10),F(49,50)):
        before,now,later = comparison(z)
        k = max(0, int(-now//later+1))
        val,first = optimal(z,12)
        print(f"z={float(z):.2f} fixed={float(before):.6f} now={float(now):.6f} "
              f"future={float(later):.6f} sufficient_future={k} "
              f"optimal_first_in_12={first} optimal_12={float(val):.6f}")
    for pool in (0,4,"varying"):
        public_replay(pool)
