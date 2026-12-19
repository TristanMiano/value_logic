"""Experience, first-order interests and one-time trials."""
from support import np,Path,table,grade
from guild import B,history,numbers
import sys


def settings():
    d=.215
    items={}
    def add(key,**kw):
        items[key]=dict({'d':d},**kw)
    for k,tag in enumerate(['all','fixed','one','two','rotate','omit']):
        add(tag,design=k)
        add(tag+'_watch',design=k,watch=1)
    add('none',d=0.)
    add('weak',d=.18)
    add('strong',d=.28,design=1)
    add('durable',span=168,rest=0)
    add('strong_short',span=7,d=.215)
    add('one_sub',form=1,design=2)
    add('one_sub_watch',form=1,design=2,watch=1)
    add('one_own',form=3,design=2,watch=1)
    add('cold_high',d=0.,start=.62)
    add('cold_low',d=0.,start=.45)
    for rate in [.5,.35]:
        for time in [1,3,20]:
            for target in ['access','staff']:
                for watch in [0,1]:
                    add(f'{rate}_{time}_{target}_{watch}',d=0.,start=1.,learn=rate,
                        loss=(3,time,0.,3,target),watch=watch)
    for tag,age in [('early',0),('late',22)]:
        for count in [1,4,16,64,512]:
            add(f'{tag}_{count}',design=3,test=(age,1,0,count))
        add(tag+'_other',design=3,test=(age,1,1,64))
    return items


def batch(i):
    z=[]
    for tag,kw in settings().items():
        v=history(i,**kw)
        x=numbers(v,min(kw.get('span',40),len(v)-17))
        nk=v[-1,:,0].min()
        # Guarantee after withdrawal under stationary opportunities:
        # everyone just joined, every future member sure to volunteer.
        future=(v[-1,:,9]*B>=1.).all()
        # For the usable-price estimand we also check all last two-period
        # histories carry zero extra value.
        lock=float(nk==1. and future and v[-2:,:,4].max()==0.)
        gain=np.cumsum(v[1:,:,10]-v[:-1,:,3],axis=0).mean(-1)
        age=kw.get('test',[0])[0]
        x.update(locked=lock,early=gain[39],total=gain[-1],worst=gain.min(),
                 audit=v[age,0,7],sq=(v[age,0,7]-v[age,0,6])**2,
                 reported=v[age,0,6],onward=v[age+1,0,0],
                 fidelity=(v[age+1,0,1]-v[age+2,0,6])**2,
                 payment=v[-1,:,3].mean(),disp=np.ptp(v[-1,:,0]))
        z.append(dict(index=i,arm=tag,**x))
    return z


def run(out,begin,n,workers):
    import pandas as pd
    from concurrent.futures import ProcessPoolExecutor
    seeds=np.arange(begin,begin+n)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        z=pd.DataFrame([v for lines in pool.map(batch,seeds.tolist(),chunksize=8)
                        for v in lines])
    a=Path(out)
    a.mkdir(exist_ok=True,parents=True)
    z.to_csv(a/'raw.csv',index=False)
    avg=z.drop(columns='index').groupby('arm',sort=False).mean().reset_index()
    table(out,'guild_history',avg.to_dict('records'))
    return z,seeds


def tests(out,z,seeds):
    x=z.set_index(['index','arm']).unstack()
    def a(t,k='locked'):return x[k][t].loc[seeds].values
    def gap(t,h,k='locked'):return a(t,k)-a(h,k)
    stats=[
        ('live',a('all'),'>',.96,True),
        ('high_cost',a('all','payment'),'>',.45),
        ('profitable',a('all','score'),'>',.76),
        ('cold',a('none'),'<',.04,True),
        ('two_basins',gap('cold_high','cold_low'),'>',.90),
        ('mean',gap('all','fixed'),'>',.90),
        ('strength',gap('strong','fixed'),'>',.70),
        ('threshold',gap('all','weak'),'>',.90),
        ('time',gap('all','strong_short'),'>',.80),
        ('roster',gap('all','rotate'),'>',.90),
        ('missing',gap('two_watch','two'),'>',.90),
        ('substitute',gap('one_sub_watch','one_watch'),'>',.85),
        ('separate',a('one_own','disp'),'>',.92),
        ('one_trial',gap('early_64','two'),'>',.90),
        ('control',gap('early_64','early_other'),'>',.90),
        ('seeds',gap('early_64','early_1'),'>',.75),
        ('late',gap('late_1','late_64'),'>',.045),
        ('price',gap('late_1','late_64','total'),'>',3.),
        ('accuracy',gap('late_1','late_64','sq'),'>',.05),
        ('short',gap('0.35_1_access_0','0.5_1_access_0'),'>',.80),
        ('switch',gap('0.35_3_staff_0','0.35_3_access_0'),'>',.90),
        ('reverse',gap('0.35_20_staff_0','0.35_20_staff_1'),'>',.90),
        ('length',abs(gap('0.35_1_staff_0','0.35_20_staff_0')),'<',.04,True),
    ]
    grade(out,'guild_tests',stats,seeds)


if __name__=='__main__':
    out=sys.argv[1]
    tests(out,*run(out,*map(int,sys.argv[2:])))
