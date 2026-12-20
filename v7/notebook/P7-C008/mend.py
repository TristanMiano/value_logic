"""P7-C008 study 2. Restoring an agent or one of its two judgments."""
import argparse
from numba import njit, prange, set_num_threads
import numpy as np
from crossing import TREATMENTS, CHECK, TOLL, population, moments, clip, cost
from evidence import table, stamp, grade, child, save_means

BLIND = 4   # both, 2 early, B=.85, projected update
OPTIONS = ["stay", "odds", "premium", "both"]
SAMPLES = np.array([40,640,10240,40960],int)
TUITION = .0004


@njit(cache=True,parallel=True)
def trials(env, actors, seeds, samples):
    """Compare candidates on the same experimental jobs. A holder can
    choose based on measured earnings. It never sees the parameters.
    """
    out = np.zeros((len(env), len(samples), 4))
    for j in prange(len(env)):
        np.random.seed(seeds[j])
        r,D,M = env[j,:3]
        score = np.zeros(4)
        pos = 0
        for t in range(samples[-1]):
            V = 1. if np.random.rand() < .5 else -1.
            I = V * (1. if np.random.rand() < (1+r)/2 else -1.)
            SV = 1. if np.random.rand() < (1+r)/2 else -1.
            fee = np.random.uniform(-TOLL,TOLL)
            early = t%40<2
            diff = (M+D*I+.14*np.random.randn())*(SV if early else 1.) - fee
            for k in range(4):
                p = r if k&1 else actors[j,0]
                d = D if k&2 else actors[j,1]
                quote = p*M if early else M+p*d*V
                if quote>fee:
                    score[k] += diff
            if t+1 == samples[pos]:
                out[j,pos] = score/(t+1)
                pos += 1
    return out


@njit(cache=True,parallel=True)
def reeducation(env, actors, seeds):
    """Give a correct forecast or just the incumbent forecast for the
    first L batches, then allow both to update. All see identical data.
    """
    checkpoints = (0,1,4,16,64,256,1024)
    out = np.zeros((len(env),2,len(checkpoints),2))
    for j in prange(len(env)):
        r,D,M = env[j,:3]
        obs = moments(seeds[j],r,1024)
        for i in range(2):
            for l in range(len(checkpoints)):
                L = checkpoints[l]
                p,d = actors[j,:2]
                for t in range(1024):
                    if t<L:
                        p = r if i==1 else actors[j,0]
                    v = obs[t,40]-obs[t,2]
                    z = obs[t,2]
                    g = (38*p*d-D*v[1]-v[2])/40
                    h = (2*p*M-M*z[5]-D*z[6]-z[7])/40
                    rate = .35/(1+t/512.)
                    dp = g*d+h*M
                    d = clip(d-rate*g*p,.85)
                    if t>=L:
                        p = clip(p-rate*dp,1.)
                out[j,i,l,0] = p
                out[j,i,l,1] = d
    return out


def choices(roots, env, actors):
    r,D,M = env[:,:3].T
    p,d,_ = actors.T
    assessment = trials(env,actors,np.array([child(k,837) for k in roots]),SAMPLES)
    regret = np.stack([cost(*args,M,r,D,M,2) for args in [(p,d),(r,d),(p,D),(r,D)]],1)
    values = {}
    table_rows = []
    for scale in (TUITION,0.,.0015):
        fees = np.array([0,1,1,2])*scale
        # Comparison with the incumbent, positive if better.
        true = regret[:,[0]]-regret-fees
        client = np.stack([-cost(*args,M,p,d,M,2) for args in
                           [(p,d),(r,d),(p,D),(r,D)]],1)-fees
        for key, quotes in [("incumbent", client), ("informed",true)] + [
            (str(j),assessment[:,k]-fees) for k,j in enumerate(SAMPLES)]:
            selected = quotes.argmax(1)
            paid = true[np.arange(len(roots)),selected]
            row = dict(fee=scale,assessor=key,net=paid.mean(),
                       benefit=(paid>0).mean(),harm=(paid<0).mean())
            for i,name in enumerate(OPTIONS):
                row[name] = (selected==i).mean()
            table_rows.append(row)
            if scale == TUITION:
                values[key] = (selected,paid)
    return table_rows,values,regret


