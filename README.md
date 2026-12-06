# OpenHealthContracts

An independent, early-stage open-source prototype for public healthcare contract oversight, inspired by practical administrative challenges in Chile. No institutional endorsement or production deployment is claimed.

## Current functionality
- Stateless REST API for contract financial assessment.
- Remaining budget, utilization thresholds, estimated months to exhaustion and renewal alerts.
- Synthetic examples and automated tests.

Amounts must use a consistent currency. Forecasts assume constant monthly spending and are indicative only. No persistence, authentication or production security is implemented yet.

## Run locally
```sh
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs and try POST /assess with examples/contract.json.

## Tests
```sh
python -m pytest
```

## Project status
New prototype; no public adoption or download metrics are claimed. See ROADMAP.md. Contributions are welcome. MIT license. See README.es.md for Spanish documentation.
