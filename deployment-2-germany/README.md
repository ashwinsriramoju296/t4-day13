# Deployment 2 - Germany - Automotive supplier quality gate

Simulated forward deployment. Country: Germany. Archetype: automotive supplier quality gate.

## Saved skill applied
agency-agents (product-manager specialist per piece).

## Dataset (real, cited, labelled simulated)
UCI Steel Plates Faults (Buscema, Terzi, Tastle 2010), 1,941 instances, 27 features, 7 fault types.
`data/steel_sample.csv` holds the first 120 real rows converted to CSV. `data/SOURCE.txt` carries the citation.
The plant, the supplier quality process, and every revenue figure are a simulation. No real client is named.

## What it does
Loads the real rows, scores each plate with a transparent rule scorecard (edges, empty index, thickness, luminosity, outside-global index, steel type), classifies into HIGH / MEDIUM / LOW risk bands, and reports observed fault rates by band and fault type. Counts from the real sample.

## Run
```
cd src && python score.py
cd src && python demo_server.py --port 8032   # /health, /summary
DATABASE_URL=... python neon_sync.py
```
Tests: `cd .. && python -m pytest tests/ -q` (5 passed).

## Fresh-clone check
From a fresh clone: `python -m pytest tests/` passes (5/5).

## Neon
Tables: `deployments`, `deployment_runs`. One row seeded per run via `neon_sync.py`.

## Scope / go-live check
- Scope: rule scorecard + demo endpoint + Neon run log.
- Risk killed: no accuracy claim.
- Expansion plan: train a classifier on the full 1,941 rows; add SPC charts.

## FDC asset ref
Track 4 day 13, deployment 2, Germany.
