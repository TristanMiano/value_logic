"""Recovery, agreement and comparison to endpoint explanations."""
import sys
from pathlib import Path
from support import cka, np, grade, table, meanrow
from fleet_score import (X, C, E, H, S, B, IDEAL, M, CHECK, NAMES, DIM, WIDTH,
                         readouts, prices, cubes, merit, best)
from fleet import output_log


def hidden(pop,mode):
    c,e,b,d=X.T
    s=d/.42-1.
    x=np.stack([np.ones_like(c),c,e,b/B,s],1)
    if mode==3:
        x[:,2]=e*d/.42
        x[:,4]=e*e
    weights=pop[:,DIM:].reshape(len(pop),WIDTH,6)
    return np.tanh(x @ weights[:,:,:5].swapaxes(1,2))


def standard(model=2,regime='varied',mut=.01,years=48,capacity=144,neutral=False):
    return (model,regime,mut,years,capacity,neutral)


def tag(config):
    m,r,u,y,c,n=config
    return dict(model=NAMES[m],regime=r,mutation=u,years=y,capacity=c,neutral=int(n))


def pairs(pop,mode):
    # One random pre-indexed member per independently drawn population.
    # The labels "same" across two histories indicate the same distribution.
    a=pop[:,0]
    x=prices(a,X,mode).clip(-.36,.36)
    z=hidden(a,mode)
    mask=(abs(H)==B)&(E!=0)
    z1=z[:,mask].reshape(len(z),2,2,2,13,WIDTH)
    contrast=(z1[:,:,1,1]-z1[:,:,1,0]-z1[:,:,0,1]+z1[:,:,0,0]).reshape(len(z),26,WIDTH)
    def pair_cka(q):
        return cka(q[::2],q[1::2])
    def miss(y):
        return abs(y[::2]-y[1::2]).mean(1)/.72
    return dict(cka=pair_cka(z),interaction=pair_cka(contrast),old=miss(x[:,M['old']]),
                all=miss(x[:,M['all']]),split=miss(x[:,M['split']]))


def baseline(work):
    # Direct bonus for one badge in fleet units, empirically auditable.
    models=dict(geometric=IDEAL,badge=IDEAL+.07*C,
                private=np.sqrt(1+S*S)-1,arithmetic=np.zeros_like(C))
    table(work,'fleet_controls',[dict(rule=k,**readouts(v[None])) for k,v in models.items()])
    assert np.max(abs(output_log(IDEAL,H,E,S)))<1e-10
    assert np.max(abs(IDEAL+.07*C))<.36
    # Check the price integrals on an independent quadrature grid.
    x=np.linspace(-.36,.36,20001)
    for key,t in models.items():
        for j in range(0,len(X),23):
            y=output_log(x,H[j],E[j],S[j])*(x>=t[j])
            assert abs(y.mean()-merit(max(-.36,min(.36,t[j])),H[j],E[j],S[j]))<.00004


def report(work):
    data={}
    series=[]
    align=[]
    keys=None
    baseline(work)
    for spec in cubes():
        file=work/('_'.join(map(str,spec))+'.npz')
        with np.load(file) as d:
            if keys is None:
                keys=d['keys']
            assert np.array_equal(keys,d['keys'])
            for j,step in enumerate(CHECK):
                z={k:v for k,v in zip(d['fields'],d['values'][:,j].T)}
                data[spec,step]=z
                series.append(meanrow(z,**tag(spec),step=step))
            if spec[0]>=2:
                align.append(meanrow(pairs(d['pop'],spec[0]),**tag(spec)))
    table(work,'fleet_fit',series)
    table(work,'fleet_repeat',align)
    def f(column,regime='varied',mode=2,step=2048,**kw):
        return data[standard(mode,regime,**kw),step][column]
    def skill(*z,**kw):
        return f('skill_all',*z,**kw)
    def miss(kind,regime):
        return f(kind+'_miss',regime)
    tests=[
        ('success',f('skill_old','same'),'>',.80),
        ('failure_of_transfer',skill('same'),'<',-.40),
        ('variety',skill(),'>',.35),
        ('evolution',skill()-skill(neutral=True),'>',1.0),
        ('deepening',skill()-skill(step=256),'>',.08),
        ('badge_repair',f('badge_size','same')-f('badge_size','color'),'>',.02),
        ('no_general_repair',skill('color'),'<',-.4),
        ('relation_gain',f('relation')-f('relation','same'),'>',.05),
        ('role_prediction',miss('physical','varied')-miss('role','varied'),'>',.04),
        ('asset_prediction',miss('role','color')-miss('physical','color'),'>',.04),
        ('history_interaction',miss('physical','varied')-miss('role','varied')
          +miss('role','color')-miss('physical','color'),'>',.10),
        ('rare',skill('rare')-skill('same'),'>',.30),
        ('architecture',skill()-skill(mode=0),'>',.20),
        ('relational_prior',skill(mode=1)-skill(),'>',.10),
        ('count',skill()-skill(capacity=36),'>',.08),
        ('slower_mutation',skill()-skill(mut=.075),'>',.10),
        ('selection_window',skill()-skill(years=12),'>',.10),
        ('cost_after_split',f('costly'),'>',.18),
        ('diversify',f('premium')-f('premium','split'),'>',.015),
        ('still_costly',f('costly','split'),'>',.05)]
    grade(work,'fleet_tests',tests,keys)


if __name__=='__main__':
    report(Path(sys.argv[1]))
