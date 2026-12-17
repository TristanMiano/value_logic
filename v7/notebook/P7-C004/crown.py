"""Contrast a teacher with several other ways of learning the same geometry."""
from pathlib import Path
import numpy as np
import sys
from endgame import TEACHERS, RECIPIENTS, KINDS
from fortress import FIELDS
from palace import AGE, BUDGET, REPEAT, ACTIONS, LENSES
from summary import table, interval, contrasts


def scores(work,kind,ix=range(10,46)):
    out = []
    for j in ix:
        with np.load(Path(work)/'palace'/kind/f'{j}.npz') as f:
            out.append({name:f[name] for name in f.files if name!='original'})
    return {k:np.stack([z[k] for z in out]).astype(float) for k in out[0]}


def forecasts(d,kind):
    # draw, age, layer, pupil budget, school, tutor, job, measure
    all_goals = d['prices'][:,-1,-1,-1,:,:,:,2].mean((1,3))
    direct = d['base'][:,-1,:,2].mean(-1)
    # draw, age, policy, school, tutor, outcome
    policy = d['play'][:,-1,0].mean(1)
    a,b,c = (TEACHERS.index(t) for t in ('discount','win','permuted'))
    x,y = policy[:,a],policy[:,b]
    aa,bb,cc = all_goals[:,[a,b,c]].T
    return [(kind+'_'+tag,val,'>',size) for tag,val,size in [
        ('learn',aa-bb,.03),('worth',bb-cc,.10),('geometry',direct-aa,.015),
        ('move',x[:,1]-y[:,1],.45),('trap',x[:,1]-x[:,-1],.45),('force',x[:,-1]-y[:,-1],.005)]]


def report(work):
    tests, grade, competence, repeated = [],[],[],[]
    def learn(kind,teacher,step,layer,budget,case,data):
        # (draw, job, measure)
        row = dict(ending=kind,teacher=teacher,step=step,layer=layer,labels=budget,task=case)
        value = data[:,:,2]
        aid = value.mean(1)
        grade.append(dict(**row,fit=data[:,:,0].mean(),agree=data[:,:,1].mean(),
                          **interval(aid),**dict(zip(RECIPIENTS,value.mean(0)))))
    def play(kind,teacher,step,job,data,ability):
        competence.append(dict(ending=kind,teacher=teacher,step=step,job=job,own=ability,
                               **dict(zip(FIELDS,data.mean(0))),**interval(data[:,-1])))
    for kind in KINDS:
        d = scores(work,kind)
        tests.extend(forecasts(d,kind))
        for m,count in enumerate(BUDGET):
            learn(kind,'geometry',0,'inputs',count,'same',d['base'][:,m])
            play(kind,'geometry',0,ACTIONS[m+1],d['direct'][:,m],np.nan)
        for i,step in enumerate(AGE):
            for k,tag in enumerate(TEACHERS):
                for m,c in enumerate(ACTIONS):
                    play(kind,tag,step,c,d['play'][:,i,m,:,k].mean(1),
                         d['quality'][:,i,:,k].mean())
                for l,layer in enumerate(LENSES):
                    if l:
                        s = d['stable'][:,i,l-1,k]
                        passed = (s[:,0]>=.75)&(s[:,1]>=.75)&(s[:,2]>=.80)
                        repeated.append(dict(ending=kind,teacher=tag,step=step,layer=layer,
                                             passes=passed.sum(),n=len(passed),
                                             **dict(zip(REPEAT,s.mean(0)))))
                    for m,count in enumerate(BUDGET):
                        for case,key in [('same','prices'),('other','change')]:
                            learn(kind,tag,step,layer,count,case,d[key][:,i,l,m,:,k].mean(1))
    contrasts(work,'chess',tests,True)
    table(work,'chess_play',competence)
    table(work,'chess_jobs',grade)
    table(work,'chess_repeat',repeated)


if __name__=='__main__':
    report(Path(sys.argv[1]))
