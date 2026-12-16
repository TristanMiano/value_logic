"""Secondary, finite-population estimates. One certificate per trained net."""
from auction_report import data,np,ARMS,DEPTHS,ci,sys
from scipy.special import xlogy


def security(a,A):
    err=np.minimum(1-a,.75)
    return np.maximum(0,(xlogy(err,err/3)+xlogy(1-err,1-err)-np.log(A))/np.log(2))


def examine(folder):
    a,t,z=data(folder)
    for i,arm in enumerate(ARMS):
        q=t[i,:,-1,0].mean(1)
        f=q[:,:,0]
        p=a[i,:,-1,0,2]
        m=security(f,p[:,None])
        g=f>p[:,None]
        print(arm,'depths',DEPTHS)
        print('positive gaps',g.sum(0),'bits',m.mean(0).round(4),'min',m.min(0).round(4))
        print('4 vs current',ci(f[:,0]-p,digits=4),'8 vs current',ci(f[:,4]-p,digits=4))
        print('8 vs probe',ci(f[:,4]-a[i,:,-1,0,3],digits=4),'8 vs nearest',
              ci(f[:,4]-a[i,:,-1,0,4],digits=4))


if __name__=='__main__':
    examine(sys.argv[1])
