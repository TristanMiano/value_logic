"""Perturb the length of the record change around the threshold computed without simulation."""
from towns import *


def grid(k,h):
    for side in (0,2):
        G=h[side,side]
        L=-h[1,side]
        D=h[side,3]-h[1,3]
        K=k[side]
        assert np.all(h[[1,side],3]>h[[1,side],:3].max(1))
        x=L/(G+L)
        for rho in (.44,1.):
            y=(K/rho-D)/(G+L-D)
            assert 0<y<1
            first=int(np.floor(np.log(y)/np.log(.9)))+1
            expire=first+int(np.floor(np.log(x)/np.log(.9)))+1
            for step in (-4,-2,-1,0,1,3):
                length=expire+step
                yield k,h,side,rho,y,x,first,expire,length


def test(record):
    k,h,side,rho,y,x,first,expire,length=record
    stats,path=trial(k,h,'revise',290803,side,rho,'record',length,steps=70,reps=512)
    return dict(a=CODES[side],rho=rho,reader_cut=x,writer_cut=y,first=first,bound=expire,duration=length,
            deterministic_share=.9**max(0,length-first),right=int(length<expire),
            **stats)


if __name__=='__main__':
    x=data(Path(sys.argv[1]))
    with ProcessPoolExecutor(8) as workers:
        d=pd.DataFrame(workers.map(test,grid(*x)))
    print(d[['a','rho','first','bound','duration','remain']].to_string(index=False))
    d.to_csv(Path(sys.argv[1])/'cuts.csv',index=False,lineterminator='\n',float_format='%.10g')
