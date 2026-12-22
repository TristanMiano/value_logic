"""Can a buyer prefer a network that knows less of the present task?"""
from pathlib import Path
import numpy as np
import sys,time
from owner import sphere,random,triangle,roundtrip,course,Quotes,AXES,FEE,REPLAY,prepare,loss
from choice import judge,options


def transfer(hs,bank):
    # Every bidder starts at .90 x, with no dependence at all on y,z.
    # Before the market, one guaranteed lesson at a pure direction, same fee.
    j=hs[:,:3]
    tests=hs[:,3:]
    diag=(j*j).sum(2)
    response=np.einsum('bhd,btd->bht',j,tests)/np.maximum(diag,1.e-16)[...,None]
    old=.9*bank[:,0]
    # New cash rates in x,y,z. Independently test one at a time.
    delta=bank.T*np.array([-.4,.4,.4])[:,None]
    answer=old+delta
    offer=old+response*np.array([-.4,.4,.4])[None,:,None]
    after=loss(offer,answer).mean(2)
    before=loss(old,answer).mean(1)
    # marginal gross benefit of receiving one local correction, over not taking it.
    net=before[None,:]-after-FEE
    out={}
    for i,k in enumerate('xyz'):
        out[k+'_debit']=after[:,i]
        out[k+'_gain']=net[:,i]
        out[k+'_pay']=(net[:,i]>0.).astype(float)
        out[k+'_opt']=np.minimum(before[i],after[:,i]+FEE)
    # Seller knows the later role. Buyer can always refuse at the true price.
    out['novel']=(out['y_opt']+out['z_opt'])/2
    out['old']=out['x_opt']
    # Simple diagnostic. Approximate the signed response to changing one axis
    # using the 3 axis measurements and the population of all reference offers.
    lengths=np.sqrt(diag)
    out['ratio_y']=lengths[:,1]/np.maximum(lengths[:,0],1.e-8)
    out['ratio_z']=lengths[:,2]/np.maximum(lengths[:,0],1.e-8)
    out['spread']=np.linalg.norm(lengths-lengths.mean(1,keepdims=True),axis=1)/np.maximum(lengths.mean(1),1.e-8)
    # Linear probe, never used for choosing lessons.
    return out


def qualify(desk,layer=1):
    bank=sphere(random(747,851),512)
    h,r=desk.get(np.vstack((AXES,bank)),layer)
    out=transfer(h,bank)
    out['cal']=np.mean((r[:,3:]-.9*bank[:,0])**2,1)**.5
    out['base_y']=r[:,1]
    out['base_z']=r[:,2]
    return out


def summary(desk,layer=1):
    out=qualify(desk,layer)
    data={}
    for tag,anchor in [('real','learned'),('same',.9)]:
        opts=options(desk,anchor=anchor,layer=layer)
        for name,p in [('lo',.04),('middle',.20),('hi',.60),('late',.20)]:
            r=judge(opts,p,when='later' if name=='late' else 'now')
            data[tag,name]=r
            out.update({tag+'_'+name+'_'+k:v for k,v in r.items()})
        d=data[tag,'middle']
        out[tag+'_pair']=data[tag,'lo']['suppress']*d['support']
        out[tag+'_triple']=out[tag+'_pair']*data[tag,'hi']['purchased']
        out[tag+'_wait_gain']=d['total']-data[tag,'late']['total']
    # Half of clients need an unfamiliar one-job correction, half repeat the
    # original arithmetic after the seven signed trades.
    out['pool']=.50*(out['same_middle_total']+out['novel'])
    return out


if __name__=='__main__':
    names='cal ratio_y old novel same_middle_total pool real_pair real_triple same_pair same_triple'.split()
    print(*names)
    for field in sys.argv[1].split(','):
        for w in map(int,sys.argv[2].split(',')):
            desk=Quotes(prepare(range(48),w,field))
            for layer in (0,1):
                q=summary(desk,layer)
                print(field,w,layer,*['%.5f'%q[k].mean() for k in names],flush=True)
