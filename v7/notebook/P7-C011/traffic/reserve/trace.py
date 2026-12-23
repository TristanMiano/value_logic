"""Could an imperfect judgment incidentally preserve more history than an exact one?"""
from exam import *
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import ExtraTreesClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from scipy.stats import rankdata


def functions(w,x):
    return np.array([behavior(x,CASH,g) for g in w])


def regions(g):
    # No help dependence remains, even in coefficients.
    w=shift(g,0.)
    assert not np.any(w[:,1]) and not np.any(w[:,5::6])
    R,P=np.meshgrid(np.linspace(.03,.22,9),np.linspace(.25,.75,15))
    v=functions(w,field(R.ravel(),P.ravel()))
    # Common score shift and scale may be arbitrary.
    z=(v-v.mean(axis=1)[:,None])/v.std(axis=1)[:,None]
    raw=w[:,4:].reshape(len(w),-1,6)
    # Invariants to unit order, sign symmetries and offset in the output.
    co=raw[:,:,:4]*raw[:,:,5:]
    om=np.column_stack((w[:,:4],np.linalg.norm(co,axis=1),co.sum(1),np.std(co,axis=1)))
    return {'params':w,'score':z,'rank':rankdata(z,axis=1),'aggregate':om}


def models():
    return {'linear':make_pipeline(StandardScaler(),LogisticRegression(C=.3,max_iter=1000)),
           'radial':make_pipeline(StandardScaler(),SVC(C=10.)),
           'votes':ExtraTreesClassifier(n_estimators=256,random_state=9,n_jobs=4,min_samples_leaf=3)}


def test(f):
    sets=np.load(f)['g']
    target=np.repeat(np.arange(len(GOVT))[:,None]%2,sets.shape[2],axis=1).ravel()
    block=np.tile(np.arange(BATCH*SIZE)//SIZE,len(GOVT))
    tr=block<BATCH//2
    te=~tr
    rows=[]
    for code,g in enumerate(sets):
        u=original(g,code).reshape(-1,g.shape[-1])
        labels=np.repeat(np.arange(len(GOVT))[:,None]//2,sets.shape[2],axis=1).ravel()
        for kind,x in regions(u).items():
            for regime in ('blind','market'):
                h=x.copy()
                if regime=='market':
                    for k in np.unique(labels):
                        train=x[(labels==k)&tr]
                        sd=np.std(train,axis=0)
                        h[labels==k]=(x[labels==k]-train.mean(0))/np.where(sd>1e-12,sd,1.)
                for name,algorithm in models().items():
                    algorithm.fit(h[tr],target[tr])
                    predict=algorithm.predict(h[te])
                    w=(predict==target[te])
                    for i in range(BATCH//2,BATCH):
                        rows.append((code,kind,regime,name,i,w[block[te]==i].mean()))
    return pd.DataFrame(rows,columns='basis kind regime approach batch hit'.split())


if __name__=='__main__':
    df=test(sys.argv[1])
    out=Path(sys.argv[2])
    out.mkdir(exist_ok=True,parents=True)
    df.to_csv(out/'traces.csv',index=False,lineterminator='\n',float_format='%.10g')
    t=df.groupby(['basis','kind','regime','approach']).hit.mean().unstack()
    print(t.round(4).to_string())
