"""Which conclusions about the public rule survive changes of clientele?"""
from letters import *
from prizes import FAMILIES


def main(work):
    rows=[]
    for n in (8,12):
        home=work/'rebuild'/str(n)
        prior,marked,cal=assign(work,n)
        stats=np.stack([run(plan(home/str(k),512),prior,marked) for k in range(401,437)])
        for charge in (0.,.02,.08):
            for bits in SEATS:
                student,metric=select(charge,bits,cal,stats)
                reach=np.flatnonzero(np.array(BUDGET)<=bits)
                g=stats[...,0]-charge*stats[...,1]
                learned=g[:,SOURCES.index(student['winner']),CHANNELS.index(student['letters'])]
                for family,name in enumerate(FAMILIES[:8]):
                    jobs=slice(12*family,12*family+12)
                    score=g[:,:,:,jobs].mean(-1)
                    gain=learned[:,jobs].mean(1)
                    base=score[:,0,0]
                    best=score[:,:,reach].mean(0).max()
                    gap=score[:,1,0]-base
                    rows.append(dict(nboard=n,penalty=charge,bits=bits,family=name,
                                     school=student['winner'],method=student['letters'],
                                     actual=gain.mean(),shortfall=best-gain.mean(),
                                     public_gain=gap.mean(),over_core=(gain-base).mean(),
                                     correct=score[:,1,3].mean(),exact=base.mean(),
                                     **interval(gain-base)))
    table(work,'letters_clients',rows)


if __name__=='__main__':
    main(Path(sys.argv[1]))
