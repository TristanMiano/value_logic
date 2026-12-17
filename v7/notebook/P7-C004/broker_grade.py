"""Score all paired grades including failures."""
from pathlib import Path
import sys
import numpy as np
from broker import *
from summary import interval,table,contrasts


def take(work,n,k):
    return np.load(work/'paired'/str(n)/str(k)/'broker.npz')['r']


def publish(work):
    fixed = []
    agg,details,both = [],[],[]
    for n in [8,12]:
        x = np.stack([take(work,n,k) for k in range(72,120)])
        avg = x.mean(1)
        d,p,z,prod,g,i,h,y = avg[:,-1].transpose(1,0,2)
        short = avg[:,0]
        fixed += [(str(n)+'_'+name,val,op,limit) for name,val,op,limit in [
            ('gate',g[:,0]-d[:,0],'>',.15),('common',g[:,1]-d[:,1],'>',.22),
            ('order',h[:,0]-d[:,0],'>',.15),('free',y[:,0]-h[:,0],'>',.05),
            ('two',short[:,0,0]-short[:,4,0],'>',.015),
            ('repeat',h[:,7],'>' if n==8 else '<',.70 if n==8 else .69)]]
        for j,m in enumerate(SIZES):
            for r,label in enumerate(RULES):
                values = avg[:,j,r]
                where = dict(nside=n,options=m,rule=label)
                agg.append(dict(**where,**dict(zip(COLUMNS,values.mean(0))),
                                **interval(values[:,0])))
                more = avg[:,j,r,3:5]-avg[:,j,0,3:5]
                both.append(dict(**where,first=more[:,0].mean(),second=more[:,1].mean(),
                                 wins=(more.min(-1)>0).mean(),**interval(more.min(-1))))
                for a,(b,c) in enumerate(TASKS):
                    row = x[:,a,j,r]
                    details.append(dict(**where,A=b,B=c,**dict(zip(COLUMNS,row.mean(0))),
                                        **interval(row[:,0]-x[:,a,j,0,0])))
        np.testing.assert_allclose(avg[:,0,6,0],avg[:,0,0,0],atol=1.e-7)
    table(work,'broker_rules',agg)
    table(work,'broker_tasks',details)
    table(work,'broker_users',both)
    contrasts(work,'broker',fixed,True)


if __name__=='__main__':
    publish(Path(sys.argv[1]))
