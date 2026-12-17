"""Test funding, authority and alternatives in independent markets."""
import sys
from pathlib import Path
import numpy as np
from archives import OFFERS,KINDS,USES
from treaty import read,skill,apply,experiment,MARKETS,SCALES,POLICY,METRICS,HIST
from summary import interval,contrasts,table


def publish(work):
    keys = list(range(100,356))
    source = read(work,keys)
    copied = source[:,0].copy()
    for i,k in enumerate(keys):
        with np.load(work/'archives'/f'a{k}.npz') as f:
            copied[i,1] = f['again']
    books = []
    code = {}
    def register(kind,market,level,scene,out):
        assert out.shape==(len(keys),5,len(POLICY),len(METRICS))
        code[kind,market,level,scene] = out
        for p,qty in enumerate(SCALES):
            for r,rule in enumerate(POLICY):
                y = out[:,p,r]
                row = dict(kind=kind,market=market,level=level,use=scene,multiplier=qty,rule=rule)
                books.append(dict(**row,**dict(zip(METRICS,y.mean(0))),
                               **interval(y[:,6]-out[:,p,0,6])))
    for kind in KINDS:
        for market in MARKETS:
            for scale in HIST:
                if scale!=128 and (kind!='opposite' or market not in ('sealed','all')):
                    continue
                for service in USES:
                    if kind!='opposite' and service!='own':
                        continue
                    register(kind,market,scale,service,experiment(source,kind,market,scale,service))
    for market in ('sealed','all','balanced'):
        register('repeated',market,128,'own',apply(copied,market,128,3))
        for recal in ('free','full'):
            register('opposite',market,128,recal,skill(work,keys,'opposite',market,128,recal))
    # An independent purchase under a fixed order of sponsors.
    c0 = apply(source[:,0],'sealed',128,3,0)
    c1 = apply(source[:,0],'sealed',128,3,1)
    pattern = []
    for p in range(5):
        for name,choice in [('first',c0),('second',c1)]:
            w = choice[:,p,4]
            pattern.append(dict(first=name,multiplier=SCALES[p],**dict(zip(METRICS,w.mean(0))),
                                **interval(w[:,6])))
    table(work,'treaty_roles',pattern)
    def val(rule='pledge',metric='total',kind='opposite',market='sealed',service='own',price=0,level=128):
        return code[kind,market,level,service][:,price,POLICY.index(rule),METRICS.index(metric)]
    rate = val(metric='clause')
    net = val()
    where = dict(market='all',price=2)
    fixed = [('sign',rate,'>',.50),
             ('sacrifice',val(metric='walk')*rate,'>',.48),
             ('veto',net-val('vote'),'>',.25),
             ('repeated',rate-val(metric='clause',kind='repeated'),'>',.34),
             ('normal',rate-val(metric='clause',kind='normal'),'>',.36),
             ('division',net-val('split'),'>',.18),
             ('sponsor',net-val('sponsor'),'>',.075),
             ('free',val(service='free')-val('vote',service='free'),'>',.025),
             ('power',rate-val(metric='clause',service='full'),'>',.40),
             ('local',val('vote',service='full'),'>',.25),
             ('scope',val(**where),'>',.55),
             ('control',val(metric='clause',service='six',**where)-
                        val(metric='clause',service='two',**where),'>',.21)]
    contrasts(work,'treaty',fixed,True)
    for title,filter in [('treaty_policy',lambda r:r['kind']=='opposite'),
                         ('treaty_kinds',lambda r:r['kind']!='opposite')]:
        table(work,title,[r for r in books if filter(r)])
    changes = []
    for desc,x in code.items():
        k,w,s,u = desc
        if k!='opposite' or u=='same' or w not in ('sealed','all'):
            continue
        for j,mul in enumerate(SCALES):
            h,v = [x[:,j,POLICY.index(z)] for z in ['pledge','vote']]
            signed = h[:,3]>.5
            diff = h[signed,4:6]-v[signed,4:6]
            if len(diff)>1:
                changes.append(dict(terms=w,level=s,use=u,price=mul,signers=signed.sum(),
                               hurt=(diff.min(-1)<-1.e-8).mean(),helped=(diff.min(-1)>1.e-8).mean(),
                               cost=h[signed,2].mean(),left=diff[:,0].mean(),right=diff[:,1].mean(),
                               **interval(diff.sum(1))))
    table(work,'treaty_signers',changes)


if __name__=='__main__':
    publish(Path(sys.argv[1]))
