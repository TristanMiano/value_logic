"""Independently change historical information and the authority judging a revision."""
from control import *

LEVELS=[0,8,64,512,16384]


def feedback(keys):
    # Explicitly subtract in float64 before conversion. Only target differences
    # are used. The monetary comparisons need not contain the bonus at all.
    people=[]
    for k in keys:
        x,c=rectangles(k,0.,'joint')
        xp,z=rectangles(k,.25,'joint')
        assert np.array_equal(x,xp)
        edge=c[:,[0,2]]-c[:,[1,3]]
        plain=c[:,[0,1]]-c[:,[3,2]]
        plus=z[:,[0,1]]-z[:,[3,2]]
        assert np.max(np.abs(edge-(z[:,[0,2]]-z[:,[1,3]])))<1.e-12
        people.append((x,edge,plain,plus))
    x,edge,plain,plus=[ten(np.stack(q)) for q in zip(*people)]
    schedule=np.stack([random(int(k),1251).integers(x.shape[1],size=(512,32),
                                      dtype=np.int64) for k in keys],1)
    order=np.stack([random(int(k),1252).permutation(512*32).reshape(512,32)
                    for k in keys],1)
    return x,edge,[plain,plus],*[torch.as_tensor(q,device=DEVICE) for q in (schedule,order)]


def branch(parent,data,bonus,k):
    x,edge,diagonal,schedule,order=data
    ids=torch.arange(len(x),device=DEVICE)[:,None]
    pars=[item.detach().clone().requires_grad_() for item in parent]
    opt=torch.optim.Adam(pars,lr=.002,fused=DEVICE=='cuda')
    for step in range(512):
        opt.zero_grad(set_to_none=True)
        at=schedule[step]
        y=forward(x[ids,at].flatten(1,2),pars).view(len(x),-1,4)
        err=y[:,:,[0,2]]-y[:,:,[1,3]]-edge[ids,at]
        dx=y[:,:,[0,1]]-y[:,:,[3,2]]-diagonal[bonus][ids,at]
        loss=torch.where((order[step]<k)[...,None],dx,err)
        loss.square().mean((1,2)).sum().backward()
        opt.step()
    return pars


def run(out,keys):
    scripts=course(np.arange(len(keys))*4+2)
    data=feedback(keys)
    rows=[]
    state={}
    def keep(old,k,s,p):
        r=assess(p,'joint',scripts)
        state[old,k,s]=r
        rows.append(dict(old=old,n=k,grade=s,**{j:v.mean() for j,v in r.items()},
                         above=np.mean(r['premium']>.075)))
    for old,law in enumerate([Law(mix=0.,free=1.),Law(crossed=True,free=1.,person=.25)]):
        init=training(keys,64,law,'joint')
        keep(old,-1,-1,init)
        for k in LEVELS:
            for s in range(2):
                if k==0 and s==1:
                    state[old,k,1]=state[old,k,0]
                    continue
                p=branch(init,data,s,k)
                keep(old,k,s,p)
            print(old,k,flush=True)
    table(out,'replacement',rows)
    def price(i,n,g):
        return state[i,n,g]['premium']
    def gap(i,n):
        return price(i,n,1)-price(i,n,0)
    n=LEVELS[-1]
    tests=[('shortcut',(~state[0,-1,-1]['correct'])&state[1,-1,-1]['correct'],'>',.80,True)]
    curves=[]
    for a in LEVELS:
        shift=(gap(0,a)+gap(1,a))/2
        changes=np.mean([(price(i,a,1)>.075)!=(price(i,a,0)>.075) for i in (0,1)],0)
        historical=np.mean([(price(i,a,g)>.075)==i for g in (0,1) for i in (0,1)],0)
        follows=np.mean([(price(i,a,g)>.075)==g for g in (0,1) for i in (0,1)],0)
        curves.append(dict(n=a,effect=shift.mean(),reversed=changes.mean(),
                        past=historical.mean(),new=follows.mean()))
        if a in [8,512]:
            tests.append(('dose_'+str(a),shift,'<' if a==8 else '>',.035 if a==8 else .075))
    for i in (0,1):
        tests.append(('grade_'+str(i),gap(i,n),'>',.11))
        change=price(1,n,i)-price(0,n,i)
        tests.append(('old_low_'+str(i),change,'>',-.02))
        tests.append(('old_high_'+str(i),change,'<',.02))
    tests+=[('contrary',changes,'>',.80),('accuracy',historical,'<',.65)]
    table(out,'path',curves)
    grade(out,'grader',tests,keys)


if __name__=='__main__':
    run(sys.argv[1],np.arange(93800,93928))
