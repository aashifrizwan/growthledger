# Growing a digital bank: from acquisition to profitable engagement

**Independent case study — Aashif Rizwan.** This is a simulated business problem, not a client engagement or a claim of results at D360.

## Objective
A fictional digital bank has acquired 16,000 customers but needs to turn those customers into active, commercially sustainable relationships. The growth team must identify the largest controllable funnel loss, select the best investment opportunities and test improvements.

## Baseline
In the deterministic all-channel scenario, 7,605 customers (47.5%) activate; 3,398 transact in the trailing 30 days. Across observed transactions the model generates SAR 759,605 in revenue and SAR 460,624 in variable contribution. Acquisition spend is SAR 976,248, leaving negative observed contribution after acquisition of SAR 515,624. These results intentionally illustrate why signup growth is not enough. This is not a bank P&L: fixed overhead, cost of funds and other material costs are excluded.

## Growth plan
1. **Activation:** inspect step losses by channel and region. Prioritise clearer KYC guidance and first-funding prompts; maintain verification controls.
2. **Engagement:** use first transaction as a leading activation milestone, then track recurring transaction activity. Personalise reminders based on customer behaviour and consent.
3. **Retention:** examine acquisition cohorts rather than only aggregate active users. Pilot opt-in win-back journeys for dormant customers and relevant value propositions for newly funded customers.
4. **Economics:** evaluate acquisition cost per activated user and contribution by channel; do not use historical channel contribution as causal ROI. Model investment payback with sensitivity to activation, retention and transaction margin.
5. **Experimentation:** fictional onboarding experiment: 840/2,400 control vs 960/2,400 variant, a five percentage point lift (35% to 40%). Validate power, guardrails, sample ratio and implementation quality before any real rollout.
6. **Measurement:** north star: contribution-generating active customers (proposed); inputs: activation, MAU, retention and margin; guardrails: application completion quality, customer complaints, opt-outs, fraud loss and operational capacity. Not all guardrails are simulated in this prototype.

## Quarterly roadmap
| Priority | Initiative | Measure | Decision |
|---|---|---|---|
| P1 | Onboarding clarity test | First transaction within 30 days | Roll out only after statistically and commercially meaningful lift, acceptable guardrails |
| P1 | Funding to transaction lifecycle journey | First transaction, unsubscribe rate | Compare randomised holdout |
| P2 | Channel allocation experiment | Incremental activated CAC and contribution | Reallocate only with comparable measurement |
| P2 | Retention and reactivation | 30/60/90-day activity | Use opt-in, test incrementality |
| P3 | Anomaly monitoring | False positives, time to investigate | Validate thresholds on actual permitted data before production |

## Technical learning
The project makes business definitions explicit, separates transaction volume from revenue, censors incomplete retention periods, uses a disjoint customer holdout for the synthetic churn model, and represents mock wallet transfers as balanced postings in integer minor units. It demonstrates an ability to reason across business, product, analytics and engineering without pretending to operate a bank.

## Limitations
Synthetic customer behaviour is generated from assumptions; no external validity or production model performance is claimed. A single observation date and a simplified cost model are used. Real adoption requires compliant data, security, consent, operational controls, authorised integrations, prospective experimentation and independent model validation.
