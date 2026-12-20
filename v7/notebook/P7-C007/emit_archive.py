"""Export rounded test profiles, 32 predictions and 16 assignment witnesses."""
import argparse
from itertools import product
from pathlib import Path

import numpy as np
from scipy.optimize import linear_sum_assignment
from compress import train,data
from support import table


def encode(train_from,held):
    sample = data(train_from,'home')
    test = data(held,'home')
    assert not set(sample['seed']).intersection(test['seed'])
    x = test['x']
    y = test['y']
    m = train(sample['x'],sample['y'])
    z = m(x)['extended']
    # Each of the shared forecasts is accessed by a single five-bit number.
    vectors,index = np.unique(z,axis=0,return_inverse=True)
    assert len(vectors)<=32
    scale = 1_000_000
    records = [dict(code=j,**{f'v{k}':v for k,v in enumerate(np.rint(row*scale).astype(int))})
               for j,row in enumerate(vectors)]
    table(held,'messages',records)
    profiles = [dict(task=t,seed=u,code=k,**{f'y{j}':v for j,v in enumerate(np.rint(row*scale).astype(int))})
                for t,u,k,row in zip(test['task'],test['seed'],index.reshape(-1),y)]
    for signs in product((0,1),repeat=4):
        flags = np.array([0,*signs])
        values = np.where(flags>0,1-y,y)
        costs = np.zeros((len(y),len(y)))
        for a in values.T:
            costs += np.maximum(0,a[:,None]-a[None,:])**2
        _,mate = linear_sum_assignment(np.minimum(costs,costs.T),maximize=True)
        name = 'p'+''.join(map(str,flags))
        for row,j in zip(profiles,mate):
            row[name] = int(j)
    table(held,'profiles',profiles)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('dev',type=Path)
    p.add_argument('held',type=Path)
    a = p.parse_args()
    encode(a.dev,a.held)
