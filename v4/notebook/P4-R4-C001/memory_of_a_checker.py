"""One read per handoff: bounded registers for a stable or unexpectedly changing checker."""
from itertools import product

import numpy as np
from scipy.sparse import coo_matrix


def transition(states, next_states):
    index = {state:j for j,state in enumerate(states)}
    rows,cols,weights = [],[],[]
    for col,state in enumerate(states):
        for chance,destination in next_states(state):
            rows.append(index[destination])
            cols.append(col)
            weights.append(chance)
    matrix = coo_matrix((weights,(rows,cols)),shape=(len(states),len(states))).tocsr()
    assert np.allclose(matrix.sum(axis=0),1)
    return matrix


def probabilities(sign,s):
    return ((s,sign),(1-s,-sign))


def indicator(z):
    return (1+np.sign(z))/2


def parallel(cap,s,x,j,rule):
    states = list(product(range(-cap,cap+1), repeat=2))
    def edges(state):
        a,b = state
        coin = .5 if rule == "split" or abs(a) == abs(b) else float(abs(a)<abs(b))
        for choose, latent, prob in ((0,x,coin),(1,j,1-coin)):
            if prob == 0:
                continue
            for chance, delta in probabilities(latent,s):
                dest = list(state)
                dest[choose] = min(cap,max(-cap,dest[choose]+delta))
                yield prob*chance,tuple(dest)
    matrix = transition(states,edges)
    predict = np.array([indicator(a*b) for a,b in states])
    r = s/(1-s)
    weights = []
    for a,b in states:
        corners = int(abs(a)==cap) + int(abs(b)==cap)
        factor = 1 if rule == "split" else corners
        weights.append(factor*r**(x*a+j*b))
    stationary = np.array(weights)/sum(weights)
    assert np.abs(matrix@stationary-stationary).max() < 1e-12
    initial = np.zeros(len(states))
    initial[states.index((0,0))]=1
    return matrix, predict, initial, stationary


def staged(cap,s,x,j):
    # Stage zero learns J. In stage one, keep its sign and a tally about X.
    states = [(0,0,k) for k in range(-cap+1,cap)]
    states += [(1,d,k) for d in (-1,1) for k in range(-cap+1,cap)]
    states += [(2,d,0) for d in (-1,1)]
    assert len(states)==6*cap-1
    def edges(state):
        stage,d,k = state
        if stage == 2:
            yield 1.,state
        else:
            for chance,delta in probabilities(j if stage == 0 else x,s):
                y = k+delta
                if abs(y)<cap:
                    yield chance,(stage,d,y)
                elif stage == 0:
                    yield chance,(1,int(np.sign(y)),0)
                else:
                    yield chance,(2,int(np.sign(y))*d,0)
    matrix = transition(states,edges)
    predict = np.array([.5 if stage==0 else indicator(d*k if stage==1 else d) for stage,d,k in states])
    initial = np.zeros(len(states))
    initial[states.index((0,0,0))]=1
    e = 1/(1+(s/(1-s))**cap)
    parity_error = 2*e*(1-e)
    stationary = np.zeros(len(states))
    for d in (-1,1):
        stationary[states.index((2,d,0))] = 1-parity_error if d==x*j else parity_error
    assert np.allclose(matrix@stationary,stationary)
    return matrix,predict,initial,stationary


def run(rule,cap,s=.75):
    system = staged if rule=="staged" else lambda k,rate,x,j:parallel(k,rate,x,j,rule)
    matrix,report,initial,prior = system(cap,s,1,1)
    print("rule, cap, states, stable limiting error", rule,cap,len(initial),round(1-prior@report,8))
    for label,x,j,start in (("cold",1,1,initial),("answer flips",-1,1,prior),("convention flips",-1,-1,prior)):
        matrix,report,_,_ = system(cap,s,x,j)
        loss = 1-report if x*j==1 else report
        distribution = start
        cost = 0.
        for t in range(1,129):
            distribution = matrix@distribution
            error = loss@distribution
            cost += error
            if t in (8,32,128):
                print(label,t,"error, cumulative errors",round(error,8),round(cost,6))


if __name__ == "__main__":
    for cap in (3,5):
        for rule in ("staged","weaker","split"):
            run(rule,cap)
