"""Compare all vectorized fits to unvectorized per-case reconstructions."""
import numpy as np
from archives import *
from invoices import first,second,tag,logs,larger,offers,lin
from treaty import apply,negotiate


def check():
    for kind in KINDS:
        d = data(1,kind,1,8,256)
        fit = recover(d)
        assert np.isfinite(fit).all()
        for i,u in enumerate(fit):
            p = {k:v[i] for k,v in d.items()}
            r,W = p['rk'],p['W']
            methods = [first(r,W),second(r,W)]
            for shift in SHIFT:
                t = shift*p['tilt']
                m = MOMENTS[r]
                O = np.column_stack([m*t[:,None]/6,m/6,t])
                Y = W+.5*t*(p['first']-p['last'])
                w = lin(O,Y)
                methods.append((w[:6],w[6:-1]))
            methods += [tag(r,p['Y'],p['z']),larger(r,p['three']),logs(p['i'],p['j'],W)]
            np.testing.assert_allclose(u,np.array(methods),atol=1.e-6)
        for key in USES:
            v,z = winners(fit,key)
            for j in range(len(fit)):
                q1,q2 = offers(fit[j],'free' if key=='own' else key)
                np.testing.assert_allclose((v[j],z[j]),(q1,q2))
    # A deterministic hand case. Two locally rejected contracts costing .10
    # jointly yield .30 in both places, but the losing customer switches.
    toy = np.zeros((1,2,256,4,10,5))
    toy[:,0,:,:,1,-2:] = [.45,-.15]
    toy[:,1,:,:,1,-2:] = [-.15,.45]
    g = apply(toy,'all',128,3)[0,1]
    np.testing.assert_allclose(g[[0,1,3,6],6],[0.,.2,0.,.18])
    np.testing.assert_allclose(g[6,[3,10,11]],[1.,1.,0.])
    # Free riding. Both value one public good at .6 and it costs .2 total.
    p = np.array([[0.,.2]])
    y = np.array([[[[0.,0.],[.6,.6]]]])
    ix,c,g,wait = negotiate(y,p,'sponsor')
    assert wait.all() and int(ix.item())==1
    np.testing.assert_allclose(g,[[[.6,.4]]])
    print('All estimators, policies, voluntary binding, fee checks and strategic waiting passed')


if __name__=='__main__':
    check()
