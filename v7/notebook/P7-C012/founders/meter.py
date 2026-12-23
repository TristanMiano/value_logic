"""P7-C012 · Codex (GPT-6). Meter trials, registered contrasts and export."""
from dial import change,initialize,contracts,deepcopy,np
from study import write,student,Path,argparse

START=4701032
B=24
M=20

def one(seed):
    x=contracts(seed,M)
    out={}
    for bonus,taste in [(0.,'no'),(.2,'yes')]:
        for form in ['plain','bias','smooth']:
            z=initialize(seed+5000,x,bonus,form)
            for k in (['ordinary','wide','cross','small','binary']+(['proportional'] if bonus else [])
                      if form=='plain' else ['wide','cross']):
                r=change(deepcopy(z),k)
                if form=='plain' and k=='cross' and bonus:assert r['err'].min()>.15554
                out.update({f'{taste}_{form}_{k}_{key}':v for key,v in r.items()})
    for k in ['match','clean','flip','large','paid']:
        a,b=[out[f'{c}_plain_wide_{k}'] for c in ['no','yes']]
        out[f'both_{k}']=a*b
        out[f'differ_{k}']=abs(a-b)
    null=out['no_plain_wide_low']
    alt=out['yes_plain_wide_low']
    out['paired_up']=(alt>null).astype(float)
    out['low_distance']=abs(alt-null)
    out['paired_recovered']=out['no_plain_binary_recover']*out['yes_plain_binary_recover']
    return out


TESTS=[
    ('no_plain_wide_match','',1,.81),
    ('yes_plain_wide_match','',1,.67),
    ('both_match','',1,.62),
    ('differ_paid','',-1,.16),
    ('differ_large','',-1,.13),
    ('no_plain_ordinary_paid','no_plain_wide_paid',1,.77),
    ('yes_plain_small_low_ok','yes_plain_wide_low_ok',1,.72),
    ('yes_plain_proportional_low_ok','yes_plain_wide_low_ok',1,.70),
    ('yes_plain_wide_match','yes_bias_wide_match',1,.35),
    ('no_bias_wide_match','',1,.20),
    ('no_smooth_wide_match','',1,.32),
    ('yes_smooth_wide_low_ok','yes_plain_wide_low_ok',1,.67),
    ('yes_bias_cross_recover','yes_plain_cross_recover',1,.40),
    ('no_bias_cross_recover','no_bias_wide_recover',1,.27),
    ('paired_recovered','',1,.95),
]


def run(root,start,end):
    root.mkdir(exist_ok=True,parents=True)
    for j in range(start,end):
        np.savez_compressed(root/f'dial{j:02}.npz',**one(START+j))
        print(j,flush=True)


def score(root,dest):
    dest.mkdir(exist_ok=True,parents=True)
    rows={}
    for j in range(B):
        with np.load(root/f'dial{j:02}.npz') as x:
            for k in x.files:rows.setdefault(k,[]).append(x[k])
    a={k:np.stack(v).mean(1) for k,v in rows.items()}
    write(dest/'meter_means.csv',[dict(key=k,mean=v.mean()) for k,v in a.items()])
    keep=sorted({k for t in TESTS for k in t[:2] if k})
    write(dest/'meter_blocks.csv',[dict(block=j,**{k:a[k][j] for k in keep}) for j in range(B)])
    contrasts=[]
    c=student.ppf(1-.05/(2*len(TESTS)),B-1)
    for l,r,s,m in TESTS:
        v=a[l]-a.get(r,0.)
        g=v.mean()
        e=c*v.std(ddof=1)/np.sqrt(B)
        contrasts.append(dict(left=l,right=r or '-',direction='>' if s==1 else '<',
                              margin=m,mean=g,lower=g-e,upper=g+e,passed=int(s*g-e>s*m)))
    write(dest/'meter_tests.csv',contrasts)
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
