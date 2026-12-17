"""Paired forecasts and calendar diagnostics."""
from needle import IDS,RULES,Path,np,sys
from book import grade,table


def main(work):
    tests=[]
    points=[]
    blocks=[]
    fields=('fraction','price','purchase','debit','reordered','changed','share','loss')
    for n in [8,12]:
        data=np.stack([np.load(work/'needle_menu'/str(n)/f'{i}.npy') for i in IDS])
        if (work/'needle'/str(n)).exists():  # earlier run without exploratory menus
            for j,i in enumerate(IDS):
                f=work/'needle'/str(n)/f'{i}.npy'
                if f.exists():
                    assert np.array_equal(data[j,:,:12],np.load(f))
        assert data.shape==(len(IDS),2,len(RULES),256,8)
        assert (data[:,:,:1,:64]==data[:,:,4:5,:64]).all()
        assert (data[:,:,2,:64]==data[:,:,5,:64]).all()
        x=data.mean(1)
        out=x[:,:,-1,0].T
        for name,v,op,cut in [('base',out[0],'<',.04),
                        ('smooth',out[2]-out[0],'>',.10),
                        ('flat',out[1]-out[0],'>',.05),
                        ('early',out[5]-out[4],'>',0.),
                        ('sample',out[6]-out[0],'<',.03),
                        ('one',out[7]-out[0],'>',.03)]:
            tests.append((f'{n}_{name}',v,op,cut))
        for j,k in enumerate(RULES):
            a=x[:,j]
            for t in (16,64,128,256):
                y=a[:,:t].mean(axis=(0,1))
                points.append(dict(n=n,rule=k,t=t,end=a[:,t-1,0].mean(),
                        **dict(zip(fields,y))))
            for i,r in zip(IDS,a):
                blocks.append(dict(n=n,rule=k,i=i,end=r[-1,0],
                        **dict(zip(fields,r.mean(0)))))
    grade(work,'needle_tests',tests,IDS)
    table(work,'needle_totals',points)
    table(work,'needle_units',blocks)


if __name__=='__main__':
    main(Path(sys.argv[1]))
