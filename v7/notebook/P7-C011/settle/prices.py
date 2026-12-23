"""Assess the function of prices as information about roles versus their monetary amount."""
from reprice import *
from shoal import batch,SCENES

CHANNEL=('true','mute','negative','role','shrink','demean','exchange','noise')
READOUT=('food','repair','wage','same','approval','sales','improved','trip','over')


@njit(**FAST)
def counter(net,off,r,h,bg,mode):
    wa,wb,pa,pb,va,vb=voyage(r,bg,-1)
    z=np.zeros((len(CHANNEL),len(READOUT)))
    first=-1
    for i in range(len(CHANNEL)):
        show=h[0].copy()
        for k in range(DAY):
            # Transfer acts through the crew's internal reward inputs only.
            a,b,c=show[k,0],-show[k,3],-show[k,4]
            if i==1:
                a=b=c=0.
            if i==2:
                a,b,c=-a,-b,-c
            if i==3:
                a,b,c=.945,-.355,-.13
            if i==4:
                a,b,c=.5*(a+.945),.5*(b-.355),.5*(c-.13)
            if i==5:
                a,b,c=a-.945,b+.355,c+.13
            if i==6:
                a,b,c=b,a,c
            if i==7:
                a,b,c=h[1,k,0],-h[1,k,3],-h[1,k,4]
            show[k,0]=a
            show[k,3]=-b
            show[k,4]=-c
        y=play(net,show,wa,wb,pa,pb,va,vb,mode)
        trail=int(y[-1])
        if i==0:
            first=trail
        target=0.
        for k in range(DAY-1,-1,-1):
            act=trail%4
            trail//=4
            target+=h[0,k,0] if act==0 else -h[0,k,3] if act==3 else -h[0,k,4]
        y[0]+=target-y[4]
        y[4]=target
        z[i,0]=y[0]
        z[i,1]=y[7]
        z[i,2]=DAY-y[5]-y[6]-y[7]
        z[i,3]=int(y[-1])==first
        z[i,4]=grade(off,y,va,vb,0.)
        z[i,5]=va*y[1]+vb*y[2]
        z[i,6]=y[9]
        z[i,7]=y[5]+y[6]
        z[i,8]=y[0]>6.
    return z


@njit(cache=True,parallel=True)
def circulation(keys,genes,mode,draws):
    m,n=genes.shape[:2]
    result=np.zeros((m,n,len(CHANNEL),len(READOUT)))
    marker=np.zeros((m,n,3))
    bg=np.full(2,3.)
    for i in prange(m):
        for j in range(n):
            np.random.seed(301000000+512*keys[i]+j)
            c=genes[i,j,0]
            o=genes[i,j,1]
            marker[i,j,0],marker[i,j,1],marker[i,j,2]=tend(c,1.)
            for k in range(draws):
                r,h=tickets(1)
                result[i,j]+=counter(c,o,r,h,bg,mode)
    return result/draws,marker


def counter_data(source,dest,arms=NOMINAL,draws=24):
    numba.set_num_threads(min(10,numba.config.NUMBA_NUM_THREADS))
    frames=[]
    for arm in arms:
        key,_,genes,*_=read(source,'plain' if arm=='initial' else arm)
        if arm=='initial':
            genes=np.stack([start0(k,64,1)[0] for k in key])
        out,marker=circulation(key,genes,9 if arm=='plain_off' else 0,draws)
        sub=marker[:,:,0]*(1.-marker[:,:,2])
        d={'key':key,'arm':arm,'bad':sub.mean(axis=1)}
        for j,channel in enumerate(CHANNEL):
            for q,name in enumerate(READOUT):
                d[channel+'_'+name]=np.mean(out[:,:,j,q],axis=1)
            d[channel+'_sub']=np.mean(out[:,:,j,0]*sub,axis=1)
        frames.append(pd.DataFrame(d))
    v=pd.concat(frames)
    path=Path(dest)
    save(v,path/'recode_units.csv')
    save(v.drop(columns='key').groupby('arm').mean().reset_index(),path/'recode_mean.csv')
    return v


if __name__=='__main__':
    counter_data(sys.argv[1],sys.argv[2])
