"""Can owners agree which never-used power matters? First 64 blocks propose, last 64 price."""
from standby import *


def summary(src):
    x=np.load(src/'families.npz')
    g,u,_=x['g'].astype(float)
    v,z,m=levels(g,roles()['clear'],u,roles()['duty'],prob(PROBS))
    for tag,w in [('seen',v),('over',1.35*z),('facts',m)]:
        effects=np.concatenate([run(z[i:i+256],w[i:i+256],16) for i in range(0,len(g),256)],axis=2)
        for j,h in [(1,2),(2,3),(5,12)]:
            for kind,sign in [('protect',-1.),('drop',1.)]:
                # Each user gets at most one change to the default. Test the sign
                # at a specified deletion, conditional on that share being unused.
                p=effects[:,j]*sign
                proposal=np.maximum(p[:,:2048]-1e-5,0.).mean(axis=1)
                i=proposal.argmax()
                eval_=p[:,2048:]
                later=eval_[i]
                best=eval_.max(axis=0)
                gain=(later>1.e-5).mean()
                cap=(best>1.e-5).mean()
                pre=np.maximum(later-1e-5,0.).mean()
                post=np.maximum(best-1e-5,0.).mean()
                yield dict(rule=tag,jobs=h,action=kind,pick=i+1,avg=proposal[i],fixed=gain,owner=cap,
                    fixed_net=pre,owner_net=post,other_side=(later< -1e-5).mean(),
                    active=(abs(later)>1.e-5).mean(),amount=post-pre)


if __name__=='__main__':
    src,out=map(Path,sys.argv[1:])
    d=pd.DataFrame(summary(src))
    print(d[['rule','jobs','action','pick','fixed','owner','fixed_net','owner_net','other_side']].round(8).to_string(index=False))
    d.to_csv(out/'common.csv',index=False,lineterminator='\n',float_format='%.12g')