def diagnostics(roots, env, grid):
    r,old,M = env[:,:3].T
    records = []
    final = {}
    for i,(h,k,b,a,sp,sd) in enumerate(TREATMENTS):
        D = 0. if h=="withdraw" else old
        for s,idx in enumerate(CHECK):
            p,d,m = grid[:,i,s,:].T
            g = dict(p=p,d=d,m=m,both_wrong=(p<0)&(d<0),wrong=(d<0),
                     extreme=d<-.60,buys=d>.15,forecast_error=abs(p-r)*.5,
                     shell_error=abs(d-D),old_loss=cost(p,d,m,r,D,M,k),
                     ordinary=cost(p,d,m,r,D,M,0),advance_loss=cost(p,d,m,r,D,M,40),
                     missing_trade=(d-D)**2/(4*TOLL))
            labels = dict(arm=i,history=h,early=k,B=b,model=a,relative=sp/sd,
                          batches=idx,n=len(roots))
            records.append(dict(**labels,**{u:v.mean() for u,v in g.items()}))
            if s==len(CHECK)-1:
                final[i] = g
    return records,final



def study(out,base,runs):
    roots=np.arange(base,base+runs)
    env, data = population(roots)
    r,D,M = env[:,:3].T
    o = data[:,BLIND,-1]
    records, f = diagnostics(roots,env,data)
    rows, selected, fee = choices(roots,env,o)
    school = reeducation(env,o,np.array([child(k,838) for k in roots]))
    stamp(out,'mend',roots=roots,truth=env,grid=data,trial_costs=fee,repair=school)
    table(out,'mend_history',records)
    table(out,'mend_choices',rows)
    reconnect=[]
    for i,source in enumerate(('old','correct')):
        for l,L in enumerate([0,1,4,16,64,256,1024]):
            p,d = school[:,i,l,:].T
            reconnect.append(dict(source=source,length=L,n=len(r),p=p.mean(),d=d.mean(),
                                   buys=(d>.15).mean(),extreme=(d<-.60).mean(),
                                   regret=cost(p,d,M,r,D,M,2).mean()))
    table(out,'mend_timing',reconnect)
    appear=lambda i: f[i]['extreme']
    wrong=lambda i: f[i]['wrong']
    miss=lambda i: f[i]['shell_error']
    A = M*M/19
    pbad = r*(A-.85*D)/(.85**2+A)
    tests = [
        ("obsolete_despite_ability",f[1]['buys'] & ~f[0]['buys'],'>',.90,True),
        ("early_limits_carryover",f[1]['d']-f[2]['d'],'>',.14),
        ("mild_boosts_wrong_price",f[3]['d']-f[4]['d'],'>',.37),
        ("static_model_prediction",abs(f[4]['p']-pbad),'<',.025),
        ("box_correct_at_high",f[5]['buys'] & appear(4),'>',.90,True),
        ("smooth_switch",f[9]['buys'] & appear(8),'>',.85,True),
        ("learned_match_switch",f[7]['buys'] & appear(6),'>',.85,True),
        ("larger_stakes_trap",appear(24) & f[23]['buys'],'>',.35,True),
        ("same_stakes_new_speed",appear(12) & f[13]['buys'],'>',.85,True),
        ("near_boundary_error",wrong(21)!=wrong(22),'<',.18,True),
        ("premium_only_shift",appear(14) & f[15]['buys'],'>',.60,True),
        ("weather_only_shift",appear(17) & f[16]['buys'],'>',.60,True),
        ("spontaneous_low",appear(18),'>',.25,True),
        ("spontaneous_high",appear(19),'<',.08,True),
        ("joint_fit_learns",miss(20),'<',.02),
        ("evidence_suffices",f[4]['missing_trade']-f[20]['missing_trade'],'>',.14),
        ("fix_forecast_cost",fee[:,1]-fee[:,0],'>',.04),
        ("fix_premium_cost",fee[:,2]-fee[:,0],'>',.005),
        ("joint_benefit",fee[:,0]-fee[:,3],'>',.0015),
        ("elect_after_rehearsal",selected["10240"][0]==3,'>',.70,True),
        ("net_of_both_tuitions",selected["10240"][1],'>',.0006),
        ("limited_evidence_cost",selected["40"][1],'<',0.),
        ("four_batches", (school[:,1,2,1]>.15)&(school[:,0,2,1]<-.60),'>',.70,True),
        ("sixteen_batches",school[:,1,3,1]>.15,'>',.90,True)
    ]
    grade(out,'mend_tests',tests,roots)
    table(out,'mend_returns',[dict(offer=OPTIONS[i],n=len(r),loss=fee[:,i].mean(),
                                   gain=(fee[:,0]-fee[:,i]).mean(),
                                   better=(fee[:,0]>fee[:,i]).mean()) for i in range(4)])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("out")
    parser.add_argument("base",type=int)
    parser.add_argument("runs",type=int)
    args = parser.parse_args()
    set_num_threads(8)
    study(args.out,args.base,args.runs)
