import unittest
from fastapi.testclient import TestClient
from app import app
class APITest(unittest.TestCase):
    def test_routes_and_sandbox(self):
        c=TestClient(app)
        self.assertEqual(c.get('/').status_code,200)
        self.assertEqual(c.get('/api/experiment').status_code,200)
        self.assertEqual(c.get('/api/experiment?n_a=0').status_code,400)
        a=c.post('/api/sandbox').json(); b=c.post('/api/sandbox').json()
        self.assertNotEqual(a['session'],b['session'])
        r=c.post('/api/sandbox/'+a['session'],json={'kind':'deposit','destination':'wallet-a','minor':10000})
        self.assertEqual(r.status_code,200); self.assertEqual(r.json()['balances']['wallet-a'],10000)
        r=c.post('/api/sandbox/'+a['session'],json={'kind':'transfer','source':'wallet-a','destination':'wallet-b','minor':20000})
        self.assertEqual(r.status_code,400)
        r=c.post('/api/sandbox/'+b['session'],json={'kind':'transfer','source':'wallet-a','destination':'wallet-b','minor':1})
        self.assertEqual(r.status_code,400)
if __name__=='__main__': unittest.main()
