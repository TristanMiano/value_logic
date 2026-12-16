from recall import *

def run(folder,i):
    school=SCHOOLS[i]
    base=Path(folder)/school
    base.mkdir(parents=True,exist_ok=True)
    for seed in SEEDLIST:
        path=base/f'{seed}.npz'
        if path.exists():
            continue
        net=fit_extended(seed,school)
        m,t,s=evaluate(net,panel(seed),'one' if school.endswith('one') else 'two')
        v=tree(net,school)
        assert all(np.isfinite(a).all() for a in (m,t,s,v))
        tmp=path.with_suffix('.tmp.npz')
        np.savez(tmp,m=m,t=t,s=s,v=v,**{k:p.numpy() for k,p in net.state_dict().items()})
        tmp.replace(path)
        print(school, seed,flush=True)


def measure(folder):
    out=[]
    for school in SCHOOLS:
        rows=[]
        for seed in SEEDLIST:
            with np.load(Path(folder)/school/f'{seed}.npz') as f:
                rows.append([f[key] for key in 'mtsv'])
        out.append([np.stack(a) for a in zip(*rows)])
    return [np.stack(a) for a in zip(*out)]


def report(folder):
    m,t,s,v=measure(folder)
    for i,school in enumerate(SCHOOLS):
        print(school,'cross',t[i].mean(0).round(5))
        print('complete per mark',m[i,:,:,:,1].mean(0).round(4))
        print('short uncertain',s[i].mean(0).round(5))
        print('tree',v[i].mean(0).round(5))
        print('all histories A', (v[i,:,:,1]==1).sum(0))
        print('all up to depth A',(np.minimum.accumulate(v[i,:,:,1],axis=1)==1).sum(0))
    tests=[t[1,:,2]-t[0,:,2],t[1,:,3]-t[3,:,3],t[1,:,4]-t[2,:,4],
           v[1,:,6,1]-v[2,:,6,1],v[1,:,6,1]-v[3,:,6,1],
           v[1,:,6,1]-.8,t[2,:,2]-t[0,:,2]]
    for j,a in enumerate(tests):
        print('test',j+1,ci(a,.05/7,5),boot(a,alpha=.05/7).round(5),wilson(a>0))
    return m,t,s,v


if __name__=='__main__':
    if len(sys.argv)>2:
        run(sys.argv[1],int(sys.argv[2]))
    else:
        report(sys.argv[1])
