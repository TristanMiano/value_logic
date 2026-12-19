"""Predeclared family on independent trained judges and paired deployments."""
from support import grade,Path
import pandas as pd
import numpy as np
import sys


def main(out,start,n):
    tests=[]
    for d in (16,48):
        keys=list(range(start,start+n))
        df=pd.concat([pd.read_csv(Path(out)/'neutral'/('%d_%d.csv'%(i,d))) for i in keys])
        def read(g='selected',k=256):
            return df[(df.method==g)&(df.k==k)].set_index('index').loc[keys].reset_index(drop=True)
        def add(tag,*args):
            tests.append((str(d)+'_'+tag,*args))
        v=read()
        base=read('base')
        add('opening',v.birth_action,'>',.99)
        add('over_public',v.gain,'>',.60)
        add('against_tuned',v.gain-read('rate').gain,'>',.25)
        add('against_shuffle',v.gain-read('permuted').gain,'>',.45)
        add('against_early',v.gain-read('one').gain,'>',.15)
        add('protected',v.keep-base.keep,'>',.035)
        add('facilitated',base.change-v.change,'>',.7)
        add('which',base.change-v.change-v.keep+base.keep,'>',.45)
        add('priced',v.pay-v.other,'>',.75)
        add('pairs',v.bought_either,'>',.38)
        add('kernel',v.blind_error-v.kernel_error,'>',.03)
        add('transport',np.abs(read('moved').gain-base.gain),'<',1e-9)
        add('sensitivity',np.asarray(v.ordering==1,int),'>',.90,True)
        add('reversal',v.backwards,'<',-.25)
        add('common',v.doubled,'<',-.25)
        add('brief',read(k=32).gain,'<',0.)
        add('rich',read(k=1024).gain,'>',.72)
        add('stronger',read(k=1024).pay-read(k=32).pay,'>',.18)
    grade(out,'plastic_tests',tests,keys)


if __name__=='__main__':main(sys.argv[1],*map(int,sys.argv[2:]))
