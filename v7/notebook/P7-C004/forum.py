"""Choose a teaching institution conditional on a single physical bit."""
from chamber import *
from itertools import product

STAT=('bid','gain','paid','cost','return','subject','expected','follow','transfer','full',
      'clairvoyant','arrive','choice','base','negative','positive','neutral',
      'strong','sensitivity','pooled','extra','distinct','fit','news','best')
MONEY=(0.,.00025,.001,.003)


def choose(v,eligible):
    q=eligible[int(v[eligible].argmax())]
    return int(q)


def evaluate(calibration,students,stage,menu,p,track,fee,storage=0.):
    # One appointment for all clients. Estimate arms and their
    # conditional values on independent pilot worlds only.
    train,seen=calibration
    raw,detect=students
    eligible=menus(menu)
    bill=np.zeros(len(BANK))
    bill[10:15]=storage
    y=train[:,:,stage,0].mean(-1)-bill
    x=raw[:,:,stage,0].mean(-1)-bill
    weight=np.array([1.-p,p])
    mix=(weight[:,None]*y.mean(0)).sum(0)
    constant=choose(mix,eligible)
    # A positive response is a logical exclusion of ordinary play in
    # this menu of worlds. A negative response need not be conclusive.
    success=seen[:,track]
    yes=p*(success[:,None]*y[:,1]).mean(0)
    no=mix-yes
    active=choose(yes,eligible)
    normal=choose(no,eligible)
    fair=yes[active]+no[normal]-mix[constant]
    assert fair>=-1.e-9
    buy=float(fair>fee+1.e-12)
    p0,p1=[choose(g,eligible) for g in y.mean(0)]
    view=detect[:,track]
    annual=(weight[:,None]*x).sum(1)
    stand=annual[:,constant]
    info=(1.-p)*x[:,0,normal]+p*((1.-view)*x[:,1,normal]+view*x[:,1,active])
    oracle=(1.-p)*x[:,0,p0]+p*x[:,1,p1]
    # Full information about the sample mean, without assuming
    # recognition of the true distribution.
    ex=np.sum(weight*x[:,:,eligible].max(-1),1)
    # Compare free delay of appointment until the 128 client examples
    # can be used to select and then refit the winner on the same 128.
    cross=raw[:,:,stage,1].mean(-1)-bill
    who=eligible[cross[:,:,eligible].argmax(-1)]
    wait=(weight*np.take_along_axis(x,who[:,:,None],axis=2)[:,:,0]).sum(-1)
    pooled=(weight*x[:,:,10]).sum(1)
    extra=annual[:,5]-annual[:,0]
    value=buy*(info-stand-fee)
    full=stand+value
    items=[fair,info-stand,buy,fee*buy,value,stand,full,wait,full-wait,oracle,
           ex,info,full-pooled,constant,normal,active,p0,p1,
           view,pooled,extra,normal!=active,oracle-stand,info-stand-fee,
           annual[:,eligible].max(1)]
    assert len(items)==len(STAT)
    return np.stack(np.broadcast_arrays(*items),-1)


def simulate(work,n,train,exams):
    calibration=loadsets(work,n,train)
    observations=loadsets(work,n,exams)
    for z,d in [calibration,observations]:
        assert np.isfinite(z).all() and ((d>=0)&(d<=1)).all()
    return calibration,observations


def groups(cal,obs):
    reps={}
    for h,m,p,i in product(range(2),range(len(COMPANIES)),ODDS,range(len(TRACKS))):
        a=evaluate(cal,obs,h,m,p,i,0.)
        for fee in MONEY:
            b=a.copy()
            # Choice of policies after the bit is independent of the fee
            # that the school had to pay before seeing it.
            accept=(b[:,0]>fee+1.e-12).astype(float)
            b[:,2]=accept
            b[:,3]=fee*accept
            b[:,4]=accept*(b[:,1]-fee)
            b[:,6]=b[:,5]+b[:,4]
            b[:,8]=b[:,6]-b[:,7]
            b[:,12]=b[:,6]-b[:,19]
            b[:,23]=b[:,1]-fee
            reps[h,m,p,i,fee]=b
    return reps


if __name__=='__main__':
    for n in (8,12):
        v=loadsets(Path(sys.argv[1]),n,range(1,4))
        for stage,menu in product(range(2),range(4)):
            q=evaluate(v,v,stage,menu,.25,TRACKS.index(('language','detect')),.00025)
            print(n,stage,menu,np.round(1000*q.mean(0)[[0,1,4,5,6,7,9]],2))
