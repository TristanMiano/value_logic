"""Post-outcome check. python threshold.py DEST"""
from pathlib import Path
import sys
import numpy as np

data = np.genfromtxt(Path(sys.argv[1])/'middle.csv',delimiter=',',names=True)
for wage in (.8,.2):
    subset = data[data['wage']==wage]
    assert np.all(subset['bonus'].reshape(-1,2) == np.array([0.,.4]))
    raw = subset['raw'].reshape(-1,2)
    distinct = np.unique(raw)
    threshold = (distinct[:-1]+distinct[1:])/2
    score = ((raw[:,0,None] < threshold) & (raw[:,1,None] > threshold)).sum(axis=0)
    print(wage, 'ceiling', max(score), 'inversions', np.sum(raw[:,0] >= raw[:,1]))
    print('minimum positive case, maximum null',raw[:,1].min(),raw[:,0].max())
    print('10th percentile of leverage', np.quantile(subset['h'].reshape(-1,2),.1,axis=0))
