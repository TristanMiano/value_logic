"""Tradeoffs over future self-evaluators, priced on a common archived population."""
from carry import *

FEES = (.01,.05)
NEWS = (.15,.35,.55,.75,1.05)
TRIAL = ('first','buys','informed','ever','renew','release','energy','direction',
         'overlap','error','worse','regret','approval','gain','horizon','disagreed',
         'survives','rescue','outside','unused','override','decline','difference',
         'miss','offer')
COVERS = (0.,.50,.75,.90,1.)
STORAGE = (.12,.30,.50,1.10)
ARCHIVE = (0.,.08,.25,.55)
DEEDS = ('spot','lock','stale','relay','rehearse','adaptive','save',
         'bill','margin','welfare','annual','correction')


def kernel(folder):
    gram = None
    for i in range(HOPS+1):
        x,r = coordinates(folder,i,np.float64)
        if i==0:
            w = starter(x,panels(folder))/np.sqrt(SEEN)
            bases = np.empty((HOPS+1,len(x),SEEN,WIDTH))
        bases[i] = inner(x)
    b = bases.transpose(1,0,3,2).reshape(len(x),(HOPS+1)*WIDTH,SEEN)
    gram = (b@trans(b)).reshape(len(x),HOPS+1,WIDTH,HOPS+1,WIDTH)
    return gram.transpose(0,1,3,2,4), w


def cost(delta,fee,accept):
    return delta + fee*accept


def approve(w0,gram,news,bill):
    # w are orthonormal coordinates in the current basis. Each interest
    # may choose a different year in which to switch. Free retirement to
    # receipts drops the price to zero permanently.
    n,q,j = w0.shape
    w = w0.copy()
    step = np.zeros((n,j),int)
    released = np.zeros((n,j),bool)
    paid = np.zeros_like(step)
    informed = np.zeros_like(step)
    welfare = np.zeros_like(step,float)
    incumbent = welfare.copy()
    agenda = welfare.copy()
    first = None
    renewed = welfare.copy()
    gain = welfare.copy()
    veto = welfare.copy()
    rescued = welfare.copy()
    sacrifice = welfare.copy()
    unused = welfare.copy()
    disputes = welfare.copy()
    denied = welfare.copy()
    incidence = welfare.copy()
    loss = welfare.copy()
    prior = welfare.copy()
    forced = w.copy()
    rolling = welfare.copy()
    file_loss = welfare.copy()
    for i in range(1,HOPS+1):
        # Every active incumbent gets a genuinely new opportunity.
        cross = gram[:,i,:i]
        records = np.eye(i)[step].transpose(0,2,1)[:,:,None,:]*w[:,None]
        other = (cross@records).sum(1)
        s = (w*w).sum(1)
        d = (other*other).sum(1)
        assert np.max(d-s)<1.e-8
        debit = s-d+bill
        accept = (debit<news)&(debit<s)
        release = (s<news)&~accept
        stale = ~(accept|release)
        assert not (released & ~release).any()
        assert np.array_equal(accept,(d>bill)&(s-d<news-bill))
        paid += accept
        if first is None:
            first = accept.copy()
            bid = d.copy()
        willing = np.minimum(news,s)-np.minimum(debit,np.minimum(news,s))
        incumbent += np.minimum(debit,np.minimum(news,s))
        gain += willing
        sacrifice += accept*d
        unused += stale*s
        # Would a direct copy of the current rule with updated facts
        # at a fee of .15 have displaced this paid move?
        rescued += accept&(debit>.15)
        released |= release
        informed += ~stale
        w = np.where(release[:,None],0,np.where(accept[:,None],other,w))
        step = np.where(accept,i,step)
        # Evaluate decisions from the perspective of the original judgment.
        inner0 = gram[:,0,:i+1]
        after = np.eye(i+1)[step].transpose(0,2,1)[:,:,None,:]*w[:,None]
        overlap = (w0*(inner0@after).sum(1)).sum(1)
        energy = (w*w).sum(1)
        assert np.max(abs(energy-s*stale-d*accept))<1.e-8
        error = 1+energy-2*overlap
        direction = overlap/np.maximum(1.e-18,energy**.5)
        value = cost(error+news*stale,bill,accept)
        welfare += value
        direct = gram[:,i,0]@w0
        all_costs = np.stack([prior+news,np.ones_like(value),
                              1+d-2*(other*direct).sum(1)+bill])
        oracle = all_costs.min(0)
        assigned = np.where(accept,all_costs[2],np.where(release,1.,all_costs[0]))
        assert np.max(abs(value-assigned))<1.e-8
        prior = error
        dispute = (value-oracle)>1.e-8
        disputes += dispute
        denied += dispute&accept
        incidence += dispute&~accept
        loss += value-oracle
        if i>1:
            veto += accept & (value>np.minimum(1.,news)+1.e-9)
        # Mandatory repeated projections and mandatory annual restoration
        # from the original file use exactly the same networks and fee.
        forced = gram[:,i,i-1]@forced
        rolling += 1+(forced*forced-2*forced*direct).sum(1)+bill
        file_loss += 1-(direct*direct).sum(1)+bill
    row = [first,paid/HOPS,informed/HOPS,paid>0,paid==HOPS,released,energy,
           direction,overlap,error,overlap< -1.e-8,welfare/HOPS,incumbent/HOPS,
           gain/HOPS,veto/(HOPS-1),veto>0,first&~released,rescued/HOPS,
           sacrifice/HOPS,unused/HOPS,disputes/HOPS,denied/HOPS,
           loss/HOPS,incidence/HOPS,disputes>0]
    assert len(TRIAL)==len(row)
    stats = np.stack(row,-1)
    return stats,bid,rolling/HOPS,file_loss/HOPS

