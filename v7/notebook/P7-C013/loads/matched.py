"""Additional capacity and internal generalization tests on the seen folds."""
from early import *
from sklearn.cluster import KMeans

def unique(a):
    return len(np.unique(a,axis=0))

def policy(pred,split):
    a,b,c=split
    # Responses clipped to each price interval, with any fees at endpoints
    # negligible under the continuous offer law.
    return np.c_[read(pred,b),read(pred,c)]

def task(arg):
    label,j,ix,mask,x,y=arg
    train=x[~mask];test=x[mask];fit=y[~mask];out=y[mask]
    base,split=pair(fit)
    def predict(x,y,test,seed):
        m=ExtraTreesRegressor(n_estimators=128,n_jobs=1,random_state=seed)
        return m.fit(x,y).predict(test)
    forecast=predict(train,fit,test,138101+j)
    six=KMeans(n_clusters=6,random_state=138401+j,n_init=40,tol=1.e-10).fit(fit).cluster_centers_
    late,early=compare(out,forecast,base,split)
    extra=loss(out,read(forecast,six))
    alphabet=policy(fit,split)
    applied=policy(forecast,split)
    both=np.vstack([alphabet,applied])
    # Internal test: the grading dictionaries stay trained on the entire
    # training subset. Replace perfect prediction by predictions made on
    # each of those cases without training the forecaster on its group.
    group=ix[~mask]
    oof=np.zeros_like(fit)
    for g in np.unique(group):
        hold=group==g
        oof[hold]=predict(train[~hold],fit[~hold],train[hold],138601+100*j+int(g))
    l,e=compare(fit,oof,base,split)
    gain=l-e
    computed=(gain>TARIFF).all()
    unseen=unique(both)-unique(alphabet)
    v=dict(fit=unique(alphabet),apply=unique(applied),union=unique(both),new=unseen,
           approve=int(computed),damage=int(computed and (late-early<TARIFF).any()))
    for k,z in [('late',late),('early',early),('six',extra),('prediction',gain),
                ('sale',late-early-TARIFF),('selected',early+TARIFF if computed else late)]:
        v[k+'_heat'],v[k+'_cool']=z
    return [label,j],v

def main(path,dest,workers):
    dest.mkdir(parents=True,exist_ok=True)
    x,y=data(path)
    jobs=[]
    for name,z in [('orientation',x[:,5:6]),('shape',x[:,:5])]:
        u,ix=np.unique(z,axis=0,return_inverse=True)
        ix=ix.ravel()
        jobs.extend([(name,len(jobs)+i,ix,ix==i,x,y) for i in range(len(u))])
    with ProcessPoolExecutor(max_workers=workers) as pool:
        rows=list(pool.map(task,jobs))
    dump(dest/'matched.csv',['group','fold']+list(rows[0][1]),[a+list(d.values()) for a,d in rows])

if __name__=='__main__':
    main(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else 5)
