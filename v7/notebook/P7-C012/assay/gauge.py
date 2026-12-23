"""Post-study verification using raw neural outputs, before any normalization.
Also test arbitrary offsets with ticket rounding and post-payment anchoring.
"""
import sys
from pathlib import Path
from reader import *
from range import apply
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'watch'))
from ports import Station,Coast,Setup,bits
import argparse,json,csv

HERE=Path(__file__).resolve().parent


class Bench(Station):
    def scores(self,money=None):
        n,c=money.T
        r=np.column_stack((n,c,n+c,np.zeros_like(c)))
        pairs=np.array([(i,j) for i in [0,1] for j in range(4)])
        l=np.tile(pairs[:,0],(len(n),1)).astype(float)
        j=np.tile(pairs[:,1],(len(n),1))
        x,_=self.w.pack(self.q,j,l,r[:,None,:].repeat(8,axis=1),bits(j.shape),True)
        # No completed service on a dark failure. Its tariff inputs vanish.
        assert (x[:,0]==0).all()
        return self(x).reshape(len(n),2,4)


def original(root,i):
    a=agent(root,i)
    g=GRID[::2]
    out=[]
    for role,q,layers in [('early_work',Setup(),1),('open_work',Setup(compare='both'),1),
        ('lamp_two',Setup(role='lamp'),1),('absolute_work',Setup(center='zero'),1),
        ('deep_work',Setup(),2)]:
        m=len(a['pay'])
        b=Bench(Coast(981250+i,m),q,layers=layers)
        b.learn(False)
        b.period(3,0)
        if role=='lamp_two':b.period(3,1).period(3,3)
        p=b.w.pay
        raw=np.stack([b.scores(x) for x in (p,p[:,::-1],p*[1.,0.],p*[0.,1.],p*0)],axis=1)
        ref=raw[:,:,0,0]
        centered=raw-ref[:,:,None,None]
        err=abs(centered-a[role]).max()
        assert err<1.e-6
        assert np.ptp(ref,axis=1).max()==0
        c=consumer(a,role,1541355+i)
        cp=quotes(c['z'],g,.0001)
        def test(x):
            t=meter({**a,role:x},role)
            return apply(c,g,cp,.0001,check=True,meter=t)
        pre=test(raw)
        offset=np.random.default_rng([i,9104]).normal(0,.25,(m,5,1,1))
        post=test(raw+offset)
        out.append(dict(role=role,block=i,replay=float(err),baseline=float(abs(ref).max()),
                        shift=float(np.ptp(ref,axis=1).max()),raw_width=pre['width'],
                        raw_answer=pre['right'],other_width=post['width'],other_answer=post['right']))
    return out


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('job',choices=['run','combine'])
    p.add_argument('root',type=Path)
    p.add_argument('--blocks',nargs=2,type=int,default=[4,32])
    a=p.parse_args()
    def where(i):return a.root/f'gauge{i}.json'
    if a.job=='run':
        for i in range(*a.blocks):
            where(i).write_text(json.dumps(original(a.root,i),allow_nan=False))
            print(i,flush=True)
    else:
        rows=sum([json.loads(where(i).read_text()) for i in range(4,32)],[])
        with (HERE/'gauge.csv').open('w',encoding='utf8',newline='') as f:
            w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
            w.writeheader()
            w.writerows({k:format(v,'.10g') if isinstance(v,float) else v for k,v in y.items()} for y in rows)
        print('max discrepancies',max(y['replay'] for y in rows),max(y['shift'] for y in rows))
        for role in sorted(set(y['role'] for y in rows)):
            print(role,*(round(np.mean([y[k] for y in rows if y['role']==role]),6)
                         for k in ('raw_width','other_width','raw_answer','other_answer')))
