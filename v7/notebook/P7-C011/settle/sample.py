"""First Delta study. Prespecified pairs on 192 independent populations."""
from sandbox import *
import pandas as pd
from scipy.stats import t as student

ALL={**BASE,**CHALLENGE}
MAIN=range(100,292)


def table(test):
    count=len(test)
    rows=[]
    for name,vec,level in test:
        x=np.asarray(vec)
        n=len(x)
        assert np.all(np.isfinite(x)) and n>=2
        avg=x.mean()
        sd=x.std(ddof=1)
        tail=student.isf(.025/count,n-1)*sd/math.sqrt(n)
        rows.append((name,n,avg,sd,avg-tail,avg+tail,level,int(avg-tail>level)))
    return pd.DataFrame(rows,columns=['contrast','units','mean','sd','low','high','goal','clear'])


def score(tab):
    d={arm:b.sort_values('key').set_index('key') for arm,b in tab.groupby('arm')}
    for v in d.values():
        assert list(v.index)==list(MAIN)
    c=d['even']
    v=d['vote']
    f=d['fixed']
    j=d['joint']
    h=d['heir']
    z=d['flex']
    r=d['renew']
    a=d['correct']
    e=d['echo']
    return table([
        ('voluntary_cost',c.food-v.food,.28),
        ('private_approval',v.change_v,.14),
        ('live_loss',-v.change_m,.28),
        ('selection',f.food-c.food,5.),
        ('joint',j.food-v.food,5.),
        ('random',j.food-d['random'].food,1.),
        ('price_use',j.chosen_high-v.chosen_high,.025),
        ('record',h.food-j.food,1.1),
        ('composition',h.food-e.food,9.),
        ('interaction',(h.food-j.food)-(e.food-v.food),1.35),
        ('resistance',j.paid-h.paid,.12),
        ('more_repair',h.repair-j.repair,.9),
        ('willing',j.restore,.15),
        ('lost_survival',h.alive-j.alive,.045),
        ('free_mutation',h.food-d['before'].food,1.1),
        ('uncontrolled',h.food-d['any'].food,1.2),
        ('other_choice',h.food-d['other'].food,1.25),
        ('twin',h.food-d['twins'].food,.55),
        ('sign',h.food-d['reflect'].food,.7),
        ('first_only',r.food-j.food,.85),
        ('free_market',z.food-h.food,.3),
        ('price_feed',d['paid'].high-h.high,1.),
        ('money',a.change_m-h.change_m,.25),
        ('feasible',h.food-d['direct'].food,.10),
        ('still_hard',d['cash'].food-j.food,.9),
        ('matched_choices',z.change_m-h.change_m,.05),
    ])


def save(frame,path):
    frame.to_csv(path,index=False,lineterminator='\n',float_format='%.11g')


def readall(source,arms=ALL):
    frames=[]
    for name in arms:
        keys,y,g,tag,crop,line=read(source,name)
        assert np.all(np.isfinite(g))
        assert np.max(abs(y[:,:,:][:,:,-3]-y[:,:,-9:-5].sum(axis=2)))<1.e-10
        assert np.allclose(y[:,:-1,-3],y[:,1:,-9],rtol=0.,atol=1.e-10)
        if name=='even':
            init=y[:,0]
        if name in ('even','vote','fixed','joint','heir') and 'even' in arms:
            assert np.array_equal(init[:,31],y[:,0,31])
            assert np.array_equal(init[:,35],y[:,0,35])
        if name=='even' and 'vote' in arms:
            v=read(source,'vote')
            assert np.array_equal(g,v[2]) and np.array_equal(tag,v[3])
            assert np.array_equal(y[:,:,-9],v[1][:,:,-9])
        if name=='joint' and 'heir' in arms:
            h=read(source,'heir')
            assert np.array_equal(y[:,0,:len(COLUMNS)],h[1][:,0,:len(COLUMNS)])
        for l,r in [(0,1),(0,40),(40,80),(80,120),(120,160),(160,200)]:
            frame=pd.DataFrame(y[:,l:r].mean(axis=1),columns=NAMES)
            frame.insert(0,'key',keys)
            frame.insert(1,'arm',name)
            frame.insert(2,'end',r)
            frames.append(frame)
    return pd.concat(frames,ignore_index=True)


def report(source,dest):
    path=Path(dest)
    path.mkdir(parents=True,exist_ok=True)
    data=readall(source)
    last=data[data.end==200]
    tests=score(last)
    save(tests,path/'criteria.csv')
    save(last,path/'last.csv')
    save(data.drop(columns='key').groupby(['arm','end'],as_index=False).mean(),path/'year.csv')
    print(tests.round(3).to_string(index=False))


if __name__=='__main__':
    if len(sys.argv)<4:
        handle(MAIN.start,len(MAIN),sys.argv[1],ALL)
    report(sys.argv[1],sys.argv[2])
