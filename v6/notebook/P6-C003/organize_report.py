from organize import *
from scipy.stats import binomtest

def arrays(folder):
    out=[]
    for g in GROUPS:
        rows=[]
        for s in TRIALS:
            with np.load(Path(folder)/g/f'{s}.npz') as f:
                rows.append([f[k] for k in 'dhvmts'])
        out.append([np.stack(a) for a in zip(*rows)])
    return [np.stack(a) for a in zip(*out)]


def digital(folder,out=None):
    rows=[]
    for group in GROUPS:
        for seed in TRIALS:
            w=weights(Path(folder)/group/f'{seed}.npz')
            for k in [4,1,16]:
                net=Digital(w,k)
                ok,path,seen,m=search(net,need_both=True)
                rows.append([group,str(seed),str(k),str(ok),str(len(seen)),path or '-',
                             str(net.margin),str(m)])
    if out:
        Path(out).write_text(''.join(' '.join(x)+'\n' for x in rows))
    return rows


def report(folder,out=None):
    d,h,v,m,t,s=arrays(folder)
    for i,group in enumerate(GROUPS):
        print(group,'diagnosis',d[i].mean(0).round(5))
        print('gap',h[i].mean(0).round(5),'moved less than half separation',
              (h[i,:,3]<h[i,:,1]*.5).sum())
        print('whole tree',v[i].mean(0).round(5))
        print('no errors both', (np.minimum.accumulate(v[i,:,:,2],1)==1).sum(0))
        print('matched',t[i].mean(0).round(5),'finite',s[i].mean(0).round(5))
    tests=[v[1,:,9,2]-v[j,:,9,2] for j in [0,2,3]]
    tests += [v[1,:,9,2]-v[4,:,9,2]+.025,h[0,:,2]-h[1,:,2],
              .10+s[0,:,3,1]-s[1,:,3,1]]
    for j,a in enumerate(tests):
        print('test',j+1,ci(a,.05/7,5),boot(a,alpha=.05/7).round(6),wilson(a>0))
    z=digital(folder,out)
    for group in GROUPS:
        for k in [4,1,16]:
            rows=[row for row in z if row[0]==group and int(row[2])==k]
            ok=[r for r in rows if r[3]=='1']
            print(group,k,len(ok),'cap',sum(r[3]=='-1' for r in rows),
                  'max',max(int(r[4]) for r in rows),ok[0][:5] if ok else '-')
    def yes(g):
        return np.array([r[3]=='1' for r in z if r[0]==g and r[2]=='4'])
    a,b=yes('own'),yes('direct')
    m,n=(a&~b).sum(),(~a&b).sum()
    print('test 7',m,n,binomtest(m,m+n,alternative='greater').pvalue if m+n else 1)
    return z


if __name__=='__main__':
    report(*sys.argv[1:])
