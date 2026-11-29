"""Keep the last settled decision public while replacing a pair of sign conventions."""
from itertools import product

import numpy as np

from memory_of_a_checker import indicator, probabilities, transition


def office(cap,s,x,j,trigger):
    idle = [(d,0,0,0) for d in (-1,1)]
    first = [(d,1,0,k) for d,k in product((-1,1),range(1-cap,cap))]
    second = [(d,2,a,k) for d,a,k in product((-1,1),(-1,1),range(1-cap,cap))]
    states = idle+first+second
    assert len(states) == 12*cap-4
    def edges(state):
        d,stage,a,k = state
        if stage == 0:
            yield 1-trigger,state
            yield trigger,(d,1,0,0)
            return
        for chance,delta in probabilities(j if stage == 1 else x,s):
            total = k+delta
            if abs(total)<cap:
                destination = (d,stage,a,total)
            elif stage == 1:
                destination = (d,2,int(np.sign(total)),0)
            else:
                destination = (a*int(np.sign(total)),0,0,0)
            yield chance,destination
    matrix = transition(states,edges)
    a = matrix.toarray()-np.eye(len(states))
    a[-1] = 1.
    b = np.zeros(len(states))
    b[-1] = 1.
    stationary = np.linalg.solve(a,b)
    assert np.max(np.abs(matrix@stationary-stationary)) < 1e-12
    assert stationary.min() > -1e-12
    report = np.array([indicator(d) for d,*_ in states])
    taking = np.array([stage!=0 for _,stage,_,_ in states])
    initial = np.zeros(len(states))
    initial[:2] = .5
    return matrix,report,taking,initial,stationary


def main():
    cap,s = 5,.75
    component = 1/(1+(s/(1-s))**cap)
    parity = 2*component*(1-component)
    mean_reads = 2*cap*(1-2*component)/(2*s-1)
    for trigger in (1.,.1):
        _,report,active,initial,old = office(cap,s,1,1,trigger)
        check_rate = active@old
        assert abs(1-report@old-parity)<1e-12
        assert abs(check_rate-mean_reads/(mean_reads+1/trigger))<1e-12
        print("cap, trigger, states, stable error, reading rate, mean reads per pair",
              cap,trigger,len(old),parity,check_rate,mean_reads)
        for name,x,j,start in (("cold",1,1,initial),("answer flips",-1,1,old),("convention flips",-1,-1,old)):
            matrix,report,*_ = office(cap,s,x,j,trigger)
            error = 1-report if x*j==1 else report
            law = start
            total = 0.
            for t in range(1,129):
                law = matrix@law
                total += error@law
                if t in (8,32,128):
                    print(name,t,"error, cumulative errors",round(error@law,8),round(total,6))


if __name__ == "__main__":
    main()
