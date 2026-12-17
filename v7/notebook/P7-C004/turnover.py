"""How does the assignment of credit change the learned governance criterion?"""
from appointments import *

CONDITIONS = ('coincide','blind','diverse','private','private_var','private_badge','private_partial',
              'elsewhere','mobile','mobile_var','rapid','rapid_var','rapid_blind')
CHOICES = ('actual','live','seat','gift','large')
CODES = ('private','private_var','private_badge','coincide','diverse','mobile','rapid')
VARIANTS = ('merge','two','only','payment')


def trial(work,k,rep=0,follow=True):
    previous = np.load(work/'choice'/f'g{k}.npz')['bids'][6*rep]
    rows,genes,keys=[],[],[]
    programs=[(s,'full',a) for s in CONDITIONS for a in CHOICES]
    if follow:
        programs += [(s,v,'actual') for s in CODES for v in VARIANTS]
    h,arg,seed = make(k,'full',rep)
    for key,variant,code in programs:
        h,arg,seed = make(k,variant,rep)
        f = {'actual':0,'live':2,'seat':3,'gift':0,'large':0}[code]
        if code=='gift':
            arg = (arg[0],1.4,*arg[2:])
        if code=='large':
            arg = (*arg[:2],.045,.990,2.)
        z,v = play(h,previous,SETTINGS[key],arg,seed,f)
        weights = v*arg[0]
        rows.append(z)
        genes.append(weights)
        keys.append((key,variant,code))
    return np.array(keys),np.array(rows),np.array(genes)


def simulate(work,k):
    u,a,b = trial(work,k,0)
    v,c,d = trial(work,k,1)
    assert np.array_equal(u,v)
    np.savez(work/'govern'/f't{k}.npz',keys=u,gene=[b,d],log=[a,c])


if __name__=='__main__':
    for k in map(int,sys.argv[2:]):
        simulate(Path(sys.argv[1]),k)
