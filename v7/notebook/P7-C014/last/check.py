"""Second computation of physical outcomes, votes and fixed-law alternatives."""
from pathlib import Path
import numpy as np
import pandas as pd
from ears import world, LOUD, decode
from terms import term, moments, D, GAIN

BASE = Path(__file__).parent


def cost_matrix(k, sens, prior):
    # Coordinates are the incoming musician, the standard judging the whole stream,
    # and the appointee. Form each physical loss directly on these coordinates.
    current, critic, appoint = np.eye(3)
    continuation = np.stack([appoint, critic])
    future = D*continuation.T @ prior @ continuation
    raw = []
    for a, fee in zip(GAIN, k):
        w = (1-a)*appoint/5
        residuals = np.stack([a*appoint+w-critic, 2*w, appoint-critic,
                              np.sqrt(fee)*(appoint-current)])
        raw.append(residuals.T @ residuals + future)
    joint = np.stack((1-sens, sens)) / 2
    total = np.zeros((2,2))
    decisions = []
    for mass in joint:
        A = np.tensordot(mass, np.stack(raw), axes=1)
        if A[2,2] == 0:
            decisions.append(1.)
            continue
        q = -(A[2,0]+A[2,1])/A[2,2]
        change = np.stack([current+q*appoint, critic],axis=1)
        total += change.T @ A @ change
        decisions.append(q)
    return total, np.array(decisions)


def verify(agent, sensors, arms):
    bits = decode(agent.signal).astype(bool)
    _,order = world(agent.district)
    mask = (bits==LOUD)[order[agent.side]]
    assert mask[:512].mean() == agent.train and mask[512:].mean() == agent.test
    assert bits[~LOUD].mean()==agent.dark and bits[LOUD].mean()==agent.light
    val = np.zeros((2,2))
    for name, k in [('cheap_low',[.2,32.]),('cheap_high',[32.,.2])]:
        row = arms.loc[name]
        sensor = np.array([agent.dark,agent.light])
        prob = np.array([1-sensor.mean(),sensor.mean()])
        val[:] = 0
        gap = 1.
        for _ in range(64):
            val,q = cost_matrix(k, sensor, val)
            gap *= prob @ q
            if np.ptp(sensor)>0:
                assert q.min()<1<q.max()
                chance = (1-q[0])/(q[1]-q[0])
                assert abs(1-q@np.array([1-chance,chance])) < 1e-12
            else:
                assert abs(prob@q-1)<1e-10
        assert abs(row.cost-val.sum()/16) < 1e-10
        assert abs(row.gap-gap) < 1e-10
        if agent.width==48:
            assert np.min(abs(q-1))/4 > .001
        if np.ptp(sensor)>0:
            sensors[(name,agent.width,agent.steps)].append(np.min(abs(q-1))/4)


def main():
    from collections import defaultdict
    sensors=defaultdict(list)
    data = pd.read_csv(BASE/'careers.csv').set_index(['district','side','mode','region']).sort_index()
    for agent in pd.read_csv(BASE/'sensors.csv').itertuples():
        mode = 'wide' if agent.width==48 else 'long' if agent.steps==4608 else 'brief'
        verify(agent,sensors,data.loc[(agent.district,1-2*agent.side,mode)])
    for group, vals in sensors.items():
        print(group,len(vals),np.min(vals),np.median(vals),np.sum(np.array(vals)>.001))
    for prices in [np.array([.2,32.]),np.array([32.,.2])]:
        future = term(moments(np.array([[0.,1.]]), prices),np.zeros(1),np.zeros(1))[:2]
        for p in [.75,.5+.5/128]:
            _,_,q = term(moments(np.array([[1-p,p]]),prices), *future)
            print('Changing ears',prices,p,q,q.mean())
    print("Passed all stored price and sensor checks.")


if __name__ == '__main__':
    main()
