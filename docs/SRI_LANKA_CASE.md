# Case 02 — The Sri Lankan digital banking opportunity

**Market entry and product growth simulation | fictional venture | LKR**

You are growth and product strategy lead for a proposed Sri Lankan digital banking proposition operated through an appropriately licensed partner. You have a maximum **LKR 12 million** for a 90-day pilot programme: LKR 3 million for fixed setup, integration, research and controls, and LKR 9 million for customer acquisition. Leadership wants at least 8,000 expected activated customers and a positive 12-month modelled contribution after the pilot budget. Remittance acquisition is capped at 60% of acquisition spend pending partner capacity validation.

You are not launching a real bank. Commercial assumptions below are invented for learning, not forecasts, observed bank metrics, actual fee schedules or regulatory advice.

## The real market evidence

| Evidence | Implication to investigate |
|---|---|
| 81.69% of adults (15+) had a financial institution or mobile money account in 2024. [World Bank Global Findex](https://data.worldbank.org/indicator/FX.OWN.TOTL.ZS?locations=LK) | Prioritise activation and becoming a preferred account, not merely signups. Account ownership is not active digital banking usage. |
| Sri Lanka received USD 8.0762 billion in workers' remittances in 2025. Saudi Arabia was reported at USD 199.2 million in Q4 2025. [CBSL Q4 2025 remittances bulletin, p. 2](https://www.cbsl.gov.lk/sites/default/files/cbslweb_documents/statistics/workers_remittances_and_labour_migration_bulletin_2025_q4_e.pdf) | Investigate remittance recipient households and authorised sender partners. National flows are not market size available to the venture. |
| CEFTS represented 55% of retail payment value in 2025, versus 50% in 2024. [CBSL Annual Economic Review 2025, p. 79](https://www.cbsl.gov.lk/sites/default/files/cbslweb_documents/publications/aer/2025/en/Full_Text.pdf#page=105) | Existing real-time payment infrastructure is important to product and integration discovery. |
| LANKAQR is a national QR payment standard; payment services have licensing requirements. [CBSL Payments and Settlement Systems](https://www.cbsl.gov.lk/en/financial-system/financial-infrastructure/payments-and-settlements-systems) | Assess access through a licensed partner, applicable authorisations, operational constraints and reconciliation. Do not assume direct access or permission. |
| FriMi offers digital banking, wallet and transfers with Sinhala, Tamil and English. [FriMi FAQs](https://www.frimi.lk/faqs). Flash offers digital account opening, QR payments and budgeting. [Commercial Bank Flash](https://www.combank.lk/services/flash-digital-bank-account) | A mobile app, trilingual UX and QR alone do not establish differentiation. Compare service quality and economics through actual research. |
| CBSL's 2024–2028 financial literacy roadmap promotes informed and responsible usage. [CBSL roadmap](https://www.cbsl.gov.lk/en/news/central-bank-launches-financial-literacy-roadmap-of-sri-lanka-2024-2028) | Design clear fee disclosures, assisted onboarding and responsible customer education. |

Historical source figures are explicitly dated; they are not live figures.

## Three propositions (fictional inputs)

| Proposition | Cost per acquired signup (LKR) | Activation | Monthly net variable contribution per active (LKR) | Monthly retained active share |
|---|---:|---:|---:|---:|
| Remittance recipients | 850 | 70% | 480 | 94% |
| Salary and household budgeting | 650 | 70% | 350 | 93% |
| Everyday QR payments | 450 | 45% | 140 | 85% |

Activation is a first qualifying transaction within the modelled pilot cohort. Monthly contribution is a synthetic input after variable costs; the model does not derive it from actual interchange, FX or remittance fees. Assume one acquired cohort at month 1, geometric activity retention, no additional spend or cohorts, no terminal value, and no discounting. Full 12-month net deducts the entire LKR 12 million nominal budget (including fixed setup). Actual launch timing, ongoing overhead, tax, liquidity, credit, losses and regulatory costs are excluded. Sensitivity case reduces activation and margin by 20% relative and retention by five percentage points.

## Your tasks

1. Define the market problem: why is another bank app not a sufficient proposition? Which segment would you investigate first, and why?
2. Compare the three propositions based on activated CAC and 12-month contribution per activated customer. What is not captured in those metrics?
3. Design an allocation: compare 100% QR acquisition with 60% remittance, 30% salary and 10% QR. Use the interactive LKR simulator. Meet the 60% remittance cap, 8,000 activation target and positive contribution objective. Stress-test your solution.
4. Define a differentiated MVP: recipient-led remittance notifications and transparent status, everyday payments, budgeting and optional goal pockets; design consent, clear fees, multilingual support and assisted recovery. Describe which capabilities belong to the licensed partner, and how you would validate access.
5. Design a 90-day pilot and evaluation plan. Define the north-star metric, inputs, guardrails and criteria for deciding to expand or stop.

## Worked solution

Cost per activated is signup cost divided by activation; 12-month contribution per initial activation is monthly margin × Σ(retention^m), for m = 0…11.

| Proposition | Activated CAC | 12-month contribution per activation | Contribution / activated CAC |
|---|---:|---:|---:|
| Remittance recipients | 1,214 | 4,193 | 3.45× |
| Salary and budgeting | 929 | 2,907 | 3.13× |
| Everyday QR | 1,000 | 801 | 0.80× |

| Allocation (remittance/salary/QR) | Expected activations | 12-month projected contribution | After full budget |
|---|---:|---:|---:|
| 0/0/100% | 9,000 | 7.21m | −4.79m |
| 60/30/10% | 8,254 | 27.81m | +15.81m |
| 60/30/10%, downside | 6,603 | 13.98m | +1.98m |

The mixed allocation satisfies both illustrative base targets but misses the activation target under downside. It is not proof that the real project can earn a profit. Recommend staged, reversible pilots rather than committing the entire budget upfront; validate the most uncertain inputs first. National remittance flows alone do not indicate accessible market share.

**Product strategy:** Pilot a remittance-recipient proposition with optional household budgeting and reliable local payment utility. Partner bank must hold regulated accounts and own applicable onboarding and control obligations; any service provider roles, permissions and contractual obligations need qualified review. Verify channel economics and recipient demand independently. Use customer research to validate needs, not nationality-based assumptions.

**90-day roadmap:** Days 1–30: interview recipients, workers abroad and merchant/partner teams; research competitors, establish compliance and operational path, test low-fidelity multilingual journeys and instrument funnel. Days 31–60: run a limited authorised pilot or simulation with an explicit cohort and consent; test message clarity, first-payment prompts, failure recovery and fee transparency. Days 61–90: assess repeated activity, incremental contribution, complaints, fraud controls, error rates and accessibility. Scale only after actual measured conversion, margin and partner capacity support the case.

North star: recurring contribution-generating active customers. Inputs: recipient-to-first-transaction activation, repeat payment rate, activated CAC, contribution/active, retention and service reliability. Guardrails: complaints, fraud loss, compliance review quality, accessibility, opt-outs, unresolved transfer failures and data protection. No sensitive customer information is used in GrowthLedger.
