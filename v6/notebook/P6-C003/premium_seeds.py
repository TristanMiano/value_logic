"""Training-seed sensitivity for the ticket intervention on fixed records."""
from premium_eval import compiled,np,sys,ci


def summary(folder):
    r=compiled(folder)
    def get(net='pair',trial='cycle',step=-1,j=3,use=0):
        return r[net,trial][:,step,use,:,j].mean(1)
    for net in ['worth','pair']:
        for j in [3,4,6,13,15]:
            a=r[net,'cycle'][:,:,0,:,j].mean(-1)
            print(net,j,'min, median, max by time',np.quantile(a,[0,.5,1],axis=0).round(4))
        print('same seed switched',sum((get(net,'order')>0)&(get(net)<0)))
    early=get(step=2)
    incident=get()
    print('early negative',sum(early<0),'late positive',sum(incident>0))
    print('direct vs context cents',ci(100*(get(j=6)-get('worth',j=6)),digits=4))
    print('direct plus premium vs context cents',ci(100*(get('worth','plain',j=6,use=2)-get(j=6)),digits=4))
    print('context rotation',np.round(get('pair','cycle',j=4),4))
    print('full factual plus premium vs context cents',ci(100*(get('predict','plain',j=6,use=2)-get(j=6)),digits=4))


if __name__=='__main__':
    summary(sys.argv[1])