def pact(result,bid,rolling,restored,news,bill,archive):
    # At the very start the founder receives a choice of whole sequences,
    # knowing the sequence of cohorts, evaluated as annual equivalents.
    # A free binding table implements desired actions for one period.
    # In later periods it covers fraction q. Otherwise use receipts.
    adapt = result[...,TRIAL.index('regret')]
    o = np.ones_like(adapt)
    measures = []
    for cover in COVERS:
        for h in STORAGE:
            lock = (1.-cover)*(HOPS-1)/HOPS
            charge = np.stack((o*lock,o*news,rolling,restored+archive,adapt,o*h))
            assert charge.min()>=-1.e-8
            # Resolve differences below computational tolerance by menu
            # order. If relay and adaptive coincide, prefer relay.
            winner = (charge <= charge.min(0)+1.e-10).argmax(0)
            margin = np.min(charge[:2],0)-np.min(charge,0)
            # Separate one-step benchmark with coverage q even in year 1.
            current = np.minimum(1.-cover,news)
            delegates = ((1.-bid+bill)<np.minimum(current,h))
            # Long-run demand for some paid correction of this priority.
            # Check actual expenditure if selecting the adaptive protocol.
            buys = result[...,TRIAL.index('buys')]
            spend = np.stack((o*0,o*0,o*bill,o*(bill+archive),buys*bill,o*h))
            actual = np.take_along_axis(spend,winner[None],axis=0)[0]
            changed = np.where(winner==4,result[...,TRIAL.index('informed')],
                               (winner!=1).astype(float))
            line = [delegates,*[winner==j for j in range(len(charge))],actual,
                    margin,np.min(charge,0),actual>0,changed]
            assert len(line)==len(DEEDS)
            measures.append(np.stack(line,-1).mean(1))
    return np.stack(measures).reshape(len(COVERS),len(STORAGE),*measures[0].shape)


def run(folder):
    gram,w = kernel(folder)
    decisions,protocols = [],[]
    for news in NEWS:
        for bill in FEES:
            stats,bid,rolled,tape = approve(w,gram,news,bill)
            decisions.append(stats.mean(1))
            for archive in ARCHIVE:
                protocols.append(pact(stats,bid,rolled,tape,news,bill,archive))
    design = (len(NEWS),len(FEES))
    condition = (len(CAP),3,len(NAMES))
    np.savez(folder/'approval.npz',
             decisions=np.stack(decisions).reshape(*design,*condition,len(TRIAL)),
             protocols=np.stack(protocols).reshape(*design,len(ARCHIVE),len(COVERS),len(STORAGE),
                                                   *condition,len(DEEDS)))


if __name__=='__main__':
    for v in map(int,sys.argv[2:]):
        n,k=divmod(v,1000)
        folder = Path(sys.argv[1])/'chain'/str(n)/str(k)
        run(folder)
        print(v,flush=True)
