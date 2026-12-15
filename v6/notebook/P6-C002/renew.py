"""Which archived judgment should be bought again?"""
from positions import train_role,calibrate
from resale_test import *
from office_summary import load,interval
START,END=823101,823165
FEE=.004


@torch.no_grad()
def choose(m,seed,trained,n=1024):
    e=np.eye(2)
    sure=np.ones_like(e)
    def op(a,b):
        return pair(m,a,b,np.tile(TABLES['AND'],(len(a),1)))
    flags=calibrate(m)
    v=op(enter(m,e),enter(m,sure))
    compare=price(m,op(v[[0,0]],v),)[:,MID]
    # Deployment decisions are taken for this supplier before seeing the book.
    action=int(np.argmin(flags))+1 if min(flags)<.125 else 0
    side=2 if trained=='left' else 1
    alt=side*int(compare[0]-compare[1]<.125)
    x,y,c,d,q,r,w,blind=exposures(np.random.default_rng(seed+9827),n)
    l,t=op(enter(m,x),enter(m,y)),op(enter(m,c),enter(m,d))
    def buy(a,b):
        return value(price(m,op(a,b)),w)
    both=buy(l,t)
    new_l=buy(enter(m,q),t)
    new_r=buy(l,enter(m,r))
    cash=np.array([both,new_l-FEE,new_r-FEE])
    a,b=flags
    i,j=compare
    return dict(seed=seed,arm=trained,left=a,right=b,same=i,opposite=j,
                action=action,other=alt,side=side,
                fresh_l=new_l,fresh_r=new_r,none=both,always=cash[side],
                alarm=cash[action],check=cash[alt],best=cash.max(),
                wrong=cash[3-action] if action else both,
                both=buy(enter(m,q),enter(m,r))-2*FEE,
                optimal=value(w,w),blind=value(blind,w))


def report(folder):
    rows=[]
    for seed in range(START,END):
        rows+=load(folder/f'renew{seed}.csv')
    assert [r['seed'] for r in rows]==list(range(START,END))
    output(Path('renew.csv'),rows)
    v={k:np.array([r[k] for r in rows]) for k in rows[0] if k not in ('arm','seed')}
    tests=[
        ('keep',v['alarm']-v['none'],.0005),
        ('buy',v['alarm']-v['always'],.0005),
        ('which',v['alarm']-v['wrong'],.001),
        ('close',v['alarm']-v['best'],-.001),
        ('saving',1.*(v['action']==0),.3)]
    for name,t,cut in tests:
        m,l,h=interval(t,len(tests),name=='saving')
        print(name,*np.round([m,l,h],7),'PASS' if l>cut else 'MISS')
    print('known alternative',interval(v['alarm']-v['check']))
    for a in [np.ones(len(rows),bool),v['action']==0,v['action']>0,v['side']==1,v['side']==2]:
        print(sum(a),sum(a&(v['other']>0)),sum(a&(v['always']>v['none'])),
              sum(a&(v['action']>0)&(v['side']!=v['action'])))
        for k in ('none','always','alarm','check','wrong','both','best','optimal','blind'):
            print(k,round(v[k][a].mean(),7),end=' ')
        print()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('folder',type=Path)
    p.add_argument('--start',type=int,default=START)
    p.add_argument('--end',type=int,default=END)
    p.add_argument('--report',action='store_true')
    p.add_argument('--pilot',action='store_true')
    args=p.parse_args()
    if args.pilot:
        for arm in ('left','right'):
            print(choose(train_role(3972,arm,2),3972,arm,8))
    elif args.report:
        report(args.folder)
    else:
        args.folder.mkdir(parents=True,exist_ok=True)
        for seed in range(args.start,args.end):
            f=args.folder/f'renew{seed}.csv'
            if f.is_file():
                continue
            kind=('left','right')[np.random.default_rng(seed+135512).integers(2)]
            row=choose(train_role(seed,kind),seed,kind)
            output(f,[row])
            print('finished',seed,flush=True)
