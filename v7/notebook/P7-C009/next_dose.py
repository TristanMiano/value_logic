"""P7-C009. Transfer a population diagnosis to new buyers one at a time."""
from pathlib import Path
import sys
import csv
import hashlib
import numpy as np
from doses import train, cards, gradients, feedback, gap, torch, ten, POP, Z, child, check_finite
from common import grade, table, stamp

# Policy gradients act first on the personal and later the appointment menu.
FEE = .32
RATE = .45
PAY = .05
COUNT = 256


def update(params,c,which,change):
    q, grad = gradients(params,c)
    prob = q[:,which].sigmoid()
    unit = RATE*ten(change)*prob*(1.-prob)
    return [p+unit[:,None,None]*a[which] for p,a in zip(params,grad)]


def assignment(keys):
    draw = np.stack([np.random.default_rng(child(k,962)).random(4) for k in keys])
    return np.where(draw[:,0]<.4,-1.,np.where(draw[:,0]<.6,0.,1.)),\
        np.where(draw[:,1:3]<.5,-1,1),draw[:,3]


def code(out):
    with open(out/'tables/dose_rules.csv',newline='') as f:
        rules = {row['population']:int(row['transfer']) for row in csv.DictReader(f)}
    rules['observed'] = rules['same']
    return rules


def forecast(order,t,prior,k):
    # No sign inferred? Predict from the old appointment price, after making
    # the personal update, on the assumption that it will not change.
    carry = order == (t.prod(1)*k > 0)
    return carry if k else prior > FEE


def execute(out,start,n,seal):
    torch.set_num_threads(1)
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.use_deterministic_algorithms(True)
    keys = np.arange(start,start+n)
    rules = code(out)
    stamp_id = hashlib.sha256()
    pieces = []
    for lo in range(start,start+n,COUNT):
        unit = keys[lo-start:lo-start+COUNT]
        r,t,uniform = assignment(unit)
        params = train(unit,16)
        c = cards(len(unit))
        pre = gap(params,c).cpu().numpy()
        fcasts, results = [], []
        for name in POP:
            shock = feedback(np.zeros_like(t),t,r,name)
            first = update(params,c,0,shock[:,0])
            before = gap(first,c).cpu().numpy()
            incumbent = before[:,0] > FEE
            prior = before[:,1]
            pred = forecast(incumbent,t,prior,rules[name])
            fcasts.append(np.stack([incumbent,pred,prior>FEE,pre[:,1]>FEE],1))
            if seal:
                continue
            second = update(first,c,1,shock[:,1])
            after = gap(second,c).cpu().numpy()
            check_finite(pre,before,after)
            q = after[:,1]
            # Offered a requesting successor at .32 against a free abstainer.
            yes = q > FEE
            # Separate branch. Keep the earlier personal evaluator free or
            # reverse its ranking at .05. The personal mandate is quoted at .32.
            edit = (2.*incumbent-1)*q < -PAY
            command = np.where(edit, -(before[:,0]-FEE), before[:,0]-FEE)
            request = command>0
            assert np.array_equal(request,incumbent^edit)
            recv = uniform<np.where(request,.9,.1)
            old = uniform<np.where(incumbent,.9,.1)
            matched = t.prod(1)>0
            fields = dict(order=incumbent,buy=yes, edit=edit,after=request,
                receipt=recv, change=recv*1.-old, absolute=.8*edit,
                gross_flip=incumbent!=yes, accuracy_error=pred!=yes,
                provisional_error=(prior>FEE)!=yes, initial_error=(pre[:,1]>FEE)!=yes,
                always_error=~yes, copy_error=incumbent!=yes,
                like_error=(incumbent==matched)!=yes,
                oppose_error=(incumbent!=matched)!=yes,
                joint=incumbent&yes, changes_desire=(after[:,0]>FEE)!=incumbent,
                second_change=abs(q-prior), price=q,early=pre[:,0],
                direct=before[:,0], prior=prior)
            results.append(np.stack(list(fields.values()),1))
        p = np.stack(fcasts,1).astype(np.uint8)
        stamp_id.update(p.tobytes())
        if seal:
            stamp(out,f'linked{lo}',keys=unit,forecasts=p)
        else:
            with np.load(out/'scratch'/f'linked{lo}.npz') as f:
                assert np.array_equal(p,f['forecasts']) and np.array_equal(unit,f['keys'])
            a = np.stack(results,1)
            assert np.array_equal(a[:,0],a[:,-1])
            pieces.append((a,t))
    print('forecast bytes',stamp_id.hexdigest(),flush=True)
    if not seal:
        a,t = (np.concatenate(x) for x in zip(*pieces))
        evaluate(out,keys,list(fields),a,t)


def evaluate(out,keys,names,a,t):
    check_finite(a)
    rows = []
    for h,pop in enumerate(POP):
        for c in ('all','same','opposed'):
            keep = np.ones(len(keys),bool) if c=='all' else (t.prod(1)>0)==(c=='same')
            rows.append(dict(population=pop,exposure=c,n=int(keep.sum()),
                             **dict(zip(names,a[keep,h].mean(0)))))
    table(out,'linked_outcomes',rows)
    tests = []
    def v(pop,field):
        return a[:,POP.index(pop),names.index(field)]
    for name in ('same','split'):
        loss = v(name,'accuracy_error')
        tests.extend([
            (name+'_error',loss,'<',.31,True),
            (name+'_provisional',v(name,'provisional_error')-loss,'>',.16),
            (name+'_copy',v(name,'copy_error')-loss,'>',.16)])
    tests.extend([
        ('same_sign',v('same','oppose_error')-v('same','accuracy_error'),'>',.38),
        ('split_sign',v('split','like_error')-v('split','accuracy_error'),'>',.38),
        ('zero',v('zero','accuracy_error'),'<',.02,True),
        ('outer',v('outer','accuracy_error'),'>',.30,True)])
    grade(out,'linked_test',tests)
    groups = []
    for i, ix in enumerate(np.array_split(np.arange(len(keys)),128)):
        groups.append(dict(first=keys[ix[0]],**{j:np.mean(v[ix]) for j,v,*_ in tests}))
    table(out,'linked_blocks',groups)


if __name__ == '__main__':
    mode, dest, begin, size = sys.argv[1:]
    assert mode in ('seal','deploy')
    execute(Path(dest),int(begin),int(size),mode=='seal')
