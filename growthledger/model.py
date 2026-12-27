"""Deterministic fictional bank data. All money in SAR, no real customer records."""
import numpy as np
import pandas as pd
from scipy.stats import norm

AS_OF = pd.Timestamp('2026-12-27')
CHANNELS = ['Organic', 'Paid social', 'Search', 'Referral', 'Partners']
COST = dict(zip(CHANNELS,[18,95,82,45,65]))

def generate(n=16000, seed=42):
    rng=np.random.default_rng(seed)
    start=pd.Timestamp('2025-01-01'); days=(AS_OF-start).days
    joined=start+pd.to_timedelta(rng.integers(0,days-30,n),unit='D')
    channel=rng.choice(CHANNELS,n,p=[.25,.27,.19,.17,.12])
    region=rng.choice(['Central','Western','Eastern','Other'],n,p=[.43,.29,.20,.08])
    kyc=rng.random(n)<np.select([channel=='Referral',channel=='Paid social'],[.84,.66],default=.75)
    funded=kyc & (rng.random(n)<.74)
    active=funded & (rng.random(n)<.86)
    # Event occurrence is ordered, and dates are bounded by snapshot.
    kdate=pd.Series(joined+pd.to_timedelta(rng.integers(1,5,n),unit='D')).where(kyc)
    fdate=(kdate+pd.to_timedelta(rng.integers(1,7,n),unit='D')).where(funded)
    adate=(fdate+pd.to_timedelta(rng.integers(1,8,n),unit='D')).where(active)
    customers=pd.DataFrame({'id':np.arange(1,n+1),'joined':joined,'channel':channel,'region':region,'kyc':kdate,'funded':fdate,'activated':adate,'cac':pd.Series(channel).map(COST).astype(float)})
    rows=[]
    for cid, date, ch in customers[['id','activated','channel']].itertuples(index=False,name=None):
        if pd.isna(date): continue
        months=(AS_OF.year-date.year)*12+AS_OF.month-date.month
        propensity=rng.beta(3,2); alive=True
        for m in range(months+1):
            month=date.to_period('M')+m
            if m and rng.random()<.045+(1-propensity)*.06: alive=False
            if not alive or (m and rng.random()>.55+.4*propensity): continue
            count=max(1,int(rng.poisson(2+8*propensity)))
            for j in range(count):
                lo=max(date,month.start_time); hi=min(AS_OF,month.end_time.normalize())
                if hi<lo: continue
                t=lo+pd.Timedelta(days=int(rng.integers(0,(hi-lo).days+1)))
                if m==0 and j==0: t=date
                kind=rng.choice(['Card','Transfer','Remittance'],p=[.7,.22,.08])
                amount=round(float(rng.lognormal(4.6 if kind=='Card' else 6.3,.8)),2)
                revenue=amount*({'Card':.012,'Transfer':.0015,'Remittance':.009}[kind]) + (2 if kind=='Remittance' else 0)
                cost=amount*({'Card':.004,'Transfer':.0005,'Remittance':.003}[kind])+.18
                rows.append((cid,t,kind,amount,round(revenue,2),round(cost,2)))
    tx=pd.DataFrame(rows,columns=['id','date','type','amount','revenue','cost'])
    return customers,tx

def experiment(n_a=2400,n_b=2400,a=840,b=960):
    if min(n_a,n_b)<=0 or not(0<=a<=n_a and 0<=b<=n_b): raise ValueError('Invalid sample or conversions')
    pa,pb=a/n_a,b/n_b; pooled=(a+b)/(n_a+n_b)
    se=(pooled*(1-pooled)*(1/n_a+1/n_b))**.5
    diff=pb-pa; p=2*norm.sf(abs(diff/se)) if se else 1
    ci=1.96*(pa*(1-pa)/n_a+pb*(1-pb)/n_b)**.5
    return {'control':pa,'variant':pb,'lift_pp':100*diff,'relative_lift':diff/pa if pa else None,'p_value':float(p),'ci_low_pp':100*(diff-ci),'ci_high_pp':100*(diff+ci),'recommendation':'Positive signal; check guardrails before rollout' if p<.05 and diff>0 else 'Negative signal; retain control' if p<.05 and diff<0 else 'Inconclusive; avoid premature rollout'}

