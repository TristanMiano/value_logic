"""Choosing the age, price, task or judgment to preserve in an office."""
from pathlib import Path
import sys
import numpy as np
from market import (observe,KEYS,gifts,benefit,brief,newer,table,grade,AGES,WIDTHS,
                    PIV,SERVER,MENU,VEST)


def early(b,mode='scalar',weight=.5,recipient=brief):
    # Positive for continuing to maturity. Same rule and receiver.
    def score(j):
        z=b[112,j]
        lesson=z['scalar'] if mode=='scalar' else z['pay'][:,-1]
        return (1.-weight)*z['own'][:,:,SERVER]+weight*recipient(lesson[:,:,SERVER])
    return score(1536)-score(128)


def select(a,b):
    # argmax for each school separately, preserving any ties by menu order.
    return np.take_along_axis(b,a.argmax(-1)[...,None],-1).squeeze(-1)


def end(b):
    return b[112,1536]['pay'][:,-1]


def checks(root,home,test):
    trials=[]
    def add(name,x,m):
        assert x.shape==(len(KEYS),2)
        trials.append((name,x.mean(1),'>',m))
    z=gifts(test)
    gains={k:brief(a) for k,a in z.items()}
    final=test[112,1536]
    add('skilled',final['own'][:,:,SERVER],.90)
    add('imperfect',gains['learned']-gains['exact'],.06)
    add('refine',gains['repair']-gains['exact'],.06)
    add('strict_low',gains['repair']-gains['raw'],-.01)
    add('strict_high',gains['raw']-gains['repair'],-.01)
    add('reverse',gains['repair']-gains['reverse'],.10)
    add('inclination',gains['pivot']-gains['repair'],.20)
    add('choice',benefit(z['exact']-z['pivot'])[...,6],.10)
    add('wider_early',gains['first']-gains['small_early'],.08)
    add('wider_late',gains['small']-gains['learned'],.015)
    add('hidden_late',gains['mature_hidden']-gains['small_hidden'],.035)
    add('age_scalar',gains['first']-gains['learned'],.12)
    add('age_hidden',gains['mature_hidden']-gains['first_hidden'],.02)
    add('age_repair',gains['first_repair']-gains['repair'],.10)
    add('prefer_young',-early(test),.005)
    add('prefer_old',early(test,'hidden'),.045)
    add('hire_young',-early(test)*(early(home)<0),.005)
    users=end(test)
    a=newer(users)
    p=a[:,:,PIV]
    b=a[:,:,MENU.index('blind')]
    add('beat_designed',b-a[:,:,MENU.index('learned')],.015)
    add('beat_pivot',b-p,.015)
    d=brief(users[:,:,PIV]-users[:,:,MENU.index('blind')])
    add('incumbent',d,.01)
    add('swing',b-p+d,.04)
    buyer=select(newer(end(home)),a)
    add('select',buyer-a[:,:,SERVER],.035)
    add('who',buyer-select(brief(end(home)),a),.01)
    grade(root,'challenge',trials,KEYS)


def sponsors(root,home,test):
    tabled=[]
    for role,who in (('old',brief),('new',newer)):
        for mode in ('scalar','hidden'):
            for share in [0,.1,.25,.5,.75,.9,1.]:
                vote=early(home,mode,share,who)
                value=early(test,mode,share,who)
                tabled.append(dict(job=role,access=mode,share=share,
                     late_home=vote.mean(),late_new=value.mean(),
                     hire_young=(vote<0).mean(),would_hire_young=(value<0).mean(),
                     switch=((vote<0)!=(value<0)).mean(),
                     right_to_change=(-value*(vote<0)).mean(),
                     ideal=np.maximum(-value,0).mean()))
    table(root,'sponsors',tabled)
    y=end(home)
    z=end(test)
    offices=[]
    for employers,get in (('original',brief),('entering',newer),
                         ('pooled',lambda p:benefit(p).mean(-1))):
        ranks=get(y)
        hired=ranks.argmax(-1)
        for role,use in (('original',brief),('entering',newer)):
            scores=use(z)
            for same,rs in (('same',ranks),('paired',ranks[:,::-1])):
                result=select(rs,scores)
                offices.append(dict(electors=employers,job=role,school=same,
                       benefit=result.mean(),refuse=(result<scores[:,:,SERVER]).mean(),
                       cost=(scores.max(-1)-result).mean(),
                       **{t:(hired==i).sum() for i,t in enumerate(MENU)}))
            if employers==role:
                for i,name in enumerate(MENU):
                    base=scores[:,:,i]
                    offices.append(dict(electors='fixed',job=role,school=name,
                       benefit=base.mean(),refuse=(base<scores[:,:,SERVER]).mean(),
                       cost=(scores.max(-1)-base).mean(),
                       **{t:128*int(t==name) for t in MENU}))
    table(root,'appointments',offices)


def agreement(root,test):
    # Predeclare no new pass/fail criterion here. Measure same index diagnostics.
    rows=[]
    for (w,j),z in test.items():
        for reader in ('pair','longpair'):
            for role,v in (('original',brief),('new',newer)):
                a=v(z[reader])
                ok=(z['board']>=.75)&(z['delta']>=.75)&(a>=.80)
                for i,label in enumerate(MENU):
                    vals=ok[:,:,i]
                    rows.append(dict(width=w,age=j,reader=reader,job=role,teacher=label,
                            **{f'layer{l+1}':vals[:,l].mean() for l in range(3)},
                            all3=vals.all(1).mean()))
    table(root,'eligibility',rows)


if __name__=='__main__':
    root=Path(sys.argv[1])
    home,test=[observe(root,z) for z in ('test','new')]
    checks(root,home,test)
    sponsors(root,home,test)
    agreement(root,test)
