# Deployment 1 - France - Manufacturing predictive maintenance

Simulated forward deployment. Country: France. Archetype: manufacturing predictive maintenance.

## Saved skill applied
agency-agents (product-manager specialist per piece).

## Dataset (real, cited, labelled simulated)
UCI AI4I 2020 Predictive Maintenance Dataset (Matzka 2020), CC BY 4.0, 10,000 rows.
`data/ai4i_sample.csv` holds the first 120 real rows. `data/SOURCE.txt` carries the citation.
The plant, the country rollout, and every revenue figure are a simulation. No real client is named.

## What it does
Loads the real rows, scores each machine with a transparent rule scorecard (tool wear, torque, temp delta, RPM, variant), classifies into HIGH / MEDIUM / LOW risk bands, and reports observed failure rates by band. These are counts from the real sample, not model scores.

## Run
```
cd src && python score.py
cd src && python demo_server.py --port 8031   # /health, /summary
DATABASE_URL=... python neon_sync.py            # optional, seeds Neon run row
```
Tests: `cd .. && python -m pytest tests/ -q` (5 passed).

## Fresh-clone check
From a fresh clone: `python -m pytest tests/` passes (5/5).

## Neon
Tables: `deployments`, `deployment_runs`. One row seeded per run via `neon_sync.py`.

## Scope / go-live check
- Scope: rule scorecard + demo endpoint + Neon run log. No model training claimed.
- Risk killed: no accuracy claim; points are planning assumptions.
- Expansion plan: fit a real model on the full 10k rows; add drift monitoring.

## FDC asset ref
Track 4 day 13, deployment 1, France.
