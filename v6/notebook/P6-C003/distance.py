"""Coordinate-order comparison in neural files. No further training."""
from recall import *
from finite_gate import weights


def distances(net,pre=INTRO):
    opposite=[1,0,3,2]
    def final(a):
        w=torch.cat([pre,torch.full((4,1),a)],1)
        return net.receive(w)[:,-1]
    x=final(F)
    y=final(R)
    same=(x-y).abs().sum(1).mean()
    match=(x-y[opposite]).abs().sum(1).mean()
    return [float(v) for v in [same,match,same-match,(same-match)/same.clamp(min=1e-8)]]


@torch.no_grad()
def inspect(folder,schools=SCHOOLS,seeds=SEEDLIST):
    all_rows=[]
    for sc in schools:
        rows=[]
        for s in seeds:
            w=weights(Path(folder)/sc/f'{s}.npz')
            net=Customers()
            net.load_state_dict({k:torch.tensor(z) for k,z in w.items()})
            rows.append(distances(net))
        z=np.asarray(rows)
        all_rows.append(z)
        print(sc,z.mean(0).round(4),ci(z[:,2],.025,4),boot(z[:,2],alpha=.025).round(4),wilson(z[:,2]>0))
    return np.stack(all_rows)


if __name__=='__main__':
    a=inspect(sys.argv[1])
    g=a[1,:,2]-a[0,:,2]
    print('gain',ci(g,.025,4),boot(g,alpha=.025).round(4),wilson(g>0))
