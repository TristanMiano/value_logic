"""The identical implementation control and one-site loss checks."""
from objective import torch,objective


def reflect(x):
    return x-2*x.mean(-1,keepdim=True)


def run():
    gen=torch.Generator().manual_seed(586)
    for n in (3,9,11):
        x=torch.randn(8,128,n,dtype=torch.float64,generator=gen,requires_grad=True)
        y=torch.randn(8,128,n,dtype=torch.float64,generator=gen)
        q=torch.randn(8,128,dtype=torch.float64,generator=gen,requires_grad=True)
        no=torch.zeros(8,dtype=torch.float64)
        one=no+1.
        a=objective(x,q,y,one,no.bool()[:,None])
        b=objective(reflect(x),q,reflect(y),one,no.bool()[:,None])
        d=objective(x,q,y,one,one.bool()[:,None])
        e=objective(x,-q,reflect(y),one,one.bool()[:,None])
        u=objective(x,q,y,no,no.bool()[:,None])
        v=objective(x+q[...,None],q,reflect(y),no,no.bool()[:,None])
        def grad(pair):
            return torch.autograd.grad(pair.sum(),[x,q],retain_graph=True)
        for base,alt in ((a,b),(a,(x-y).square().mean((1,2))),(d,e),(u,v)):
            torch.testing.assert_close(base,alt,rtol=1e-12,atol=1e-12)
            if alt is b or alt is e or alt is v:
                for f,g in zip(grad(base),grad(alt)):
                    torch.testing.assert_close(f,g,rtol=1e-12,atol=1e-12)
    print('loss and gradient checks passed')


if __name__=='__main__':
    run()
