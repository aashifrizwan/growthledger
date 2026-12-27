# GrowthLedger — Digital Banking Growth Intelligence
**Independent portfolio project by Aashif Rizwan · v0.1.0**

GrowthLedger is a fictional Saudi-market digital banking growth lab, built to connect customer acquisition, product activation, lifecycle engagement, experimentation and commercial economics. It does not represent any real bank or real customer. No banking credentials, personal information or employer data are used.

**Public demo:** https://aashifrizwan.github.io/growthledger/

## Run locally
Python 3.11 or 3.12 recommended.
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app:app --host 127.0.0.1 --port 8000
```
Open http://127.0.0.1:8000. The first dashboard request creates the synthetic dataset (may take several seconds). Open /docs for the API contract. Alternatively open **index.html** directly in a browser for the offline version; its data is precomputed and its ledger is local to the page.

## Try the interactive case
Open **Growth case study** in the dashboard for a fictional digital bank management problem, with five analysis tasks and revealable worked answers. [Full case and solution](docs/GROWTH_CASE.md). Open **Sri Lanka opportunity** to explore the country-specific market-entry case and interactive LKR pilot allocation simulator; [market evidence and worked solution](docs/SRI_LANKA_CASE.md).

## Feature map
- Executive overview: digital acquisition, 30-day active customers, simulated transaction volume, contribution.
- Growth funnel: signup, simulated KYC completion, funding, first transaction; channel/region filters.
- Retention: monthly acquisition cohorts, censored incomplete months, behavioural RFM-style segmentation.
- Unit economics: acquisition cost per activated customer, variable contribution, remittance contribution.
- Experimentation: two-proportion z-test, relative lift, confidence interval and decision guidance.
- Growth planning: adjustable spend, signup costs, activation, active contribution and retention; projected payback.
- FinSignal: trailing volume anomaly detection, holdout logistic-regression churn classification.
- FinCore: two isolated sample wallets, mock deposits and transfers, integer minor-unit ledger and balanced postings. No authentication, real identity checks, external transfers, persistence or core banking integrations.

## Architecture
```
Synthetic generator -> pandas metric layer -> FastAPI -> responsive browser dashboard
                          |                     |
                  sklearn / scipy         isolated mock ledger
```
Python, pandas, NumPy, SciPy, scikit-learn, FastAPI and vanilla HTML/CSS/JS. No external frontend assets or live data services. All results use deterministic seed 42 and observation date 2026-12-27. The offline demo is a static snapshot plus client-side scenario, experiment and ledger logic.

## Test
```bash
python -m unittest discover -s tests -v
```

## Deploy the portfolio demo
For a static host, publish the repository root index.html. It works without a backend; it is a synthetic snapshot and not a live data feed. For a backend demo, use the Dockerfile or run uvicorn on a Python hosting service on an assigned port. Do not deploy the unauthenticated ledger as a real service. Hosting accounts are not configured in this repository.

See [case study](docs/CASE_STUDY.md), [metric definitions](docs/METRICS.md) and [portfolio copy](docs/PORTFOLIO.md).
