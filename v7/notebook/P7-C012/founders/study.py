"""P7-C012 · Codex GPT-6. Opposite career paths and extreme cases."""
from beam import *
from scipy.stats import t as student
from pathlib import Path
import csv
import argparse
START=715820
BLOCKS=28
M=32


def measure(seed,m=M):
    a=contracts(seed,m)
    b=Judge(seed+5000,a)
    # The initial dark and illuminated standby records pay zero and are
    # fitted exactly at initialization, so those updates are unnecessary.
    assert np.max(abs(b.examine()[:,:,1,0]))==0.
    first=b.career('one').examine()
    base=deepcopy(b).career('one').examine()
    both=b.career('both').examine()
    fields={}
    def add(tag,x):
        for k,y in x.items():
            assert tag+'_'+k not in fields
            fields[tag+'_'+k]=y
    r1=data(first,a,'one')
    repeat=data(base,a,'one')
    r2=data(both,a,'both')
    add('one',r1)
    add('only',repeat)
    add('both',r2)
    fields['joint']=(r1['nav_clock_vs_first']&r1['fit']&r2['stance']&
                     (r1['age_gap']-r2['age_gap']>.20))
    for tag,s in [('usual',1.),('eighth',.125),('half',.5),('twice',2.)]:
        z=deepcopy(b).scale(s)
        r=data(z.examine(),a,'replace')
        add(tag,r)
        add(tag,z.feature_gap())
        # Drop all units that are never active on any of the six ordinary
        # insured inputs. This can change a decision at retirement.
        u=(z.x[:,schedule('replace')]@z.p[0]).detach().numpy()
        inert=u.max(1)<=0.
        seen=z.examine()
        with t.no_grad():z.p[-1][:,:,0]*=t.tensor(~inert)
        post=z.examine()
        assert abs((post-seen)[:,:,:,1:]).max()<1.e-6
        fields[tag+'_pruned']=(post[:,:,1,0]>.10).all(1)
        fields[tag+'_persistent']=r2['stance']&r['age_buy']
        fields[tag+'_miss']=(post[:,:,1,0]>.10).all(1)!=r['age_buy']
    empty=deepcopy(b).career('leave')
    add('empty',data(empty.examine(),a,'leave'))
    # Challenge: different actual priorities and total pay, additive records,
    # and different activation. Each shares the same set of potential outcomes.
    for tag,form,kind,scale,harm in [
            ('small','bundle','relu',.70,True),
            ('shared','bundle','relu',1.,False),
            ('tanh','bundle','tanh',1.,True),
            ('parts','parts','relu',1.,True)]:
        x=contracts(seed,m,scale,harm)
        z=Judge(seed+5000,x,form,kind=kind)
        v=data(z.career('one').examine(),x,'one')
        r=data(z.career('both').examine(),x,'both')
        add(tag,r)
        fields[tag+'_close']=(v['age_gap']-r['age_gap']>.2)&r['stance']
        if tag=='tanh':
            add('soft',data(z.scale(1.).examine(),x,'replace'))
    # Direct taste for light starts with paid service and persists.
    post=Judge(seed+5000,a,light=.20).career('one').career('both').scale(.125)
    add('direct',data(post.examine(),a,'replace',.20))
    return fields

TESTS=[
 ('joint','',1,.68),
 ('one_age_gap','both_age_gap',1,.62),
 ('only_age_gap','both_age_gap',1,.62),
 ('both_age_buy','',1,.90),
 ('both_stance','',1,.75),
 ('both_one_remaining','',1,.72),
 ('both_left_gap','',1,1.1),
 ('both_age_gap','',1,.12),
 ('small_close','',1,.48),
 ('both_stance','parts_stance',1,.40),
 ('tanh_stance','',1,.85),
 ('shared_stance','',1,.81),
 ('usual_fit','',1,.95),
 ('usual_age_buy','',1,.83),
 ('usual_pruned','',1,.82),
 ('usual_miss','',-1,.055),
 ('usual_age','usual_starved',1,.22),
 ('usual_age_buy','soft_age_buy',1,.57),
 ('usual_age_buy','eighth_age_buy',1,.80),
 ('twice_age_buy','eighth_age_buy',1,.77),
 ('half_age_buy','eighth_age_buy',1,.38),
 ('eighth_recover','',1,.91),
 ('direct_recover','',1,.94),
 ('direct_age','eighth_age',1,.175),
]

def write(p,rows):
    with p.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader()
        for row in rows:w.writerow({k:('%.10g'%v if isinstance(v,(float,np.floating)) else v)
                                    for k,v in row.items()})


def run(path,start,end):
    path.mkdir(exist_ok=True,parents=True)
    for j in range(start,end):
        np.savez_compressed(path/f'beam{j:02}.npz',**measure(START+j))
        print(j,flush=True)


def score(path,dest):
    dest.mkdir(exist_ok=True,parents=True)
    d={}
    for j in range(BLOCKS):
        with np.load(path/f'beam{j:02}.npz') as x:
            for k in x.files:d.setdefault(k,[]).append(x[k].astype(float))
    a={k:np.stack(z).mean(1) for k,z in d.items()}
    write(dest/'estimates.csv',[dict(key=k,mean=v.mean()) for k,v in a.items()])
    keep=sorted({k for row in TESTS for k in row[:2] if k})
    write(dest/'blocks.csv',[dict(block=j,**{k:a[k][j] for k in keep}) for j in range(BLOCKS)])
    rows=[]
    critical=student.ppf(1-.05/(2*len(TESTS)),BLOCKS-1)
    for l,r,s,m in TESTS:
        x=a[l]-a.get(r,0.)
        g=x.mean()
        e=critical*x.std(ddof=1)/np.sqrt(BLOCKS)
        rows.append(dict(left=l,right=r or '-',direction='>' if s==1 else '<',
                         margin=m,mean=g,lower=g-e,upper=g+e,passed=int(s*g-e>s*m)))
    print(sum(v['passed'] for v in rows),'of',len(rows))
    write(dest/'tests.csv',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('task',choices=['run','score'])
    p.add_argument('root',type=Path)
    p.add_argument('--blocks',type=int,nargs=2,default=[0,BLOCKS])
    p.add_argument('--dest',type=Path,default=Path(__file__).parent)
    a=p.parse_args()
    if a.task=='run':run(a.root,*a.blocks)
    else:score(a.root,a.dest)
