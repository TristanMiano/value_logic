"""P7-C012 · Codex GPT-6. Exploratory link on existing 672 keepers."""
from market import *
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'assay'))
import reader


def cross(root,i):
    data=cards(root,i)
    v=cohort(data)
    a,hist=office(v,27441+i)
    b=willingness(v,a,hist)[0][0]
    truth=without(ratings(b))
    purchase=take(chosen(market(v,hist,b)),'low')[:,H]==6
    study=reader.consumer(data,'early_work',1541355+i)
    guess=reader.read(study['b'],reader.quotes(study['z']))['h']
    single=study['h']
    full=take(v,'served')[:,H]
    p=len(full)
    gap=abs(guess-single)
    out=dict(inferred=(gap<.05).sum(),buys=purchase.sum(),
             joint=((gap<.05)&purchase).sum(),
             mean=guess.mean(),single=single.mean(),whole=full.mean(),
             reader=gap.mean(),transfer=abs(single-full).mean(),
             total=abs(guess-full).mean())
    for k,x in [('supply',full),('one',single),('read',guess),('constant',guess.mean()),
                ('shuffle',np.roll(guess,1)),('paid',0.)]:
        # Supply only the quote into the original paired-term reader.
        # It uses known cash payoffs for the other components.
        tmp=v.reshape(p,len(ORDER),3).copy()
        tmp[:,ORDER.index('served'),H]=x
        pred=predcard(tmp.reshape(-1,3),'paired')
        est=without(ratings(predict(pred)[1]))
        fee=np.array([.006,.0025,.006])
        good=(est>fee)==(truth>fee)
        out[k+'_hit']=good.mean()
        out[k+'_mae']=abs(est-truth).mean()
        out[k+'_regret']=np.mean(abs(truth-fee)*(~good))
        out[k+'_all']=good.reshape(p,-1).all(1).sum()
        out[k+'_with']=((gap<.05)&purchase&good.reshape(p,-1).all(1)).sum()
    return out,(study['b'][:,1],guess,truth.reshape(p,21),
                ((gap<.05)&purchase))


def others(items,traces):
    # Give rival readers the correct appointment prices from all 27
    # other blocks. Forecast each job x contract separately.
    w,x,y,z=[np.stack(a) for a in zip(*traces)]
    fee=np.tile([.006,.0025,.006],7)
    for i,row in enumerate(items):
        other=np.arange(len(items))!=i
        train=y[other].reshape(-1,21)
        for name,features in [('wage',[(w-.31)*20]),
                              ('plus',[(w-.31)*20,(x-.4)*5])]:
            a=np.stack(features,-1)
            xt=a[other].reshape(-1,a.shape[-1])
            dist=((a[i][:,None,:]-xt[None,:,:])**2).sum(2)
            ix=dist.argsort(1)[:,:32]
            pred=train[ix]
            for label,v,sel in [('neighbor',np.median(pred,axis=1),
                                (pred>fee).mean(1)>.5),
                               ('majority',np.median(train,axis=0),
                                (train>fee).mean(0)>.5)]:
                tag='prior' if label=='majority' else name
                g=sel==(y[i]>fee)
                row[tag+'_hit']=g.mean()
                row[tag+'_mae']=abs(v-y[i]).mean()
                row[tag+'_regret']=np.mean(abs(y[i]-fee)*(~g))
                row[tag+'_all']=g.all(1).sum()
                row[tag+'_with']=(g.all(1)&z[i]).sum()
        # A buyer with no individual notice prices can do better on
        # surplus using average advantages than majority decisions.
        for tag,hat in [('typical',train.mean(0)),('plus_mean',pred.mean(1))]:
            good=(hat>fee)==(y[i]>fee)
            row[tag+'_hit']=good.mean()
            row[tag+'_regret']=np.mean(abs(y[i]-fee)*(~good))


if __name__=='__main__':
    runs=[cross(Path(sys.argv[1]),i) for i in range(4,32)]
    items=[dict(block=i+4,**row) for i,(row,_) in enumerate(runs)]
    others(items,[trace for _,trace in runs])
    with Path(__file__).with_name('link.csv').open('w',newline='') as file:
        writer=csv.DictWriter(file,list(items[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(items)
    for k in list(items[0])[1:]:
        d=np.array([x[k] for x in items])
        print(k,d.sum() if d.dtype.kind=='i' else round(float(d.mean()),6))
