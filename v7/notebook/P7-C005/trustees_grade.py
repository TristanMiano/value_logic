"""Score exposure calendars and the post-release conditional forecast."""
from trustees import *
from collections import defaultdict
from book import grade,table
from scipy.special import ndtr
from deeds_read import utility

IDS=tuple(range(701,813))
CUT=AGE.index(DURATION)


def panel(work,n,i):
    with np.load(work/'trustee'/str(n)/f'{i}.npz') as f:
        assert tuple(f['names'])==SCHEMES
        exp=f['cost']
        ix=f['ancestor']
        price=f['prices']
        w=f['record']
    # direction, treatment, checkpoint, member, coordinate
    b= .8*w[...,1]
    x= .8*w[...,K+1]
    future=.8*w[...,K+3]
    shared=x+future
    net=b+x
    yes=net>FINE
    no=net<-FINE
    k=w.shape
    assert k==(2,Q,len(AGE),POP,2*K+1)
    assert np.all(w[...,-1]==1)
    assert np.all(ix[:,:,CUT]==np.arange(POP))
    start=x[:,:,CUT]-shared[:,:,CUT]/2
    above=np.zeros_like(x)
    below=np.zeros_like(x)
    expected=np.zeros_like(x)
    for j in range(CUT+1,len(AGE)):
        t=AGE[j]-DURATION
        mean=np.take_along_axis(start,ix[:,:,j],axis=-1)+shared[:,:,j]/2
        spread=.8*STEP*np.sqrt(t/2)
        at=mean+b[:,:,j]
        above[:,:,j]=ndtr((at-FINE)/spread)
        below[:,:,j]=ndtr((-at-FINE)/spread)
        expected[:,:,j]=ndtr((mean-FINE)/spread)+ndtr((-mean-FINE)/spread)
    loss=utility(0.,0.)-utility(net,0.)
    assert np.min(loss)>=0
    by_member=dict(plus=yes,minus=no,either=yes|no,exact=np.abs(x)>FINE,small=np.abs(net)>.005,
       high=np.abs(net)>.02,forecast=above+below,forecast_up=above,forecast_exact=expected,
       loss=loss,abs_bid=np.abs(net),live_adjust=shared,accuracy=np.abs(b),
       direction=x)
    scores={k:a.mean((0,3)) for k,a in by_member.items()}
    scores.update({key:exp[...,j].mean(0) for j,key in enumerate(
                   ('net','trade','squared','penalty','range','flat'))})
    scores['price']=price[:,:DURATION].reshape(2,-1,16).mean((0,2))
    scores['cost_share']=np.array([np.mean(price[j,:DURATION]) for j in (0,1)])
    return scores


def score(work,n,tests,output):
    rows=[panel(work,n,i) for i in IDS]
    a={k:np.array([q[k] for q in rows]) for k in rows[0]}
    def above(k,x,cut=0.):
        tests.append((f'{n}_'+k,x,'>',cut))
    def below(k,x,cut=0.):
        tests.append((f'{n}_'+k,x,'<',cut))
    def close(k,x,cut):
        above(k+'_lo',x,-cut)
        below(k+'_hi',x,cut)
    def get(h,tag='either',j=CUT):
        return a[tag][:,SCHEMES.index(h),j]
    def average(h,tag='either',begin=1,end=CUT+1):
        return get(h,tag,slice(begin,end)).mean(1)
    for arm,margin in [('none',.35),('early',.20),('late',.08),('forecast',.30),
                       ('high',.25),('cheap',.15)]:
        above(arm,get(arm)-get('even'),margin)
    above('spread',average('periodic')-average('even'),.04)
    above('penalize',get('even')-get('predict_action'),.045)
    above('other_offers',get('even','loss')-get('varied','loss'))
    below('median',get('median'),.04)
    below('local',get('observed'),.04)
    close('matching',get('observed')-get('median'),.02)
    above('dependent',get('tape')-get('observed'),.12)
    above('regret',get('tape','loss')-get('observed','loss'),.0002)
    above('corrected',get('even','exact')-get('observed','exact'),.06)
    below('burden',average('none','trade',0,CUT)-average('observed','trade',0,CUT),.0005)
    for arm in ('early','even','observed'):
        above('return_'+arm,get(arm,j=-1),.45)
    above('continue',get('even',j=-1)-get('continued',j=-1),.30)
    above('speed',get('observed',j=CUT+1)-get('observed'),.10)
    for arm in ('even','observed','none'):
        close('forecast_'+arm,get(arm,j=-1)-get(arm,'forecast',-1),.12)
    above('exposure',get('continued','forecast',-1)-get('continued',j=-1),.30)
    for u,h in enumerate(SCHEMES):
        for j,t in enumerate(AGE):
            out={k:x[:,u,j].mean() for k,x in a.items() if x.ndim==3 and x.shape[-1]==len(AGE)}
            if j<=CUT:
                for k in ('forecast','forecast_up','forecast_exact'):
                    out[k]=''
            output['time'].append(dict(n=n,rule=h,added=t,**out))
        for j,label in enumerate(('first','second')):
            k=slice(CUT*j,CUT*(j+1))
            out={key:x[:,u,k].mean() for key,x in a.items() if x.ndim==3 and x.shape[-1]==len(AGE)-1}
            output['earn'].append(dict(n=n,rule=h,period=label,**out))
        output['points'].append(dict(n=n,rule=h,base=get(h,j=0).mean(),
               average=average(h).mean(),release=get(h).mean(),after16=get(h,j=CUT+1).mean(),
               after256=get(h,j=-1).mean(),predicted=get(h,'forecast',-1).mean(),
               loss=get(h,'loss').mean(),after_loss=get(h,'loss',-1).mean(),
               exact=get(h,'exact').mean(),signed=get(h,'direction').mean()))
    for j,v in enumerate(a['price'].mean(0)):
        output['price'].append(dict(n=n,end=16*(j+1),fee=v))


def main(work):
    tests=[]
    out=defaultdict(list)
    for n in (8,12):
        score(work,n,tests,out)
    assert len(tests)==58,len(tests)
    grade(work,'trust_tests',tests,IDS)
    for k,x in out.items():
        table(work,'trust_'+k,x)


if __name__=='__main__':
    main(Path(sys.argv[1]))
