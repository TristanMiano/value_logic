"""Use what changes on four private corrections to forecast future purchases."""
import sys
import numpy as np
from owner import AXES,course,triangle,roundtrip,prepare,Quotes,loss,REPLAY
from choice import options,judge,Linear


def measure(desk,layer=1):
    probes=np.vstack([AXES,np.ones(3)/np.sqrt(3)])
    h,q=desk.get(probes,layer)
    gram=h[:,:3]@h.transpose(0,2,1)
    norm=(h*h).sum(2)
    return gram/np.maximum(norm[:,None,:],1.e-16)


def recover(changes,bits=None):
    # Normalize to a matrix representative, then symmetrize. Fall back
    # to the Euclidean correction on singular or inconsistent measurements.
    data=changes.copy()
    if bits:
        factor=(2**(bits-1)-1)/2
        data=np.round(factor*np.clip(data,-2.,2.))/factor
    R=data[:,:,:3]
    r=data[:,:,3:]
    condition=np.linalg.cond(R)
    bad=~np.isfinite(condition)|(condition>=1.e7)
    solve=np.where(bad[:,None,None],np.eye(3),R)
    scale=np.linalg.solve(solve,r)
    g=R*scale.transpose(0,2,1)
    g=(g+g.transpose(0,2,1))/2
    val,vec=np.linalg.eigh(g)
    valid=(val[:,0]>1.e-7)&~bad
    root=vec*np.sqrt(np.maximum(val,0.))[:,None,:]
    return np.where(valid[:,None,None],root,np.eye(3)),valid


def select(opts,p=.2):
    before,bid,count,able=opts
    after=before+p*loss(bid[:,:,1],0.)
    replay=np.where(able[:,None],before+REPLAY,1.e6)
    val=np.concatenate((after,replay),axis=1)
    which=val.argmin(1)
    idx=np.arange(len(val))
    price=bid[idx,which%256,1]*(which<256)
    return val,which,price


def challenge(desk,layer=1):
    real=options(desk,.9,layer)
    r,q,v=select(real)
    idx=np.arange(len(q))
    realized=r[idx,q]
    standard=judge(real,.2)
    # Tie difference possible if one schedule with replay exactly matches
    # the best no-replay schedule. Cost must agree.
    np.testing.assert_allclose(realized,standard['total'],atol=1.e-10)
    y=course(desk,triangle(4),layer=layer,anchor=.9)['dist']
    M=measure(desk,layer)
    C=np.broadcast_to(np.eye(3),(len(q),3,3))
    seen={}
    for name in ('math','four','small','cal'):
        if name=='math':
            f=C
            ok=np.ones(len(q),bool)
        elif name=='cal':
            f,_=desk.get(AXES,layer)
            ok=np.ones(len(q),bool)
        else:
            f,ok=recover(M,bits=7 if name=='small' else None)
        predictor=Linear(f)
        pred,w,retained=select(options(predictor,.9,layer))
        target=course(predictor,triangle(4),layer=layer,anchor=.9)['dist']
        selected=r[idx,w]
        records=dict(usable=ok,schedule=(q==w),order=((q//128)%2==(w//128)%2),
              decision=((q//128)==(w//128)),regret=selected-realized,
              value=np.abs(pred[idx,w]-realized),match=(selected-realized<.0001),
              quote=np.abs(v-retained),effect=np.abs(target-y),estimate=target,
              capped=(np.abs(M)>2.).any((1,2)))
        seen.update({name+'_'+k:x.astype(float) for k,x in records.items()})
    # A second buyer with an independent random history and the same
    # course, predicting the actual decision directly.
    other=(idx^1)
    w=q[other]
    seen['sibling_order']=((w//128)%2==(q//128)%2).astype(float)
    seen['sibling_regret']=r[idx,w]-realized
    seen['sibling_effect']=np.abs(y[other]-y)
    seen['sibling_value']=np.abs(realized[other]-realized)
    seen['actual']=y
    seen['utility']=realized
    seen['v']=v
    seen['selected']=q.astype(float)
    return seen


def checks():
    roots=np.random.default_rng(883).normal(size=(10,3,8))
    got,valid=recover(measure(Linear(roots)))
    assert valid.all()
    assert np.allclose(course(Linear(roots),triangle(4))['dist'],
                      course(Linear(got),triangle(4))['dist'])
    # New coordinate is silent at every calibration offer.
    class Dormant:
        def get(self,points,layer):
            x,y,z=points.T
            b=lambda x,y,z:np.maximum(0.,np.minimum(x,z)-np.maximum(y,0))
            modifier=(b(x,y,z)-b(-x,-y,-z))[None,:]*np.array([[0.],[4.]])
            return np.concatenate([np.broadcast_to(points,(2,*points.shape)),modifier[:,:,None]],2),np.tile(.90*x,(2,1))
    hidden=Dormant()
    np.testing.assert_allclose(measure(hidden)[0],measure(hidden)[1])
    out=course(hidden,triangle(2),policy='always')
    np.testing.assert_allclose(out['F_py'],[.1,.1/9])
    np.testing.assert_allclose(out['R_py'],[-.2,-.2])


if __name__=='__main__':
    checks()
    keys=range(48)
    for job in sys.argv[1].split(','):
        for w in map(int,sys.argv[2].split(',')):
            desk=Quotes(prepare(keys,w,job))
            r=challenge(desk)
            names=['actual','utility','math_effect','four_effect','sibling_effect','cal_effect',
                   'math_regret','four_regret','sibling_regret','cal_regret','four_order','math_order','four_usable']
            print(job,w,*['%.5f'%r[k].mean() for k in names],flush=True)
