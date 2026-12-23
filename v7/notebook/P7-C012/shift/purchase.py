"""P7-C012 · Codex (GPT-6). Consequential appointments vs. advice."""
from counsel import *
from mixed import write, argparse, Path, student

START=8078601
B,M=32,32
TESTS=[
 ('err','',-1,.032),
 ('loss_adapt','',-1,.00035),
 ('loss_copy','loss_adapt',1,.0020),
 ('loss_center','loss_adapt',1,.00063),
 ('loss_adapt','loss_oracle',-1,.000055),
 ('separate','',1,.77),
 ('learn_net','other_net',1,.0021),
 ('learn_net','constant_net',1,.00042),
 ('learn_net','naive_net',1,.0009),
 ('same_2','',1,.54),
 ('switch','',1,.22),
 ('aligned_1','',1,.58),
 ('small_1','',-1,.37),
 ('learn_net','small_net',1,.0021),
 ('seek','',1,.6),
 ('loss_move','loss_adapt',1,.0045),
 ('evidence_3','',1,.55),
 ('earnings_only','counsel_only',1,.000085),
 ('same_or_better','',1,.85),
 ('tickets_ideal3','tickets_3',1,.23),
]


def run(root,start,end):
    root.mkdir(exist_ok=True,parents=True)
    for j in range(start,end):
        data=trial(START+j,M)
        assert not any(data['bind_2'])
        np.savez_compressed(root/f'panel{j:02}.npz',**data)
        print(j,flush=True)


def score(root,dest):
    dest.mkdir(exist_ok=True,parents=True)
    rows={}
    for j in range(B):
        with np.load(root/f'panel{j:02}.npz') as x:
            for k in x.files:rows.setdefault(k,[]).append(x[k])
    a={k:np.stack(v).astype(float).mean(1) for k,v in rows.items()}
    write(dest/'panel_means.csv',[dict(key=k,mean=v.mean()) for k,v in a.items()])
    keep=sorted(a)
    write(dest/'panel_blocks.csv',[dict(block=j,**{k:a[k][j] for k in keep}) for j in range(B)])
    contrasts=[]
    c=student.ppf(1-.05/(2*len(TESTS)),B-1)
    for l,r,s,m in TESTS:
        v=a[l]-a.get(r,0.)
        g=v.mean()
        e=c*v.std(ddof=1)/np.sqrt(B)
        contrasts.append(dict(left=l,right=r or '-',direction='>' if s==1 else '<',
                              margin=m,mean=g,lower=g-e,upper=g+e,passed=int(s*g-e>s*m)))
    write(dest/'panel_tests.csv',contrasts)
    print(sum(v['passed'] for v in contrasts),'of',len(contrasts))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('task',choices=['run','score'])
    p.add_argument('root',type=Path)
    p.add_argument('--blocks',type=int,nargs=2,default=[0,B])
    p.add_argument('--dest',type=Path,default=Path(__file__).parent)
    a=p.parse_args()
    if a.task=='run':run(a.root,*a.blocks)
    else:score(a.root,a.dest)
