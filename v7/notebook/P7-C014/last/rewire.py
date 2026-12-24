"""Change orientation, holding each learned network and its accuracy fixed."""
from pathlib import Path
import sys
import pandas as pd
import numpy as np

from terms import career
from ears import world, LOUD, decode
from check import cost_matrix

BASE = Path(__file__).parent/'lessons'


def verify(df):
    for district,group in df.groupby('district'):
        x,ix = world(district)
        assert np.array_equal(x[::-1],-x)
        for row in group.itertuples():
            msg = decode(row.signal)
            out = ix[row.side,512:]
            assert row.hit == np.mean(msg[out]==LOUD[out])
            reflected = 1-msg[::-1]
            assert np.mean(msg==LOUD)==np.mean(reflected==LOUD)
            assert np.mean(reflected[LOUD]) == 1-row.dark
            assert np.mean(reflected[~LOUD]) == 1-row.light
    assert (df.groupby(['width','district','teacher']).size()==2).all()


def audit(prices,channels,loss,gap):
    # Reconstruct from the physical portfolios once per distinct channel.
    for i in np.unique(channels,axis=0,return_index=True)[1]:
        joint = np.zeros((2,2))
        g = 1.
        p = channels[i].mean()
        for _ in range(64):
            joint, action = cost_matrix(prices,channels[i],joint)
            g *= (1-p)*action[0]+p*action[1]
        assert abs(gap[i]-g)<1e-10 and abs(loss[i]-joint.sum()/16)<1e-10


def analyze(df):
    x = df[['dark','light']].to_numpy()
    both = np.vstack((x,1-x[:,::-1]))
    for name,k,sign in [('down',[.2,32],1),('up',[32,.2],-1)]:
        _,g,l,*_ = career(both,np.array(k))
        audit(k,both,l,g[:,0])
        cost,other = np.split(l,2)
        gap,other_gap = np.split(g[:,0],2)
        assert np.max(abs(cost+df['value_'+name]))<1e-12
        assert np.max(abs(gap-df['gap_'+name]))<1e-12
        gain = cost-other
        direction = -sign*(x[:,1]-x[:,0])*(x.sum(1)-1)
        asymmetric = direction!=0
        assert np.all(np.sign(gain[asymmetric])==np.sign(direction[asymmetric]))
        assert np.all(np.sign(sign*(other_gap-gap)[asymmetric])==np.sign(direction[asymmetric]))
        assert np.max(abs(gain[~asymmetric]))<1e-12
        print(name,asymmetric.sum(),len(df),'smallest nonzero price difference',min(abs(gain[asymmetric])))
        d = df.copy()
        d['pay'] = gain > 2.e-5
        d['any'] = asymmetric
        d['rarer'] = direction < 0
        d['worth'] = np.maximum(0,gain-2.e-5)
        d['newgap'] = np.where(d.pay,other_gap,gap)
        d['newvalue'] = -cost+d.worth
        d['constant'] = (x[:,0]==x[:,1])
        d['proper'] = np.abs(x[:,0]-x[:,1])
        for w,schools in d.groupby('width'):
            def branch(c):
                return schools[schools.teacher==c].sort_values(['district','side'])
            h,l,base = [branch(c)['value_'+name].to_numpy() for c in
                        (['high','low','equal'] if name=='down' else ['low','high','equal'])]
            print(w, 'beat both', ((h-np.maximum(l,base))>2.e-5).reshape(-1,2).all(1).sum())
            for style,t in schools.groupby('teacher'):
                grant = t.groupby('district').pay.min()
                yield dict(market=name,width=w,method=style,informative=int((~t.constant).sum()),
                           identified=t['any'].sum(),correct_way=t.rarer.sum(),use=t.pay.sum(),
                           both=grant.sum(),net=t.worth.mean(),price=t.newvalue.mean(),
                           final=t.newgap.mean(),strength=t.proper.mean())


if __name__ == '__main__':
    df = pd.read_csv(BASE/'teachers.csv')
    verify(df)
    out = pd.DataFrame(analyze(df))
    out.to_csv(sys.argv[1],index=False,lineterminator='\n')
    print(out.to_string(index=False))
