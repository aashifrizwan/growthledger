# Metric definitions & assumptions

Snapshot: 27 December 2026. All numbers are synthetic. Currency SAR.

| Metric | Definition |
|---|---|
| Acquired | Unique generated signups, including customers who did not pass mock KYC |
| Activation | First transaction milestone / acquired customers |
| MAU | Customers transacting at least once in trailing 30 calendar days, inclusive |
| Acquisition cost / activated | All acquisition spend / activated customers (not cost per signup) |
| Revenue | Simulated fees / interchange per transaction, not transaction value |
| Contribution | Revenue less simulated variable transaction costs |
| Net contribution | Contribution less acquisition spend; excludes fixed overhead, regulatory costs, credit, taxes and funding costs |
| Cohort month M0 | Share of original signup cohort transacting in its signup calendar month |
| RFM-style segment | Dormant if recency >90 days; at risk if >30 days; high value if recent and both frequency/revenue at least the transactor median; otherwise engaged |
| Churn classifier target | No transaction in 60 days after cutoff, among customers with transactions before cutoff |
| Remittance | Synthetic transaction type; no corridors, exchange rates or transfers of funds |
| Scenario LTV proxy | Cumulative margin over chosen horizon with assumed constant monthly margin and geometric retention; not a validated lifetime value forecast |
| Payback | First projected month cumulative contribution matches acquisition spend |

December 2026 is incomplete and excluded from complete-month trend and cohort cells. Historical channel net contribution reflects differing cohort ages; do not interpret it as causal channel ROI. Experiment example is fictional and independent of generated customers. Normal approximation assumes independent binary outcomes and sufficient counts; very small samples require an exact method.
