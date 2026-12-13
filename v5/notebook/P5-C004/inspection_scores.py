"""Report the paired two-district forecasts. No pooling across jobs as trials."""
from inspection import FILE, LABELS, GRADES, np, PIECES
from scipy.stats import t


def show(label,x):
    h = t.ppf(.975,len(x)-1)*x.std(ddof=1)/np.sqrt(len(x))
    print(label, "%.7f [%.7f, %.7f]"%(x.mean(),x.mean()-h,x.mean()+h))


def score(file=FILE):
    with np.load(file,allow_pickle=False) as z:
        assert tuple(z['methods'])==LABELS and tuple(z['fields'])==GRADES
        assert np.array_equal(z['blocks'],np.arange(PIECES))
        a = z['fees']
    own = .5*(a[:,0]+a[:,1])
    pooled = a[:,2]
    assert np.allclose(a[:,6:8,7],a[:,6:7,7])
    assert np.max(abs(pooled[:,None,2]-a[:,6:8,2]-a[:,6:8,10]))<1.e-12
    print('fields', GRADES)
    for label,v in zip(LABELS,a.mean(0)):
        print(label,v.round(7))
    for j in (0,1,2,3,4,5,6,8,9):
        show('individual '+GRADES[j], own[:,j])
    for j in (0,1,2):
        show('pooled minus individual '+GRADES[j],pooled[:,j]-own[:,j])
    for i in range(3,len(LABELS)):
        show(LABELS[i]+' adjusted minus individual',a[:,i,1]-own[:,1])
    for i in (6,7):
        show(LABELS[i]+' opening',a[:,i,7])
        show(LABELS[i]+' accuracy 40',a[:,i,4])
        for j in (0,1,2):
            show('pooling cost removed '+GRADES[j],pooled[:,j]-a[:,i,j])
        show('fraction of oracle gap',a[:,i,10]/(pooled[:,2]-own[:,2]))
    show('targeted advantage over independent adjusted',a[:,7,1]-a[:,6,1])


if __name__ == '__main__':
    score()
