# Status — paused 5 Dec 2026

## Why paused
Focus moved to DP-700 (exam by 31 Dec 2026), then CS50P (Jan–Feb 2027).
The next part of this project (cycle 3) becomes the CS50P final project.

## Where it stopped
- Excel sources: L0 → L1 (validated + quarantine) → L2 star schema, working.
- Weather source (Open-Meteo archive API) ingested into `l0.raw_weather_data`:
  - 4 regions (North/South/East/West), lineage via `source_url`
  - date range read from the plans, capped at today − 7 days (archive lag)
  - wired into `pipeline.run()`; last run: 1,308 rows (327 per region, 2026-01-01 to 2026-11-23)
- Loader generalized: lineage columns are a parameter (`EXCEL_LINEAGE`, `WEATHER_LINEAGE`).
- Expected pipeline output (to check that nothing broke): 20 / 54 / 17 / 3 / 54 / 0 / 17 / 192 / 54, plus weather 1,308.
- Design doc: `docs/weather_design.md` (frozen).

## What's next (in order)
1. Cycle 3: messy construction-company Excel → mess catalog → one rule per mess type
   (dates, units, multi-value cells, crossed-out values) → clean tables + quarantine report.
2. Weather L1 (typed) and L2: `fact_weather_daily` + `dim_region`, region_key on plans.
3. PySpark + Delta port.
4. Stage 5 incremental loads, Stage 6 reliability, Stage 7 orchestration, Stage 8 dbt.

## How to run
1. Start Docker Desktop, then: `docker compose up -d`
2. Run the pipeline: `uv run python -m energy_data_ingestion_pipeline.pipeline`
3. Tests: `uv run pytest`
