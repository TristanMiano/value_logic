"""Bound a withheld comparison using only ticket exchanges along the ring."""
from ticket_graph import PARAM,SEEDS,Path,np,sys,solve,program


def audit(folder):
    for j in (6,7):
        k,q,way=PARAM[j]
        edge,w,t=program(k,q,way)
        v,p,_=solve(k,edge,w,t)
        B=np.eye(k)[edge[:,0]]-np.eye(k)[edge[:,1]]
        l=np.linalg.pinv((B.T*w)@B)
        b=np.eye(k)[2]-np.eye(k)[5]
        R=b@l@b
        assert abs(R-12)<1e-9
        target=b@v
        out=[]
        for seed in SEEDS:
            path=Path(folder)/'graph'/str(j)/f'{seed}.npz'
            with np.load(path,allow_pickle=False) as f:
                x=f['x']
            cert=np.sqrt(R*((x[:,:7]-p)**2@w))
            radius=np.sqrt(R*((x[:,:7].mean(0)-p)**2@w))
            assert (np.abs(x[:,-2]-target)<=cert+1e-9).all()
            seen=abs(x[:,-2].mean()-target)
            assert seen<=radius+1e-9
            out.append([radius,seen,(cert<abs(target)).mean(),radius<abs(target)])
        print(way,'R',R,'radius, actual error, item coverage, fit coverage')
        print(np.array(out).mean(0),np.max(out,0))


if __name__=='__main__':
    audit(sys.argv[1])
