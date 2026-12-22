"""Exact small-school check after the 192-room experiment. No numerical solver."""
from prove import F,need,load,answer,weights,Path


def dot(x,y):
    need(len(x)==len(y))
    return sum(a*b for a,b in zip(x,y))


def protect(movement,money,selection,clients,goal):
    n=len(selection)
    mat=[[F(1)]*n]+[[movement[i][j] for j in selection] for i in clients]
    need(len(mat)==n)
    mix=weights([a+[F(i==0)] for i,a in enumerate(mat)],n)
    need(min(mix)>0 and sum(mix)==1)
    def value(row):
        return dot(mix,[row[j] for j in selection])
    net=[value(r) for r in money]
    change=[value(r) for r in movement]
    need(all(change[i]==0 for i in clients))
    z=value(goal)
    # constant plus sum of multipliers times movements majorizes goal.
    dual=weights([[r[j] for r in mat]+[goal[k]] for j,k in enumerate(selection)],n)
    need(dual[0]==z and z>0)
    for j,t in enumerate(goal):
        bound=z+dot(dual[1:],[movement[i][j] for i in clients])
        need(bound>=t)
    print(selection, 'net', [round(float(x),9) for x in net],
          'value',float(z), 'shadow',list(map(float,dual[1:])))
    return net,change,z,dual[1:]


def check():
    bank=load(Path(__file__).resolve().parent/'tables')
    pupils=bank[88556]+bank[88557]
    menu=[(64,j) for j in range(-64,64)]+[(-j,64) for j in range(-64,64)]
    data=[[answer(x,q) for q in menu] for x in pupils]
    b,a=[[[r[k] for r in x] for x in data] for k in (0,1)]
    net,_,m,_=protect(b,a,[10,11,124,125,223],range(4),a[3])
    need(min(net[:3])>m and m>F(4,10000))
    _,drift,g,_=protect(b,a,[102,103],[3],a[3])
    need(g>m and max(map(abs,drift))>0)
    avg=[sum(x)/4 for x in zip(*a)]
    pooled,_,z,mult=protect(b,a,[9,10,124,125,205],range(4),avg)
    radius=4*max(map(abs,mult))/F(35,100)
    print('threshold',float(radius),'transfer',[float(z-t) for t in pooled])
    need(z>2*m and F(1367,1000)<radius<F(1368,1000))


if __name__=='__main__':
    check()
