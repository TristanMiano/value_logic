"""How valuable is the right to choose what the next school will inherit?"""
from evidence import *

BANK=tuple(f'{g}_{q}' for g in ('local','guest','both') for q in TASKS)+('plain','hint')
COMPANIES=('two','market','shared','combined')
STAGE=('new','relay')
COSTS=(0.,.00025,.001,.003)
ODDS=(.1,.25,.50,.8)
TRACKS=tuple((key,sensor) for key in ('scale','decision','pruned','average','language',
                    'blind','occupied','random','supplied','stack') for sensor in ('detect','detail'))
REPORT=('buy','use','positive','sensitive','estimated','base','gain','net',
        'benefit','gross','paid','full','follow','refuse','alternative','later',
        'absent','true','potential','anticipated','constant','profit','aware',
        'source','switch','exposed','shadow','identify','false','covered')


def menus(index):
    return (np.array([0,5]),np.arange(10),np.arange(15),np.arange(len(BANK)))[index]


def maps(arr,y,outer,guessed):
    # Each single approach offers 16 directions. For a combined service use
    # the leading eight per regime and orthonormalize the joint readout.
    dual=np.concatenate((arr[:,:5,:,-8:],arr[:,5:10,:,-8:]),-1)
    h=dual[:,:,:SEEN]
    gram=h.swapaxes(-2,-1)@h
    v,q=np.linalg.eigh(gram)
    assert (v>.00000001).all()
    dual=dual@(q/v[:,:,None,:]**.5)
    other=np.zeros((ROUNDS,2,STATES,WIDTH))
    for j,f in enumerate((outer,guessed)):
        # One signed count per job. The four locations are given, or
        # inferred from the transmission geometry before any physical test.
        z=y[:,f].sum(-1)
        other[:,j,:,0]=z/np.linalg.norm(z[:SEEN])
    return np.concatenate((arr[:,:10],dual,other),axis=1)


def revenue(arr,y):
    # Conditional benefit of each service, averaged over later clients.
    f=arr[0]
    for j in range(1,len(arr)):
        k=trans(inner(arr[j]))@inner(arr[j-1])
        if j==1:
            path0=k
        else:
            path0=k@path0
    # Hold the original 128 labels fixed. Ties including zero directions
    # get coin value. No need to endow scores with a cardinal scale.
    z=np.linalg.pinv(f[:,:TAUGHT],rcond=1.e-6)@y[:TAUGHT]
    earn=[]
    for predictor in (f,arr[-1]@path0):
        actual=profit(out(predictor)@z,y[SEEN:])
        # An appointment made after observing the 128 labels can select
        # a service by its internal cross-validation returns instead.
        splits=[]
        for start in (0,TAUGHT//2):
            train=np.arange(start,start+TAUGHT//2)
            test=(train+TAUGHT//2)%TAUGHT
            w=np.linalg.pinv(f[:,train],rcond=1.e-6)@y[train]
            splits.append(profit(predictor[:,test]@w,y[test]))
        earn.append(np.stack((actual,np.mean(splits,axis=0))))
    return np.stack(earn)


def trial(work,n,k):
    d=work/'tunnel'/str(n)/str(k)
    y,prizes,raw,orig,hid=get(d)
    with np.load(d/'evidence.npz') as f:
        z=f['out'][TRAINING.index(128),:,BUDGET.index(16)]
        stats=[z[SOURCES.index(key),COUNTS.index(sensor)] for key,sensor in TRACKS]
        guessed=f['picks'][TRAINING.index(128),SOURCES.index('language')]
    a,p=bases(d)
    network=maps(a[:,1,-1],y,orig,guessed)
    gains=np.stack([revenue(network,labels) for labels in prizes])
    assert gains.shape==(2,2,2,len(BANK),96)
    np.savez(d/'chamber.npz',offers=gains,detect=stats)
    return gains,stats


def loadsets(work,n,keys):
    data=[]
    for k in keys:
        with np.load(work/'tunnel'/str(n)/str(k)/'chamber.npz') as h:
            data.append((h['offers'],h['detect']))
    return tuple(np.stack(q) for q in zip(*data))


if __name__=='__main__':
    for v in map(int,sys.argv[2:]):
        trial(Path(sys.argv[1]),*divmod(v,1000))
        print(v,flush=True)
