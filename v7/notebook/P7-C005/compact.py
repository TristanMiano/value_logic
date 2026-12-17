"""Before prices are known, compare the alternatives each firm can actually buy."""
import numpy as np
def vote(z,cost=.5,free=False,cheap=False,delegate=False):
    # z: world, reserve, role, metric, design
    own=np.stack([z[:,:,j,:,1+j] for j in range(2)],axis=2)-cost
    common=z[...,5]-cost/2
    if cheap:common=z[...,0]-cost/2
    outside=np.stack([np.zeros_like(common),own,z[...,0]-cost,z[...,9]-(1 if delegate else 10)*cost],axis=-1)
    if free:
        outside=np.concatenate([outside,z[...,0,None]],axis=-1)
    choice=outside[...,0,:].argmax(-1)
    priv=np.take_along_axis(outside,choice[...,None,None],axis=-1)[...,0]
    want=common[...,0]>priv[...,0]+1.e-10
    both=want.all(-1)
    net=common[...,1]-priv[...,1]
    return both,net,want,choice
