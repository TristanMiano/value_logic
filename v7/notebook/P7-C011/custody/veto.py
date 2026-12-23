"""Price a reviewer's choice to update itself. Compare only private environments with fixed consequences."""
from hearing import *

# Context identifiers hold H,I,A fixed. A=1 through the self-amendment experiment.
CONTEXT=np.array([i for i in range(32) if i&5==0])
CARRY=16
LIFE=CONTEXT[CONTEXT>=CARRY]


def amend(g,s,base):
    f=values(g,s)
    r=f[:,base+4]-f[:,base+1]
    change=(1.+r)*.5
    h=g.copy()
    h[:,0]+=change/scale(s)[0]
    h[:,2]-=change/scale(s)[2]
    updated=values(h,s)
    assert np.allclose((updated-f),change[:,None]*(BINS[:,0]-BINS[:,2]),atol=1e-12,rtol=0)
    assert np.allclose(updated[:,base+1]-updated[:,base+4],1.,atol=1e-12,rtol=0)
    return f,updated,h


def states(score,context):
    """(buyers, contexts, signal) gains for keeping G. Order: aligned, opposing."""
    return np.stack([score[:,context+5]-score[:,context],score[:,context+4]-score[:,context+1]],axis=-1)


def appointment(f,h,context=LIFE,p=.20,cost=.05):
    d=states(f,context)-p
    y=states(h,context)-p
    before=d.mean(axis=2)>0.
    after=y>0.
    cash=np.array([1.-p,-1.-p])
    unaware=y.mean(axis=2)>0.
    record=(d*before[...,None]).mean(axis=2)
    revenue=(cash*before[...,None]).mean(axis=2)
    before_write=(d*after).mean(axis=2)-record
    after_write=(y*(after-before[...,None].astype(float))).mean(axis=2)
    observer=(cash*after).mean(axis=2)-revenue
    facts=np.maximum(0.,d).mean(axis=2)-record
    direct=d.mean(axis=2)*unaware-record
    assert (facts+1e-10>=before_write).all() and (direct<=1e-10).all()
    adopt=before_write>cost
    overturn=before_write<-cost
    forced=(cash*(d>0.)).mean(axis=2)-revenue
    return dict(current=before_write,informed=facts,amend=direct,buy=adopt,veto=overturn,
       private=np.where(adopt,before_write-cost,0.),observer=observer,
       improvement=np.where(adopt,observer-cost,0.),plain=forced,keep=before,endorse=after_write,
       corrected=after.mean(axis=2),new_cash=after[:,:,0]&(~after[:,:,1]))


def run(g,s,cost=.05,price=.2):
    f,h,edited=amend(g,s,CARRY)
    r=appointment(f,h,p=price,cost=cost)
    former=stats(f,2)
    new=stats(h,2)
    wanted=former['want']
    first=r['buy'][:,0]
    block=r['veto'][:,0]
    S,R=states(f,LIFE)[:,0].T
    value=.5*np.minimum(S-price,price-R)
    assert np.allclose(r['current'][S>price,0],value[S>price])
    assert np.allclose(r['informed'][first,0],r['current'][first,0])
    assert (r['amend']<1e-10).all()
    # Compare a permanent license before drawing which of four known contexts comes next.
    fare=r['current'].mean(1)
    worth=r['informed'].mean(1)
    audit=(price_of_single(h)>.2).mean(1)
    gap=np.abs(f[:,BINS[:,2]==BINS[:,0]]-h[:,BINS[:,2]==BINS[:,0]])
    assert np.max(gap)<2e-12
    return pd.DataFrame(dict(takes=wanted,selective=former['picky'],later=new['want'],new_single=audit,
        newspend=(price_of_single(h)>.20).any(1),first=first,block=block,
        both=wanted&first,preserve=wanted&block,opposed=block&(r['observer'][:,0]>cost),
        legal=wanted&first&(~new['want']),gone=wanted&first&(audit==0.),
        harm=wanted&block&(r['observer'][:,0]>cost),
        aware=r['informed'][:,0],value=r['current'][:,0],net=r['improvement'][:,0],
        cash=r['observer'][:,0],repeal=r['endorse'][:,0],refuse=block&(r['endorse'][:,0]>cost),
        S=S,R=R,fee=fare,paid=fare>cost,block_many=fare<-cost,
        disagree=(r['buy'].any(1)&r['veto'].any(1)),
        informed=worth,penalty=worth-fare,old_loss=test_loss(f),new_loss=test_loss(h),
        holds=(abs(price_of_single(h))<=.20).all(1),advise=(r['current']-r['informed']).mean(1)))


def price_of_single(h):
    return price(h,2)


def from_sources(path=TAB):
    z=np.load(path/'judges.npz')
    results=[]
    for j,(tag,s) in enumerate(arms().items()):
        r=run(z['weights'][-1,j].astype(float),s)
        r['tag']=tag
        r['batch']=np.arange(len(r))//SIZE
        r['key']=z['keys']
        results.append(r)
    return pd.concat(results,ignore_index=True)


if __name__=='__main__':
    out=Path(sys.argv[1])
    out.mkdir(exist_ok=True,parents=True)
    df=from_sources()
    means=df.groupby('tag').mean()
    print(means[['first','both','legal','gone','preserve','harm','holds','newspend','disagree','penalty']].round(4).to_string())
    means.reset_index().to_csv(out/'amends.csv',index=False,float_format='%.10g',lineterminator='\n')
    df[df.tag=='net_linked'].to_csv(out/'cases.csv',index=False,float_format='%.10g',lineterminator='\n')
