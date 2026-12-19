"""Descriptive look inside the aggregate comparisons of study 40."""
from support import np,Path,table,sys


def run(root):
    rows=[]
    for w in [0,16,48]:
        with np.load(root/f'lesson_{w}.npz') as d:
            a=d['opening']
            z=d['archive']
            choices=d['accept'].astype(float)
            number=d['number']
            keys=d['keys']
        def endpoints(u):
            order=np.argsort(u,axis=-1,kind='stable')
            return np.sort(order[:,:,[0,-1]],axis=-1)
        shared=(endpoints(a)==endpoints(z)).all(-1)
        def net(p):
            return 24*(.25*p*choices[:,:,1]-.15*(1-p)*choices[:,:,0])+number*(.40*p-.45)
        x,y,b=net(0),net(1),net(.22)
        # Give a skeptic advance access to the same evaluation set when
        # choosing among all five tested classes taking at most one lesson.
        def gap(p):
            v=net(p)
            return v[:,:,7]-v[:,:,:5].max(-1)
        tests=np.stack([gap(p) for p in (0.,.22,.5,.78,1.)],axis=-1)
        def reprice(p):
            v=net(p)-.09*number
            return v[:,:,7]-v[:,:,:5].max(-1)
        price22,price78=reprice(.22),reprice(.78)
        for j,k in enumerate(keys):
            rows.append(dict(width=w,index=k,same=shared[j].sum(),fits=len(shared[j]),
                fee54_22=price22[j].mean(),fee54_78=price78[j].mean(),
                high0=(x[j,:,1]>x[j,:,0]).sum(),low1=(y[j,:,2]>y[j,:,0]).sum(),
                pair22=(b[j,:,7]>b[j,:,1]).sum(),free22=(b[j,:,7]>b[j,:,0]).sum(),
                shared_win=(tests[j,:,[1,3]].min(0)>1.e-6).sum(),
                **{f'gap{cut}':tests[j,:,i].mean() for i,cut in enumerate(('0','22','50','78','100'))}))
    table(root,'advance_cases',rows)


if __name__=='__main__':run(Path(sys.argv[1]))