def cohort_table(c,t):
    # Share of all acquired users transacting in month k after signup, not survival.
    base=c[['id','joined']].copy(); base['cohort']=base.joined.dt.to_period('M')
    events=t[['id','date']].merge(base,on='id'); events['month']=events.date.dt.to_period('M')
    events['age']=(events.month.astype('int64')-events.cohort.astype('int64'))
    counts=events.groupby(['cohort','age']).id.nunique(); sizes=base.groupby('cohort').id.nunique()
    out=[]
    for cohort,size in sizes.items():
        vals=[]
        for age in range(12):
            period=cohort+age
            vals.append(round(100*counts.get((cohort,age),0)/size,1) if period.end_time.normalize()<=AS_OF else None)
        out.append({'cohort':str(cohort),'size':int(size),'values':vals})
    return out

def summarize(c,t):
    n=len(c); act=int(c.activated.notna().sum()); rev=float(t.revenue.sum()); variable=float(t.cost.sum()); spend=float(c.cac.sum()); contribution=rev-variable
    recent=t[t.date>=AS_OF-pd.Timedelta(days=29)]; mau=int(recent.id.nunique())
    funnel=[n,int(c.kyc.notna().sum()),int(c.funded.notna().sum()),act]
    monthly=t.assign(month=t.date.dt.strftime('%Y-%m')).groupby('month').agg(revenue=('revenue','sum'),cost=('cost','sum'),transactions=('id','size'),active=('id','nunique')).reset_index()
    acq=c.assign(month=c.joined.dt.strftime('%Y-%m')).groupby('month').agg(signups=('id','size'),spend=('cac','sum')).reset_index(); monthly=monthly.merge(acq,on='month',how='outer').fillna(0).sort_values('month')
    channels=[]
    for ch,g in c.groupby('channel'):
        tt=t[t.id.isin(g.id)]; a=int(g.activated.notna().sum()); s=float(g.cac.sum()); r=float(tt.revenue.sum()-tt.cost.sum()); channels.append({'channel':ch,'signups':len(g),'activated':a,'activation_rate':a/len(g),'cac':s/a if a else None,'contribution':r,'net_contribution':r-s})
    agg=t.groupby('id').agg(last=('date','max'),frequency=('id','size'),monetary=('revenue','sum')).reset_index(); agg['recency']=(AS_OF-agg['last']).dt.days
    agg['segment']=np.select([agg.recency>90,agg.recency>30,(agg.frequency>=agg.frequency.median()) & (agg.monetary>=agg.monetary.median())],['Dormant','At risk','High value'],default='Engaged')
    seg=agg.groupby('segment').agg(customers=('id','size'),revenue=('monetary','sum')).reset_index().to_dict('records'); seg.append({'segment':'Never transacted','customers':n-len(agg),'revenue':0})
    rem=t[t.type=='Remittance']; remittance={'transactions':len(rem),'volume':float(rem.amount.sum()),'revenue':float(rem.revenue.sum()),'contribution':float(rem.revenue.sum()-rem.cost.sum())}
    last3=monthly[monthly.month<AS_OF.strftime('%Y-%m')].tail(3)
    margin_per_active=float((last3.revenue-last3.cost).sum()/max(last3.active.sum(),1)); last_month=float(last3.revenue.mean()) if len(last3) else 0
    return {'kpis':{'signups':n,'activated':act,'activation_rate':act/n if n else 0,'mau':mau,'volume':float(t.amount.sum()),'revenue':rev,'acquisition_spend':spend,'contribution':contribution,'net_contribution':contribution-spend,'cac':spend/act if act else None,'margin_per_active_month':margin_per_active,'revenue_baseline':last_month},'funnel':funnel,'monthly':monthly.to_dict('records'),'channels':channels,'cohorts':cohort_table(c,t),'segments':seg,'remittance':remittance}

if __name__=='__main__':
    c,t=generate(); print(len(c),len(t),summarize(c,t)['kpis'])
