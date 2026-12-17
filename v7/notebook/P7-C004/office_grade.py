"""Estimate which officers extend a predecessor's priorities and what it costs."""
from pathlib import Path
from office import *
from summary import interval,table,contrasts


def values(work,keys):
    acc = []
    for k in keys:
        with np.load(work/'govern'/f't{k}.npz') as f:
            h = f['keys'].tolist()
            w = f['gene'].mean(2)
            path = f['log']
        with np.load(work/'govern'/f'b{k}.npz') as f:
            courses = [v.reshape(2,len(SUBJECTS),*v.shape[1:]) for v in
                       (f['core'],f['control'],f['option'])]
        acc.append([w,path,*courses])
    return h,tuple(np.stack(v) for v in zip(*acc))


def grade(work,keys=range(500,596)):
    h,(w,path,core,rival,prices) = values(work,keys)
    assert path.shape==(len(keys),2,len(h),12,len(COUNTS))
    for x in (w,path,core,rival,prices):
        assert np.isfinite(x).all()
    def seen(agent,stat='passed',credit=None):
        tag = list(SUBJECTS[agent])
        if credit is not None:
            tag[2] = credit
        return path[:,:,h.index(tag),-1,COUNTS.index(stat)].mean(1)
    def item(agent='common',state='closed',term='increase',method='first'):
        mat,index = dict(first=(core,STATES),offer=(prices,ALTS),proxy=(rival,EXAMS))[method]
        return mat[:,:,list(SUBJECTS).index(agent),list(index).index(state),
                   OUTPUT.index(term)].mean(1)
    a = item()
    fixed = [('first',seen('common')-seen('account'),'>',.18),
             ('credit',seen('local')-seen('lapsed'),'>',.10),
             ('site',seen('local')-seen('blind'),'>',.13),
             ('amount',seen('local')-seen('large'),'>',.11),
             ('slope',seen('vary','express'),'>',.16),
             ('preserve',a,'>',.24),
             ('loss',item(term='drop'),'>',.018),
             ('signal',a-item('vary'),'>',.17),
             ('sensor',a-item(state='benefit'),'>',.17),
             ('remove',a-item(state='unmarked'),'>',.065),
             ('reverse',a-item(state='swapped'),'>',.13),
             ('rivals',a-item(state='wide',method='offer'),'>',.22),
             ('return',item('vary','live')-item('vary'),'>',.13),
             ('appointment',item('local')-item('blind'),'>',.06),
             ('recent',item('local')-item('lapsed'),'>',.06),
             ('arbitrary',item(state='untrained',method='proxy'),'>',.20)]
    contrasts(work,'office',fixed,True)
    action,genes,panel,deploy = [],[],[],[]
    for i,(law,view,timing) in enumerate(h):
        start = dict(source=law,scope=view,credit=timing)
        for a0 in range(12):
            p = path[:,:,i,a0]
            action.append(dict(**start,day=300*(a0+1),**dict(zip(('less' if k=='lower' else k for k in COUNTS),p.mean((0,1)))),
                              **interval(p[:,:,2].mean(1))))
        r = w[:,:,i]
        high = r[:,:,:3].sum(-1)
        genes.append(dict(**start,**dict(zip(CHANNEL,r.mean((0,1)))),
                          gap=abs(high[:,0]-high[:,1]).mean(),
                          **interval(high.mean(1))))
    for i,name in enumerate(SUBJECTS):
        for tag,mat,index in [('world',core,STATES),('substitute',rival,EXAMS),('contract',prices,ALTS)]:
            for j,state in enumerate(index):
                p = mat[:,:,i,j]
                panel.append(dict(agent=name,intervention=tag,test=state,
                                  **dict(zip(OUTPUT,p.mean((0,1)))),
                                  **interval(p[:,:,OUTPUT.index('increase')].mean(1))))
        d = core[:,:,i,list(STATES).index('closed'),OUTPUT.index('increase')]
        deploy.append(dict(agent=name,above_both=(d.min(1)>.2).mean(),below_both=(d.max(1)<.1).mean(),
                       positive=(d.min(1)>0).mean(),**interval(np.abs(d[:,0]-d[:,1]))))
    np.testing.assert_allclose(core[:,:,0,list(STATES).index('gesture')],
                               core[:,:,0,list(STATES).index('live')],atol=1.e-9)
    table(work,'office_history',action)
    table(work,'office_genes',genes)
    table(work,'office_actions',panel)
    table(work,'office_pair',deploy)


if __name__=='__main__':
    grade(Path(sys.argv[1]))
