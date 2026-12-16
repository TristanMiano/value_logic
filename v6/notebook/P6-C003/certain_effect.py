"""Post hoc. Effects of having both pressure and overlap, and active versus inert reversals."""
from certain_run import *


def report_effect(folder):
    m,t,s=[np.stack(x)[:,:,-1] for x in zip(*(files(folder,a) for a in ARMS))]
    for j in [1,2,3,4]:
        x=t[3,:,j]-t[2,:,j]-t[1,:,j]+t[0,:,j]
        print(CROSS[j],ci(x,digits=5),wilson(x>0))
    for i,a in enumerate(ARMS):
        v=m[i]
        active=(v[:,1,0,1]+v[:,2,1,1])/2
        inert=(v[:,2,0,1]+v[:,1,1,1])/2
        for name,indices in [('single',[1,2]),('mixed',[5,6]),('triple',[7,8])]:
            z=v[:,indices,:,:].mean((1,2))
            print(a,name,z.mean(0).round(4),'raw minus supplied cents',ci(z[:,2]-z[:,5],digits=5))
        print(a,'active inert',ci(active,digits=5),ci(inert,digits=5))
    return m,t,s


if __name__=='__main__':
    report_effect(sys.argv[1])
