# Deployment 3 - Italy - Luxury retail demand forecast

Simulated forward deployment. Country: Italy. Archetype: luxury retail demand forecast.

## Saved skill applied
agency-agents (product-manager specialist per piece).

## Dataset (real, cited, labelled simulated)
UCI Online Retail (Chen 2015), CC BY 4.0, 541,909 line items, 8 columns, 1 Dec 2010 to 9 Dec 2011.
`data/online_retail_italy_sample.csv` holds 120 real line items with Country = Italy. `data/SOURCE.txt` carries the citation.
The brand, the demand-forecast product, and every revenue figure are a simulation. No real client is named.

## What it does
Loads the real Italy line items, aggregates quantity and value by product, and produces a transparent 7-day moving-average forecast per top product by quantity. Reports totals, unique products/customers, date range.

## Run
```
cd src && python score.py
cd src && python demo_server.py --port 8033   # /health, /summary
DATABASE_URL=... python neon_sync.py
```
Tests: `cd .. && python -m pytest tests/ -q` (4 passed).

## Fresh-clone check
From a fresh clone: `python -m pytest tests/` passes (4/4).

## Neon
Tables: `deployments`, `deployment_runs`. One row seeded per run via `neon_sync.py`.

## Scope / go-live check
- Scope: aggregation + moving-average forecast + demo endpoint + Neon run log.
- Risk killed: no ML claim; forecast is a moving average.
- Expansion plan: add seasonality and promo effects; validate on held-out weeks.

## FDC asset ref
Track 4 day 13, deployment 3, Italy.
