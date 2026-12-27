"""Synthetic analytics: anomaly flags and a leakage-aware churn demonstration."""
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from .model import AS_OF

def risk_demo(c,t):
    cutoff=AS_OF-pd.Timedelta(days=60)
    before=t[t.date<=cutoff]; after=t[t.date>cutoff]
    features=before.groupby('id').agg(last=('date','max'),frequency=('id','size'),revenue=('revenue','sum')).reset_index()
    features['recency']=(cutoff-features['last']).dt.days
    features['churn']=(~features.id.isin(after.id)).astype(int)
    if len(features)<50 or features.churn.nunique()<2: return None
    x=features[['recency','frequency','revenue']]; y=features.churn
    xtr,xte,ytr,yte=train_test_split(x,y,test_size=.3,random_state=42,stratify=y)
    model=make_pipeline(StandardScaler(),LogisticRegression(max_iter=500)); model.fit(xtr,ytr)
    score=roc_auc_score(yte,model.predict_proba(xte)[:,1])
    daily=t.groupby('date').amount.sum().reindex(pd.date_range(t.date.min(),AS_OF),fill_value=0)
    rolling=daily.shift(1).rolling(28,min_periods=14); mean=rolling.mean(); sd=rolling.std().replace(0,np.nan); z=(daily-mean)/sd
    flags=pd.DataFrame({'date':daily.index.strftime('%Y-%m-%d'),'volume':daily.values,'z':z.values}).dropna(); flags=flags[flags.z.abs()>3].sort_values('date',ascending=False).head(10)
    return {'auc':float(score),'test_size':len(yte),'churn_rate':float(y.mean()),'flags':flags.to_dict('records'),'cutoff':str(cutoff.date())}
