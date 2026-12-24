"""Development probes of sparse judgments. Codex (GPT-6)."""
from pre import *
from scipy.stats import spearmanr
def check():
    for w in [6,32]:
        keys=[([133301,k,0],[133301,k,1]) for k in range(48)]
        model,ix,ys=learner(keys,8,w,0.,1/256,[128,512,1024,2048,4096])
        for step,(h,l,a) in model.items():
            price=a[:,0]
            win=price>.25
            m=ix[:,:step*64]
            u0=(m==0).sum(1)
            z=(m<7).sum(1)
            vals=[u0,z]
            for x in h,l:
                diff=((x[:,::7]-x[:,:1])**2).sum(2)[:,1:]
                near=diff.min(axis=1)
                cnt=(diff<1e-10).sum(1)
                # Last readout can re-price through h or l even when decisions err.
                y=np.zeros(256)
                y[1:]=.8
                xt=x[:,::7]
                xt=xt-xt.mean(1,keepdims=True)
                yt=y-y.mean()
                t=xt.transpose(0,2,1)
                beta=np.linalg.solve(t@xt+1e-6*np.eye(w),(t@yt)[:,:,None])
                pred=(xt@beta)[:,:,0]+y.mean()
                vals.extend([(x[:,0]>0).sum(1),near,cnt,pred[:,0]])
            print(w,step,'still',win.sum(),'price',price.mean(),'allzero layer',(l[:,0].max(1)==0).sum())
            if win.any():print('buy',np.round([v[win].mean() for v in vals],4))
            if (~win).any(): print('pass',np.round([v[~win].mean() for v in vals],4))
if __name__=='__main__':check()
