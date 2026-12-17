"""The unit of uncertainty includes both communities, teacher training and clients."""
from renewed import *
from summary import interval, table
from summary import contrasts as compare
from tunnel_grade import exact
from prizes import FAMILIES

READOUT=('board','move','agreement','gain','left','right','raw','magnitude',
         'vs_win_board','vs_win_move','vs_win_match','vs_win_return')
PENALTIES=(.15,18.75)


def grade(work,keys=range(301,341)):
    tests,sign,school,services,rules,components,records,pairs=[],[],[],[],[],[],[],[]
    for n in (8,12):
        v,g,m,e=load(work,n,keys)
        def add(label,z,t8,t12=None):
            tests.append((f'{label}{n}',z,'>',t8 if n==8 or t12 is None else t12))
        def mark(label,goal='common'):
            return v[:,CONTEST.index(goal),SUBJECTS.index(label)]
        def touch(label,goal='designed'):
            return m[:,2,1,1,METHODS.index(goal),READOUT.index(label)]
        def bit(what,how='pursuit'):
            return e[:,SIZES.index(128),TOOLS.index(how),SIGNALS.index(what),0]
        add('cos',mark('angle'),.76)
        add('extra',mark('angle')-mark('angle','neutral'),.60)
        add('found',mark('full'),.84)
        add('move',mark('other','moved')-mark('own','moved'),.60)
        add('paid',mark('revenue')-mark('revenue','moved'),.010,.006)
        add('decisions',mark('weight','blind'),.76)
        add('reuse',touch('agreement','same')-touch('agreement'),.045,.13)
        add('trained',touch('gain')-touch('gain','neutral'),.009,.005)
        add('victory',touch('gain','victory')-touch('gain'),.0007,.0003)
        add('geometry',touch('move'),.86,.76)
        add('repair',bit('bit')-bit('bit','ridge1'),.42,.29)
        add('numbers',bit('one')-bit('bit'),.05)
        add('votes',bit('vote')-bit('bit'),.06)
        for i,task in enumerate(CONTEST):
            q=v[:,i]
            rules.append(dict(nboard=n,goal=task,**dict(zip(SUBJECTS,q.mean(0))),
                              **interval(q[:,SUBJECTS.index('angle')])))
            components.append(dict(nboard=n,goal=task,**dict(zip(FAMILIES,g[:,i].mean(0))),
                                   **interval(q[:,SUBJECTS.index('revenue')])))
        for j,goal in enumerate(METHODS):
            for l in range(3):
                for h,size in enumerate((1,16)):
                    for p,reg in enumerate(PENALTIES):
                        q=m[:,l,h,p,j]
                        success=((q[:,:2]>=.75).all(1)&(q[:,2]>=.8)).astype(float)
                        row=dict(nboard=n,goal=goal,layer=l+1,size=size,reg=reg)
                        data=dict(zip(READOUT,q.mean(0)))
                        school.append(dict(**row,**data,**exact(success)))
                        if (l,h,p)==(2,1,1):
                            iv=exact(success,.05/22)
                            sign.append(dict(**row,**iv,cleared=int(iv['lower']>.8)))
                            for k,x in zip(keys,q):
                                pairs.append(dict(**row,world=k,**dict(zip(READOUT,x))))
        for j,size in enumerate(SIZES):
            for k,how in enumerate(TOOLS):
                for i,kind in enumerate(SIGNALS):
                    h=e[:,j,k,i]
                    services.append(dict(nboard=n,archive=size,estimator=how,source=kind,
                                         full=h[:,1].mean(),**interval(h[:,0])))
        for j,idx in enumerate(keys):
            for i,task in enumerate(CONTEST):
                records.append(dict(nboard=n,world=idx,goal=task,**dict(zip(SUBJECTS,v[j,i]))))
    assert len(tests)==26
    final=compare(work,'rebuild',tests,True)
    for name,rows in [('criteria',sign),('school',school),('answers',services),
                      ('rules',rules),('pay',components),('records',records),('pairs',pairs)]:
        table(work,'rebuild_'+name,rows)
    print(sum(i['cleared'] for i in final),26,sum(i['cleared'] for i in sign),22)


if __name__=='__main__':
    grade(Path(sys.argv[1]))
