import unittest
import pandas as pd
from growthledger.model import generate,summarize,experiment,AS_OF
from growthledger.ledger import Ledger
from growthledger.risk import risk_demo

class ModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.c,cls.t=generate(600,42)
    def test_order_and_dates(self):
        c=self.c; self.assertTrue((c.kyc.dropna()>=c.loc[c.kyc.notna(),'joined']).all())
        self.assertTrue((c.funded.dropna()>=c.loc[c.funded.notna(),'kyc']).all())
        self.assertTrue((c.activated.dropna()>=c.loc[c.activated.notna(),'funded']).all())
        self.assertTrue((self.t.date<=AS_OF).all())
    def test_funnel_and_totals(self):
        d=summarize(self.c,self.t); f=d['funnel']; self.assertEqual(f,sorted(f,reverse=True))
        self.assertAlmostEqual(d['kpis']['revenue'],self.t.revenue.sum())
        self.assertAlmostEqual(sum(x['net_contribution'] for x in d['channels']),d['kpis']['net_contribution'])
        self.assertEqual(sum(x['customers'] for x in d['segments']),len(self.c))
    def test_cohort_censor(self):
        d=summarize(self.c,self.t)
        for row in d['cohorts']:
            for age,v in enumerate(row['values']):
                if (pd.Period(row['cohort'],freq='M')+age).end_time.normalize()>AS_OF: self.assertIsNone(v)
                elif v is not None: self.assertTrue(0<=v<=100)
    def test_experiment(self):
        r=experiment(); self.assertAlmostEqual(r['lift_pp'],5); self.assertLess(r['p_value'],.05)
        self.assertEqual(experiment(100,100,0,0)['p_value'],1)
        with self.assertRaises(ValueError): experiment(1,2,2,1)
    def test_model(self):
        r=risk_demo(self.c,self.t); self.assertTrue(0<=r['auc']<=1); self.assertGreater(r['test_size'],0)
    def test_ledger(self):
        l=Ledger(); l.deposit('wallet-a',10000); l.transfer('wallet-a','wallet-b',3000)
        self.assertEqual(l.state()['balances'],{'clearing':-10000,'wallet-a':7000,'wallet-b':3000});self.assertTrue(l.state()['balanced'])
        with self.assertRaises(ValueError): l.transfer('wallet-a','wallet-b',8000)
        with self.assertRaises(ValueError): l.deposit('wallet-a',1.5)
        self.assertEqual(len(l.state()['journal']),2)

if __name__=='__main__': unittest.main()
