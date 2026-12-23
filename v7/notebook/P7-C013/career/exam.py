"""Run the two schools. Codex (GPT-6)."""
from market import *
from scipy.special import ndtr
from math import exp
RES=(50,200)
LENGTHS=(8,32,128,512)
MENUS=('','A','B','AB','AM','AMB')

def run_job(spec):
    n,u,scale,teacher=spec
    result,_=solve(n,u,teacher,scale)
    if not teacher:
        test=W*ndtr(-np.sqrt(np.r_[0,np.cumsum(1/(np.arange(1,n)+3.))])).sum()
        assert result[0]<test<result[1]
    return [n,u,'fixed' if scale==1. else 'rising',teacher or 'free',*result]

def exact_test(m):
    z=np.arange(m+1)
    ans=[m]
    for a in ('A','B'):
        p,q=TEACH[a]
        ans.append(np.minimum(binom.pmf(z,m,p),binom.pmf(z,m,q)).sum()/2)
    return [m,*['%.12g'%d for d in ans[1:]]]

def contrasts(records):
    vals={(n,tariff,m):np.array([l,h]) for n,u,tariff,m,l,h,*_ in records if u==max(RES)}
    out=[]
    for k in ('rising','fixed'):
        def v(m,n=512):
            return vals[n,k,m]
        def test(name,x,y,ratio):
            # support x < ratio*y throughout with absolute allowance.
            out.append([name,k,x[0],x[1],y[0],y[1],ratio,
                        int(x[1]+.00001<ratio*y[0]),int(x[0]>ratio*y[1]+.00001)])
        if k=='rising':
            for n in (128,512):
                test('B less than A at '+str(n),v('B',n),v('A',n),.97)
        else:
            test('A catches B',v('A'),v('B'),1.05)
        test('choice',v('AB'),np.minimum(v('A'),v('B')),.99)
        test('mirror',v('AM'),v('A'),.97)
    return out

def run(dest,workers):
    dest.mkdir(exist_ok=True,parents=True)
    dump(dest/'exams.csv',['lessons','A','B'],[exact_test(m) for m in [*range(1,41),64,128,256,512]])
    jobs=[(n,u,price,rule) for n in LENGTHS for u in RES for price in (1.,1/.49) for rule in MENUS]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        records=[]
        for i,rec in enumerate(pool.map(run_job,jobs)):
            if i%12==11:
                print(i+1,'completed',flush=True)
            records.append(rec)
    dump(dest/'careers.csv',['N','per_unit','fee','menu','lower','actual','gap',
                             'purchases','errors','first'],records)
    dump(dest/'bounds.csv',['test','fee','xlow','xhigh','ylow','yhigh','threshold','clear','opposite'],
         contrasts(records))
    print((dest/'bounds.csv').read_text())

if __name__=='__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 4)
