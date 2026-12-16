"""Intervene on a single line, then isolate a path through the value signals."""
from replay import *
from prices import siblings


def study():
    g=Game()
    a=Readings(g)
    p=Player(g,'both')
    x,y,z,f=p.layers
    parent,i,j=siblings(g,2)
    which=a.Y[:,a.names.index('R.option2')]
    ids=which[i]!=which[j]
    k=np.where(which[i[ids]],j[ids],i[ids])   # bottom row blocked
    l=np.where(which[i[ids]],i[ids],j[ids])
    n=len(l)
    case=np.r_[k,l]
    true=g.force[k]>g.force[l]
    print('cases',n,'strict minimax improvement',true.sum())
    for layer,unit in [(1,10),(2,4),(3,16),(4,0)]:
        h=p.layers[layer-1][:,unit]
        print('L, unit, mean when blocked and when unblocked',layer,unit,float(h[k].mean()),float(h[l].mean()))
    print('weights',p.net.mix.weight[4,10],p.net.mid.weight[16,4],p.net.last.weight[0,16])
    def describe(s):
        delta=s[:n]-s[n:]
        flip=delta*(p.p[k]-p.p[l])<0
        print(round(float(delta.mean()),5),int(flip.sum()),int((flip&true).sum()))
        return delta
    def patch(original,edit,unit):
        h=original[case].clone()
        h[:,unit]=edit[:,unit]
        return h
    print('mean margin, strict flips, flips on different minimax outcomes')
    print('untouched')
    clean=describe(p.p[case])
    rev=np.r_[l,k]
    for layer,unit in [(1,10),(2,4),(3,16),(4,0)]:
        h=p.layers[layer-1]
        print('swap',layer,unit)
        describe(p.tail(layer,patch(h,h[rev],unit)))
    print('only changes via L1:10 to L2:4')
    y2=p.net.step(1,patch(x,x[rev],10))
    y4=patch(y,y2,4)
    describe(p.tail(2,y4))
    print('then to L3:16')
    z16=patch(z,p.net.step(2,y4),16)
    describe(p.tail(3,z16))
    print('then to L4:0')
    out=patch(f,p.net.step(3,z16),0)
    d=describe(p.tail(4,out))
    print('decreased margin',sum(d<clean-1e-6),'increased',sum(d>clean+1e-6))
    idx=np.argmax(clean-d)
    print('largest change',g.show(parent[ids][idx]),g.show(k[idx]),g.show(l[idx]),clean[idx],d[idx])


if __name__=='__main__':
    study()
