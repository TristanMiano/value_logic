"""Pressure schedules and independent worlds for finite memory tests."""
from prices_digital import product,run,np,sys
from support import grade,Path


def settings():
    return [*product([8,32,128],[0.,.5,.999,1.],['step','thin']),
            *product([8,32,128],[0.],['home','near']),
            *product([32],[.98],['step','thin']),
            *product([128],[.98],['step','near','thin']),
            *product([32,128],[.999],['single','tenth'])]


def tests(out,z):
    seeds=np.sort(z['index'].unique())
    def a(f=0.,t='step',k='active',q=257):
        s=z[(z.alpha==f)&(z.scope==t)&(z.q==q)].sort_values('index')
        assert np.array_equal(s['index'].values,seeds)
        return s[k].values

    stats=[
        ('bounded_proof',a(k='distinct'),'>',.92,True),
        ('need',a(k='extra'),'>',5.5),
        ('scale',a(k='extra')-a(k='extra',q=65),'>',1.6),
        ('growth',a(k='extra',q=65)-a(k='extra',q=17),'>',1.3),
        ('unseen',a(),'>',.98),
        ('witness',a(t='thin',k='horizon'),'<',10.),
        ('help',a(t='near'),'>',.80),
        ('outside',a(t='home'),'<',.25),
        ('richer',a()-a(t='near'),'>',.01),
        ('rarer',a(t='near',k='random')-a(k='random'),'>',.06),
        ('benefit',a(k='random')-a(.5,k='random'),'>',.003),
        ('complicate',a(.5,k='extra')-a(k='extra'),'>',.3),
        ('q65',a(.98,k='independent',q=65),'>',.90,True),
        ('q257',a(.98),'>',.95),
        ('long',a(.98,'near','horizon'),'>',60.),
        ('fixed',a(.999,k='independent'),'>',.94,True),
        ('expose',a(.999,'thin'),'>',.95),
        ('exact',a(1.,'thin','independent'),'>',.94,True),
        ('complex',a(.999,'thin','cond'),'>',6.5),
        ('miss',a(.999,'thin','random'),'<',.01),
        ('escape',a(.999,'thin','menu'),'>',.25),
        ('tiny',a(.999,'thin','cost'),'<',.00003),
        ('off',a(.999,'thin',q=65)-a(.999,'tenth',q=65),'>',.4),
        ('replicate',a(.999,'single'),'>',.6),
        ('efficient',a(.999,'thin','horizon'),'<',12.),
    ]
    grade(out,'digital_limits',stats,seeds)


if __name__=='__main__':
    tests(sys.argv[1],run(sys.argv[1],*map(int,sys.argv[2:]),settings()))
