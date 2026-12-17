from late import LEVELS, FEES, WAYS, FIELDS, load
from book import grade,table
import sys
import numpy as np


def score(work):
    keys=range(101,357)
    x=load(work,keys)
    y=x[:,:,0,:,1]
    tests=[
        ('renew2',y[:,2,0,0],'>',.8,True),
        ('gain2',y[:,2,0,4],'>',.2),
        ('renew1',y[:,1,0,0],'>',.6,True),
        ('gain1',y[:,1,0,4],'>',.08),
        ('metered',y[:,0,1,0],'>',.005),
        ('ceiling',y[:,0,1,0],'<',.06),
        ('fall',y[:,0,1,0]-y[:,1,1,0],'>',.005),
        ('bill',y[:,2,1,3],'<',.12)]
    grade(work,'waiting',tests,keys)
    rows=[]
    for b in LEVELS:
        for i,prior in enumerate(['learned','known']):
            for j,when in enumerate(WAYS):
                for k,f in enumerate(FEES):
                    z=x[:,b,i,j,k,:]
                    rows.append(dict(reserve=b,prior=prior,charge=when,rate=f*1000,
                                     **dict(zip(FIELDS,z.mean(0))),harm=(z[:,-1]<-1.e-10).mean()))
    table(work,'waiting_cases',rows)


if __name__=='__main__':
    score(sys.argv[1])
