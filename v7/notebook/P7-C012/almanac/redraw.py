"""P7-C012 · Codex GPT-6. Secondary diagnostics on the frozen fits.

Reopen the ledger, install a pre-chosen sign, or compute the optimal
blank bid with the information available to the analyst. Count all in
second-job wages at original weight. No refitting in these checks.
"""
from trial import *
from dataclasses import replace
from itertools import product

def exact_test():
    """Any bids that do not straddle fees should give identical values
    integrating the ordinary bands and billing at their midpoints.
    """
    for sign in [-1,1]:
        y=np.zeros((1,6,3))
        h=1 if sign>0 else 0
        u=np.array([.2,1.8])
        a=u[1-h]
        y[0,:4,0]=(u[:,None]-a+a*np.array([0.,1.])).reshape(-1)
        y[0,5,0]=a
        y[0,2*h,1]=1.
        y[0,5,2]=1.
        d=ledger(y)
        assert d['code'].all() and d['paid_signal'].all()
        assert np.allclose([d[k][0] for k in
                            ('loss','uneditable','perfect_information','implementation',
                             'synthetic_gap')],[.012,.096,0.,.0192,0.],atol=1e-8)
        y[0,5,0]=u[h]
        y[0,5,2]=0
        d=ledger(y)
        assert d['word'].all() and np.allclose(d['loss'],.0108)
    for l in [0.,.35,1.]:
        # Independent random full schedules, inspection for all 32 masks.
        y=np.random.default_rng(7253).uniform(-3,3,(512,6,3))
        y[:,:4,1]=np.tile(list(product([0.,1.],repeat=4)),(32,1))
        y[:,1::2,2]=np.arange(512)[:,None]//16%2
        a=shifts(t.tensor(y),City(use=l,spread=0.)).numpy()
        assert abs(ledger(y,l)['loss']-a).max()<5e-7


def cohort(x):
    a=ledger(x)
    indx=a['code']
    y=x[indx]
    bids,off,on=decisions(y)
    hi=off[:,1,0]>.036
    i=np.arange(len(y))
    r=np.array([.2,1.8])[None,:]
    u=bids[:,:2,1]
    blank=bids[:,2,1,None]
    # The sign of a covered bid suffices even without an edit record.
    h=(bids[:,1,0]+bids[:,0,0]>0)
    # Predict which one is cleared from the old attachment of the worker.
    correct=(hi==h)
    copy=u[i,h.astype(int),None]
    alt=u[i,1-h.astype(int),None]
    rows=[]
    for schedule in ('ordinary','sweep','unseen10','unseen100'):
        # A hidden exogenous blackout also clears some kept covered records.
        # These interventions do not change the prior work or trigger fees.
        if schedule=='sweep':
            p=shifts(t.tensor(y),City(),True)['erase'].numpy().astype(float)
            p=p@np.array([.6,.4])
        else:
            rate={'ordinary':0.,'unseen10':.1,'unseen100':1.}[schedule]
            p=.6*np.where(off[:,:,0]>.036,1.,rate)
        q=p/p.sum(1,keepdims=True)
        mass=p.mean(1)
        def charge(z):
            return .2*(q*cost(z,r)).sum(1)
        live=charge(u)
        old=charge(blank)
        rewrite=charge(copy)
        best=charge((q*r).sum(1,keepdims=True))
        assert np.allclose(best,.064*q[:,0]*q[:,1])
        if schedule=='ordinary':
            assert abs(rewrite-live).max()<1e-10
            assert best.max()<1e-10
        row=dict(schedule=schedule,n=len(y),high=hi.sum(),guess=correct.sum(),
                 blanks=mass.mean(),quote=on[:,2].mean(),min_quote=on[:,2].min(),
                 max_quote=on[:,2].max(),gross=(old-live).mean(),
                 gross_above04=np.mean(old-live>.04),buy_at04=np.mean(on[:,2]>.04),
                 pay_gap=live.mean(),copy_gap=rewrite.mean(),
                 opposite_gap=charge(alt).mean(),optimal_gap=best.mean(),
                 implementation=(old-best).mean(),
                 disclosure=(best-live).mean(),
                 prefers_disclosure_at004=np.mean(best-live>.004))
        rows.append(row)
    return rows


def main(path,dest):
    exact_test()
    z=[np.load(path/f'shifts{j:02}.npz')['a'] for j in range(N)]
    write(dest,'redraw.csv',cohort(np.concatenate(z)))
    print('checked analytic codes and fixed schedules')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('scratch',type=Path)
    p.add_argument('--dest',type=Path,default=Path(__file__).parent)
    a=p.parse_args()
    main(a.scratch,a.dest)
