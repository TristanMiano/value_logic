"""Separate checks for the lottery exposure and price contrasts."""
from bridge import Job,stream
from gate import rng
import numpy as np
import csv
from pathlib import Path


def audit(s):
    # Check the labels match physical trials and both paired lotteries
    # can be written from the same four scalar quotes and lottery weight.
    job=Job(s,"count")
    size=96*128
    x,y,j,t,w=stream(job,0,size)
    p=x@job.orient
    p[size//2:]*=y@job.orient
    p=p.reshape(4,-1,4)
    prices=t.reshape(4,-1)
    v=job.factors[j[:,0]]
    for permutation in ([1,0,3,2],[2,3,0,1]):
        mixture=(1-w)*p+w*p[permutation]
        due=(v*mixture).sum(2)
        target=(1-w[:,0])*prices+w[:,0]*prices[permutation]
        assert np.max(abs(due-target))<1.e-12
    angles=rng(s,317).uniform(0,2*np.pi,(3,2048))
    vals=.9**3*np.sin(angles.sum(0))/(4*np.sqrt(6))
    return abs(vals).mean()


if __name__=="__main__":
    margins={s:audit(s) for s in range(93101,93125)}
    with Path(__file__).with_name("bridge.csv").open() as f:
        items=list(csv.DictReader(f))
    assert len(items)==432
    for item in items:
        assert abs(margins[int(item["seed"])]-float(item["margin"]))<1.e-10
        assert abs(float(item["margin"])*float(item["lost"])-float(item["loss"]))<1.e-10
        assert float(item["excursion"])>=float(item["ends"])-1.e-10
        if item["rule"]=="linear_base":
            assert float(item["breaks"])==0
    print("lottery terms, true test stakes, money, endpoint and affine path checks passed")
