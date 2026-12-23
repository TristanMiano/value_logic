"""P7-C012 · Codex (GPT-6). Learning from three advisers with no constant teacher."""
from council import test, np
from mixed import write, argparse, Path, student

START=37892108
B,M=32,32
TESTS=[
 ('s_align','',-1,.000145),
 ('s_sharp','',-1,.000145),
 ('s_direct','s_sharp',1,.00074),
 ('s_pairs','s_align',1,.0004),
 ('s_uncentered','s_align',1,.00027),
 ('s_average','s_align',1,.00125),
 ('retrospective','s_align',1,.0017),
 ('beat_all','',1,.925),
 ('coincident','',1,.32),
 ('s_align','o_align',-1,.00003),
 ('s_align','records',-1,.00003),
 ('gain_s_align','gain_s_single',1,.00160),
 ('buy_s_align','',1,.84),
 ('gain_s_sharp','gain_s_direct',1,.0004),
 ('fixed_sign','',1,.58),
 ('c_align','u_align',1,.0042),
 ('i_align','s_align',1,.00009),
 ('i_align','',-1,.00040),
 ('buy_i_sharp','',1,.73),
]
def run(root,start,end):
    root.mkdir(exist_ok=True,parents=True)
    for j in range(start,end):
        data=test(START+j,M)
        np.savez_compressed(root/f'council{j:02}.npz',**data)
        print(j,flush=True)


def score(root,dest):
    dest.mkdir(exist_ok=True,parents=True)
    rows={}
    for j in range(B):
        with np.load(root/f'council{j:02}.npz') as x:
            for k in x.files:rows.setdefault(k,[]).append(x[k])
    a={k:np.stack(v).astype(float).mean(1) for k,v in rows.items()}
    write(dest/'council_means.csv',[dict(key=k,mean=v.mean()) for k,v in a.items()])
    keep=sorted(a)
    write(dest/'council_blocks.csv',[dict(block=j,**{k:a[k][j] for k in keep}) for j in range(B)])
    contrasts=[]
    c=student.ppf(1-.05/(2*len(TESTS)),B-1)
    for l,r,s,m in TESTS:
        v=a[l]-a.get(r,0.)
        g=v.mean()
        e=c*v.std(ddof=1)/np.sqrt(B)
        contrasts.append(dict(left=l,right=r or '-',direction='>' if s==1 else '<',
                              margin=m,mean=g,lower=g-e,upper=g+e,passed=int(s*g-e>s*m)))
    write(dest/'council_tests.csv',contrasts)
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
