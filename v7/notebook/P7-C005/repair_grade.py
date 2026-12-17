"""The strengthened three-layer event, with independent games as the unit."""
import sys
from pathlib import Path
from collections import defaultdict
import numpy as np
from book import interval,grade,table
from banks import inspect,NEW,JOBS,path
from repair import TERMS,MOTIVES,FORMS,STEPS,REG
from grade_net import stack

KEYS=tuple(range(201,253))
C=2*len(TERMS)
OLD=np.zeros(len(JOBS),bool)
OLD[4:12]=True
assert len(TERMS)==72
assert list(np.array(JOBS)[OLD][::2])==['border_up','corner_up','fronts_up','territory_up']


def summarize(f,area,t,n,out,role='b',publish=True,*,book=TERMS):
    p=f'{area}_{t}_'
    d={k[len(p):]:v for k,v in f.items() if k.startswith(p)}
    joint=d['pass0'].min(1)
    if not publish:
        return
    primary=area=='usual' and role=='b' and t==2048
    for j,(form,teacher) in enumerate(book):
        if primary:
            flags=joint[:,j]
            ci=interval(flags,C,True)
            out['pass'].append(dict(size=n,form=form,teacher=teacher,
                 passed=int(flags.sum()),**ci,certified=int(ci['lower']>.8),
                 never_stable=int(ci['upper']<.8)))
        for layer in range(3):
            ids=np.s_[:,layer,j]
            item=dict(size=n,form=form,teacher=teacher,layer=layer+1)
            metrics=('board','move','rank','valid','agree0','net0','new0','pass0','change0')
            item.update({k:d[k][ids].mean() for k in metrics})
            if role!='b':
                out['factors'].append(dict(**item,changed=role))
            else:
                extras=('other_move','other_board','scrambled','independent0','own0','other0','utility0')
                item.update({k:d[k][ids].mean() for k in extras})
                item['fitness']=d['fitness'][:,j].mean()
                if primary:
                    iv=interval(d['pass0'][ids],3*C,True)
                    out['layer'].append(dict(**item,lower=iv['lower'],upper=iv['upper'],
                         sd_new=d['new0'][ids].std(ddof=1)))
                else:
                    out['time'].append(dict(**item,step=t,scope=area))
                if primary:
                    for rg,reg in enumerate(REG):
                        rec={k:d[k+str(rg)][ids].mean() for k in
                             ('agree','net','new','independent','pass','change')}
                        out['penalty'].append(dict(size=n,form=form,teacher=teacher,layer=layer+1,
                                                  penalty=reg,**rec))
        if primary:
            a=d['job0'][:,2,j]
            for u,k in enumerate(JOBS):
                out['goals'].append(dict(size=n,form=form,teacher=teacher,
                     goal=k,fresh=int(NEW[u]),value=a[:,u].mean()))


def score_spectrum(f,n,out):
    code=f[0]['keys']
    axes=f[0]['labels']
    assert all(np.array_equal(x['keys'],code) and np.array_equal(x['labels'],axes) for x in f)
    data=np.stack([x['measures'] for x in f])
    est={}
    for label in ['linear','small_linear']:
        for interest in MOTIVES:
            for layer in range(1,4):
                ix=(axes[:,0]==label)&(axes[:,1]==interest)&(axes[:,2]==str(layer))
                assert ix.sum()==2
                z=data[:,ix].mean(1)
                row={k:z[:,j] for j,k in enumerate(code)}
                est[label,interest,layer]=row
                out['align'].append(dict(size=n,form=label,teacher=interest,layer=layer,
                                         **{k:v.mean() for k,v in row.items()}))
    stats=np.stack([x['scores'] for x in f])
    pairs=np.stack([x['axes'] for x in f]).mean(1)
    simple=np.stack([x['baseline'] for x in f])
    forecast={}
    for j,g in enumerate(MOTIVES):
        for k in range(4):
            y=stats[:,4*j+k]
            z=y[:,:len(JOBS)]
            if k==3:
                forecast[g]=z
            out['spectral'].append(dict(size=n,teacher=g,power=(k+1)/4,
                   board=y[:,-3].mean(),move=y[:,-2].mean(),agree=y[:,-1].mean(),
                   net=z.mean(),new=z[:,NEW].mean(),other=z[:,OLD].mean()))
    forecast.update({k:pairs[:,j] for j,k in enumerate(('sum','difference','first','second'))})
    forecast.update(raw=simple[:,0],compact=simple[:,1])
    for key,z in forecast.items():
        for idx,task in enumerate(JOBS):
            out['direct'].append(dict(size=n,form=key,goal=task,new=int(NEW[idx]),
                                      value=z[:,idx].mean(),sd=z[:,idx].std(ddof=1)))
    return est,stats,forecast


def analyze(work,n,keys,out,tests,pilot=False):
    dirs=[path(work,n,i) for i in keys]
    for i in keys:
        out['inputs'].append(inspect(work,n,i))
    d=stack(dirs,'method_b')
    for k in STEPS:
        summarize(d,'usual',k,n,out)
    summarize(d,'further',2048,n,out)
    if not pilot:
        for role in ('init','order','data'):
            a=stack(dirs[:8],f'method_{role}')
            summarize(a,'usual',2048,n,out,role)
    files=[]
    for f in dirs:
        with np.load(f/'spectrum.npz') as z:
            files.append(dict(z))
    projected,scores,forecast=score_spectrum(files,n,out)
    def add(k,x,cut=0.):
        tests.append((f'n{n}_'+k,x,'>',cut))
    t='one_of_two'
    def direct(name=t,mask=NEW):
        return forecast[name][:,mask].mean(1)
    def learned(form,name=t):
        return d['usual_2048_new0'][:,2,TERMS.index((form,name))]
    plain=learned('usual')
    small=learned('small_linear')
    smooth=learned('smooth')
    add('linear',small-plain,.055)
    add('smooth',smooth-plain,.055)
    add('same_model',small-learned('linear'),.04)
    add('negated',smooth-learned('smooth','negated'),.04)
    add('sixteen',smooth-learned('smooth','joint'),-.03)
    for key,cut in [('negated',.05),('compact',.02),('one_of_many',0.),('joint',0.)]:
        add('over_'+key,direct()-direct(key),cut)
    add('outside',direct('joint',OLD)-direct(t,OLD),.02)
    add('agree',scores[:,MOTIVES.index(t)*4+3,-1],.9)
    for key,v in [('linear',small),('smooth',smooth)]:
        add('gap_'+key,v-direct(),-.025)
        add('back_'+key,direct()-v,-.025)
    x=projected['small_linear',t,3]['ideal_move']
    add('predict',x,.94)
    add('advantage',x-projected['linear',t,3]['ideal_move'],.2)
    add('shared',direct('sum')-direct('difference'),.08)
    for label in ('sum','first','second'):
        add('two_'+label,direct()-direct(label),.01 if label=='sum' else .03)


def main(work,keys=KEYS,pilot=False):
    out=defaultdict(list)
    tests=[]
    for n in (8,12):
        analyze(work,n,keys,out,tests,pilot)
    prefix='pilot_fix_' if pilot else 'fix_'
    assert len(tests)==42 and len(out['pass'])==C
    grade(work,prefix+'tests',tests,keys)
    for name,records in out.items():
        table(work,prefix+name,records)


if __name__=='__main__':
    main(Path(sys.argv[1]))
