# Case 01 — The acquisition trap

**Fictional management consulting and product-growth case**  
You are the incoming Growth Manager of a simulated digital bank in Saudi Arabia. Leadership is concerned that customer acquisition is not translating into sustainable commercial contribution. The data is GrowthLedger's deterministic dataset, not any actual bank's results.

## Management brief

Leadership has allocated a **maximum SAR 100,000** for a potential acquisition programme. The CEO wants more activated customers, but Finance will only approve scale-up if the channel mix has a credible path to recovering acquisition costs within 12 months. You can recommend a smaller experiment or defer the spend. Referral capacity is limited to 40% of the proposed budget; organic is not assumed to be scalable on demand. No weakening of KYC, customer consent or fraud controls is permitted.

Prepare a 90-day growth plan and a recommendation in 30 minutes. Use the application's funnel, economics, lifecycle, experiment and scenario tabs. Keep filters set to All unless a question says otherwise.

## Questions

1. **Diagnostic:** What is the current overall activation rate? Which transition loses the most people in absolute terms, and which has the highest conditional loss rate? Are these necessarily the same?
2. **Channel economics:** Compare Paid social and Referral. Which channel delivers the lower acquisition cost per activated customer? What does observed net contribution say and what can it not prove?
3. **Planning:** Compare SAR 100,000 in Paid social with SAR 60,000 Paid social + SAR 40,000 Referral. Assume cost per signup of SAR 95 and SAR 45 respectively; use historical activation rates as scenario assumptions; apply the same SAR 8.9891 monthly contribution per active customer, 91% monthly retention, and 12 months. Round acquired signups down to whole customers; use expected activated counts without rounding until the end. Does either mix meet the break-even condition? Use the full nominal budget in the net contribution calculation for conservatism.
4. **Experiment:** Use the experiment lab's illustrative onboarding test (840/2,400 control; 960/2,400 variant). Is the result statistically significant? What guardrails and operational evidence do you need before rollout?
5. **Lifecycle:** Identify two interventions for the Never transacted, Dormant or At risk segments. Define a north-star metric, input metrics and a 90-day plan.

## Worked solution (open after attempting)

### 1. Quantify the bottleneck
- 16,000 signups, 11,963 KYC completions, 8,856 funded and 7,605 activated.
- Overall activation = 7,605 / 16,000 = **47.53%**.
- Largest absolute loss: signup → KYC (4,037; 25.23%).
- Largest conditional loss: KYC → funding (3,107; 25.97%).
- Funding → first transaction: 1,251 lost (14.13%). A compliance-preserving KYC clarity test or a funding journey test is defensible; do not mistake the highest absolute loss for the highest conditional drop-off.

### 2. Compare channel economics
Paid social activation = 42.66%; acquisition cost per activated = SAR 222.70. Referral activation = 52.94%; equivalent cost = SAR 85.00. Referral has the stronger observed acquisition efficiency, but historic cohort ages and selection differ. Organic has the lowest observed activated CAC (SAR 37.24) but scalable acquisition volume is not established. Observed channel contribution is not causal incremental ROI.

### 3. Model spend
Monthly contribution per active = SAR 8.9891; 12-month expected contribution per initially activated customer = 8.9891 × sum(0.91^m, m=0…11) = approximately SAR 67.67.

| Scenario | Signups | Expected activated | Projected contribution | Net after nominal spend |
|---|---:|---:|---:|---:|
| Paid social only | 1,052 | 449 | SAR 30,368 | −SAR 69,632 |
| 60% paid social, 40% referral | 1,519 | 739 | SAR 50,028 | −SAR 49,972 |

The diversified mix improves expected activated customers by about 65% and reduces the modelled loss by about SAR 19,660, but **neither achieves 12-month payback**. Do not recommend spending the full budget merely because one allocation is less negative. Test activation and recurring contribution first, then reassess the economics. Under the scenario, even referral at SAR 85 CAC exceeds its SAR 67.67 expected contribution.

### 4. Interpret the experiment
Control 35%; variant 40%; difference +5 percentage points, relative lift +14.3%. Two-sided p ≈ 0.00035; 95% CI +2.26 to +7.74 percentage points. This is positive synthetic evidence. Before a real rollout, validate the pre-specified endpoint and duration, sample ratio, data quality, acquisition mix, KYC quality, fraud indicators, complaints, unintended exclusion, and operational capacity. No click-through or real-world effect is claimed.

### 5. Recommend a phased growth roadmap
- **Days 1–30:** audit event definitions; diagnose KYC and funding by channel; test clearer instructions without changing compliance checks.
- **Days 31–60:** pilot a consented first-transaction journey and referral incentives with randomised holdouts. Test dormant win-back offers separately.
- **Days 61–90:** reassess activation, incremental contribution and 30-day repeat activity; only expand channels that demonstrate acceptable risk and credible payback.

North star: contribution-generating monthly active customers (proposed, not identical to current trailing-30-day active count). Inputs: activation within 30 days, funded-to-first-transaction conversion, active-customer contribution, retention, activated CAC and payback. Guardrails: verification quality, fraud losses, opt-out rates, complaints, operational capacity and data quality.

This is a synthetic decision-support case. No bank or user financial decision is represented and the scenario is not a forecast of actual bank performance.
