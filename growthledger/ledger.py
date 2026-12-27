"""Session-only, simulated SAR ledger. Integer minor units; atomic postings."""
from dataclasses import dataclass, field
from threading import RLock
import uuid

@dataclass
class Ledger:
    balances: dict = field(default_factory=lambda:{'clearing':0,'wallet-a':0,'wallet-b':0})
    journal: list = field(default_factory=list)
    lock: RLock = field(default_factory=RLock,repr=False)
    def post(self,source,destination,minor,kind):
        with self.lock:
            if source==destination or source not in self.balances or destination not in self.balances: raise ValueError('Invalid accounts')
            if type(minor) is not int or minor<=0 or minor>10_000_000: raise ValueError('Invalid amount')
            if source!='clearing' and self.balances[source]<minor: raise ValueError('Insufficient simulated funds')
            self.balances[source]-=minor; self.balances[destination]+=minor
            record={'id':uuid.uuid4().hex[:12],'type':kind,'debit':source,'credit':destination,'amount_minor':minor,'postings':{source:-minor,destination:minor}}
            self.journal.append(record); return record
    def deposit(self,destination,minor):
        if destination=='clearing': raise ValueError('Invalid wallet')
        return self.post('clearing',destination,minor,'mock funding')
    def transfer(self,source,destination,minor):
        if 'clearing' in (source,destination): raise ValueError('Wallets only')
        return self.post(source,destination,minor,'internal transfer')
    def state(self):
        with self.lock: return {'balances':self.balances.copy(),'journal':list(self.journal),'balanced':sum(self.balances.values())==0}
