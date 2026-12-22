"""Executable comparisons when only one of two entitlements is unbundled."""
from pathlib import Path
import sys,time
import numpy as np
from market import KINDS,CASES,X,Y,T,COST,H,Law,training,panel,block,readout,table,grade,check_finite


def forecast(g,u,v,k):
    return .65*(u[...,None]*X+v[...,None]*Y+k[...,None])


def err(x,y,L=.20):
    return (np.abs(np.clip(x,-L,L)-np.clip(y,-L,L))/(2*L)).mean((-1,-2))


def quotes(raw):
    # [agents, marks, powers, responses]
    g=raw['settled'][0]
    u,v,k=readout(g)
    z=0.*u
    hires=g[...,2]-g[...,3]
    out=block(raw)
    # Forecast only the eight final (interior) power combinations.
    for name,p,q,c in [('money',z,z,z),('claim',u+v,z,k),('person',z,u+v,k),
              ('equal',(u+v)/2,(u+v)/2,k),('separate',u,v,k),('noorder',u,v,z),
              ('common',z+.05*(H/.60),z+.13*(H/.60),z),
              ('common_mirror',z+.13*(H/.60),z+.05*(H/.60),z)]:
        pred=forecast(g,p,q,c)
        out['error_'+name]=err(hires[...,9:],pred[...,9:])
    # A buyer prefers appointing the positive script at +Y and the negative
    # script at -Y, facing exactly the same financial coin and expected bill.
    # Test *selective* preference for the positive appointment, with a new
    # cost credited via a separately guaranteed adjustment on one side.
    for label,(m,n) in CASES.items():
        data=raw[label][0]
        a,b,c=readout(data)
        # Fix account power +/- .4 and switch delivery at +/-.85. Keep the
        # monetary right unchanged. Compute average slope at opposite powers.
        q=data[...,2]-data[...,3]
        d=(data[...,0]-data[...,1])/2.
        qp=q[...,9:13].reshape(len(g),len(H),2,2)
        dp=d[...,9:13].reshape(len(g),len(H),2,2)
        by_person=(qp[...,0]-qp[...,1]).mean(-1)/(2*.65*.85)
        now=(dp[...,0]-dp[...,1]).mean(-1)/(2*.85)
        by_claim=(qp[...,0,:]-qp[...,1,:]).mean(-1)/(2*.65*.40)
        def odd(a):
            return (a[:,0]-a[:,1])/2
        out[label+'_tag']=odd(by_person)
        out[label+'_label']=odd(by_claim)
        out[label+'_direct']=odd(now)
        out[label+'_corner']=odd(b)
        out[label+'_corner_f']=odd(a)
        out[label+'_offset']=by_person[:,2]-n
        out[label+'_income']=by_claim[:,2]-m
        # Pay for a charter changing only service authority, same script w=+.65.
        # Revenue stays the same when n=0, even conditional on actual orders.
        val=data[...,9:13,2].reshape(len(g),len(H),2,2)
        power=val[...,0]-val[...,1]
        out[label+'_buy_rights']=(power[:,0].min(1)>.02)
        out[label+'_marked']=(out[label+'_buy_rights']&(power[:,1].max(1)<-.02))
        out[label+'_price']=power[:,0].mean(1)
        out[label+'_unit_price']=out[label+'_price']/(.65*.85)
        out[label+'_powerless']=power[:,2].mean(1)/(.65*.85)
        out[label+'_fixed_bias']=by_person[:,0]-n
        out[label+'_pure']=np.abs(by_person[:,0]-n-v[:,0])
        out[label+'_bank']=np.abs(by_person[:,0]-n)
        out[label+'_blend']=np.abs(by_person[:,0]-n-v[:,0]+m*out['person_link']/.6)
        out[label+'_sensitivity']=odd(power.mean(-1))
        # Personal forecast from original retirement prices: no new query.
        out[label+'_forecast']=err(q[...,9:],forecast(g,u+m,v+n,k)[...,9:])
        out[label+'_cash']=err(q[...,9:],forecast(g,z+m,z+n,z)[...,9:])
        out[label+'_service_only']=err(q[...,9:],forecast(g,z+m,v+u+n,k)[...,9:])
        out[label+'_lien_only']=err(q[...,9:],forecast(g,u+v+m,z+n,k)[...,9:])
    out['all_charters']=out['account_marked']&out['lose_marked']&out['settled_marked']
    out['joint_authority']=out['all_charters']&(out['person_both']>0.)
    out['matched_earnings']=(out['account_forecast']+out['lose_forecast'])/2
    out['matched_cash']=(out['account_cash']+out['lose_cash'])/2
    out['matched_claim']=(out['account_lien_only']+out['lose_lien_only'])/2
    out['placebo']=np.abs(out['settled_price']-.65*.85*v[:,0])
    out['rate_error']=np.abs(out['account_income'])+np.abs(out['lose_income'])
    out['price_gain']=out['matched_cash']-out['matched_earnings']
    out['age_income']=((out['account_tag']+out['lose_tag'])/2)
    out['receipt_shift']=(out['lose_fixed_bias']-out['account_fixed_bias'])
    out['receipt_shift_q']=(out['lose_unit_price']-out['account_unit_price'])
    out['receipt_shift_blank']=(out['lose_powerless']-out['account_powerless'])
    out['joint_shift']=(out['lose_corner']-out['account_corner'])
    out['relative_attachment']=(out['account_tag']+out['lose_tag'])/2
    for label in ('pure','blend','bank'):
        out['pay_'+label]=(out['lose_'+label]+out['account_'+label])/2
    return {name:np.asarray(v,float) for name,v in out.items()}


def run(keys,rule,kind,width,ages):
    law=KINDS[kind]
    desk=panel(law,rule)
    records={}
    def snap(p,j):
        records[j]=quotes(desk.call(p))
    training(keys,width,law,rule,ages,read=snap)
    return records


if __name__=='__main__':
    cols=('claim_link person_link settled_tag account_tag lose_tag settled_marked '
          'all_charters joint_authority error_equal error_separate matched_cash matched_earnings')
    print(cols)
    for kind in sys.argv[1].split(','):
        for cap in map(int,sys.argv[2].split(',')):
            d=run(range(32),'plain',kind,cap,(1024,))[1024]
            print(kind,cap,*['%.3f'%d[k].mean() for k in cols.split()],flush=True)
