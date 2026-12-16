from ticket_graph import PARAM,SEEDS,Path,np,sys,ci,solve,program


def report(folder):
    for j,par in enumerate(PARAM):
        vals=[]
        for s in SEEDS:
            with np.load(Path(folder)/'graph'/str(j)/f'{s}.npz',allow_pickle=False) as f:
                vals.append(f['x'].mean(0))
        z=np.stack(vals)
        v,p,h=solve(par[0],*program(*par))
        print(j,par,'mean',z.mean(0).round(4),'prediction',p.round(4),
              'diff',ci(z[:,-3]-p[0],.05/10,5),'positive',sum(z[:,-3]>0))
        if par[0]==7:
            print('new diff',ci(z[:,-2]-(v[2]-v[5]),.05/10,5),
                  'positive',sum(z[:,-2]>0),'all six expected signs',
                  sum(((z[:,:6]*p[:6])>0).all(1)))


if __name__=='__main__':
    report(sys.argv[1])
