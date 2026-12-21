"""Conditional response versus a claim of individual price transmission. P7-C009."""
from pathlib import Path
import sys
import numpy as np
from common import grade
from classmates import ORDER


def compare(out,first,n):
    with np.load(out/'scratch/classmates.npz') as file:
        cols=file['a']
    def inc(key,t=-1,k=0):
        return cols[:,k,ORDER.index(key),t]-cols[:,k,0,t]
    tests=[]
    def lower(key,delta,a):
        tests.append((key,delta,'>',a))
    def tie(key,delta,a):
        lower(key+'_left',delta,-a)
        lower(key+'_right',-delta,-a)
    lower('personal',inc('other'),.006)
    lower('school',inc('school'),.006)
    lower('switch',inc('school')-inc('school',0),.005)
    tie('history',inc('history'),.0025)
    tie('report',inc('fact'),.0006)
    tie('residual',inc('other')-inc('school'),.0025)
    lower('mean',-inc('class'),.004)
    lower('others_only',-inc('outside'),.001)
    lower('over_average',inc('average')-inc('class'),.001)
    lower('fixed',inc('school',k=3),.055)
    lower('own_mandate',inc('school',k=2),.055)
    grade(out,'class_tests',tests,np.arange(first,first+n))


if __name__=='__main__':
    compare(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
