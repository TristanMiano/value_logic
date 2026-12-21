"""One-price school audits, including a per-stakes decision standard."""
from pathlib import Path
import sys
import numpy as np
from oneprice import ARMS,KEYS,dest,table,grade
from market import brief,newer,benefit


def load(root,tag):
    z={}
    for k in KEYS:
        with np.load(dest(root,k,tag)) as data:
            for name in data.files:
                z.setdefault(name,[]).append(data[name])
    return {k:np.stack(a).astype(float) for k,a in z.items()}


def trial(root,home,away):
    def performance(name,role=newer,where=away,metric='pay'):
        i=ARMS.index(name)
        return role(where[metric][:,-1,:,i]) if metric=='pay' else where[metric][:,:,i]
    def gap(other,**kw):
        return performance('alarm',**kw)-performance(other,**kw)
    tests=[]
    def add(t,x,m):
        assert x.shape==(64,2)
        tests.append((t,x.mean(1),'>',m))
    for r in ('repeat','outcome','light','solo'):
        add('beats_'+r,gap(r),.025)
    add('old',gap('repeat',role=brief),.003)
    add('home',gap('repeat',where=home),.025)
    add('price_preserved',gap('repeat',metric='game'),-.005)
    add('win_preserved',gap('repeat',metric='won'),-.005)
    add('contrast',gap('outcome')-gap('outcome',role=brief),.025)
    a=performance('light')-performance('solo')
    add('no_effect_lower',a,-.01)
    add('no_effect_upper',-a,-.01)
    add('coarse',performance('coarse')-performance('repeat'),.01)
    buy=[gap('repeat',role=r,where=home)>.03 for r in (brief,newer)]
    extra=buy[1].astype(float)-buy[0].astype(float)
    net=gap('repeat')-.03
    add('purchase',extra,.50)
    add('profit',net*buy[1],.01)
    add('external',net*extra,.01)
    grade(root,'code',tests,KEYS)
    rows=[]
    for i,job in enumerate(('old','new')):
        for recipient,r in zip(('old','new'),(brief,newer)):
            pay=gap('repeat',role=r)-.03
            rows.append(dict(buyer=job,job=recipient,count=buy[i].sum(),hired=buy[i].mean(),
                             right=(pay*buy[i]).mean(),ideal=np.maximum(pay,0).mean(),
                             unconditional=pay.mean(),overbuy=((pay<0)&buy[i]).mean()))
    table(root,'code_market',rows)


def evidence(root,boards):
    rows=[]
    stability=[]
    for idx,(law,data) in enumerate(zip(('test','bigger'),boards)):
        geom=(data['board']>=.75)&(data['delta']>=.75)
        passed=geom&(brief(data['pair'])>=.80)
        q=brief(data['pay'])
        distance=np.abs(q[:,:,0]-q[:,:,1])
        market=(brief(data['stakes'])<=.1)&(distance<=.05)
        for i,arm in enumerate(ARMS):
            if idx==0:
                for t,p in (('representation',passed),('stakes',market)):
                    stability.append((t+'_'+arm,p[...,i].all(1).astype(int),'>',.8,True))
            teacher={k:data[k][:,:,i].mean() for k in ('game','won','err','best')}
            for l in range(3):
                x=data['pay'][:,l,:,i]
                r={k:data[k][:,l,i].mean() for k in ('board','delta')}
                for name,score in zip(('old','new'),(brief,newer)):
                    r[name]=score(x).mean()
                    for tag in ('pair','top','stakes'):
                        r[name+'_'+tag]=score(data[tag][:,l,i]).mean()
                rows.append(dict(domain=law,arm=arm,layer=l+1,**teacher,**r,
                              alarm_error=data['alarm_rmse'].mean() if arm=='alarm' else '',
                              pair_pass=passed[:,l,i].mean(),paid_pass=market[:,l,i].mean(),
                              abs_gap=distance[:,l,i].mean()))
    table(root,'code_layers',rows)
    grade(root,'code_stability',stability,KEYS)


if __name__=='__main__':
    root=Path(sys.argv[1])
    pair=[load(root,t) for t in ('test','bigger')]
    trial(root,*pair)
    evidence(root,pair)
