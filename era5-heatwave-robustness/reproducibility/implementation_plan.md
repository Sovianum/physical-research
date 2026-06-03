# ERA5 Heatwave Robustness Implementation Plan

This document is the product-level plan for implementing the ERA5 heatwave robustness project in separate PRs.

## Goal

Build a reproducible research pipeline that starts from ERA5 hourly 2m temperature over Europe and ends with a short research note showing which heatwave trend conclusions are robust or fragile under different definitions, baselines, duration thresholds, temperature metrics, and regional aggregation choices.

Primary scientific question:

> How does the conclusion about the growth of European heatwave frequency and intensity in ERA5 depend on heatwave definition, baseline period, percentile threshold, event duration, temperature metric, and spatial aggregation?

Primary v1 scope:

- Data source: Copernicus CDS `reanalysis-era5-single-levels`.
- Required variables: `2m_temperature` and `land_sea_mask`.
- Optional extension variable: `2m_dewpoint_temperature`.
- Main period: 1979-2025.
- Primary regions: AR6 land `WCE`, `MED`, `EEU`.
- Secondary aggregate: Europe land-only.
- Primary daily window: UTC calendar day.
- Season: MJJAS.
- Baseline: 1979-2008.
- Primary event duration: at least 3 consecutive days.
- Sensitivity duration: at least 5 consecutive days.
- Output claim style: "in ERA5 reanalysis under definition X, baseline Y, and region Z", not direct health-impact or observational-truth claims.

## PR Roadmap

### PR 1: Project Plan And Execution Skeleton

- [x] Add this plan as the canonical roadmap under `reproducibility/`.
- [x] Keep existing package entrypoint as a smoke/no-op or minimal CLI placeholder.
- [x] Decide final public CLI command names before implementation starts.
- [x] Confirm generated data, figures, notebooks, and reports remain gitignored.
- [x] Acceptance: repository still contains no implementation beyond the existing skeleton and this plan.

PR 1 decisions:

- Canonical roadmap: `reproducibility/implementation_plan.md`.
- Existing entrypoint remains a no-op skeleton until implementation PRs begin.
- Public CLI command names for later PRs: `download`, `preprocess`, `metrics`, `trends`, `figures`, `report`, `run-smoke`.
- Generated paths remain gitignored: `data/raw/`, `data/interim/`, `data/processed/`, and `figures/`.

### PR 2: Config Schema And Runbook

- [x] Add committed config files for data request, regions, baselines, heatwave definitions, and pipeline paths.
- [x] Document all defaults in a runbook.
- [x] Define the design matrix explicitly: region, definition family, baseline, percentile, duration, season, and aggregation mode.
- [x] Define the first output file contract for raw manifests.
- [x] Acceptance: configs can be read by a tiny validation command, but no scientific processing is implemented yet.

PR 2 decisions:

- Config format: TOML with `tomllib` on Python 3.11+ and conditional `tomli` support for Python 3.10.
- Config files: `configs/data_request.toml`, `configs/regions.toml`, `configs/baselines.toml`, `configs/heatwave_definitions.toml`, `configs/paths.toml`, `configs/design_matrix.toml`, and `configs/output_contracts.toml`.
- Runbook: `reproducibility/runbook.md`.
- Tiny validation command: `python -m era5_heatwave_robustness validate-config`.
- Configured baseline: `baseline_1979_2008` only.
- Configured season: `MJJAS` only.
- Configured definition family: `relative_tx_percentile` only.
- Configured design slice: `relative_tx_percentile` only.
- Configured output contract: `raw_manifest` only.
- Default daily/interim storage: NetCDF.
- Europe bbox: north 72.0, west -25.0, south 34.0, east 45.0.
- Full-run raw partitioning: one ERA5 file per year.

### PR 3: CDS Download Infrastructure

- [ ] Implement CDS request builder for ERA5 single-level hourly data.
- [ ] Add credential preflight for `$HOME/.cdsapirc` or `CDSAPI_URL`/`CDSAPI_KEY`.
- [ ] Require manual CDS terms acceptance and fail with a clear message when access is not ready.
- [ ] Add deterministic raw filenames and JSON request sidecars.
- [ ] Add data manifest records with dataset, variables, bbox, years, file size, checksum, and retrieval timestamp.
- [ ] Add smoke download mode for one small time/space request.
- [ ] Acceptance: `download --dry-run` writes only request metadata; real `download` is optional and never required in CI.

### PR 4: Hourly To Daily Preprocessing

- [ ] Load ERA5 NetCDF output with xarray/dask.
- [ ] Normalize coordinate names and longitude convention.
- [ ] Convert 2m temperature from Kelvin to Celsius.
- [ ] Validate hourly continuity and report missing hours clearly.
- [ ] Aggregate hourly data to UTC daily `TX`, `TN`, and `TG`.
- [ ] Preserve or derive land fraction from `land_sea_mask`.
- [ ] Persist daily products in `data/interim/` as NetCDF or Zarr.
- [ ] Acceptance: synthetic hourly fixture produces exact expected `TX`, `TN`, `TG`; raw inputs are never modified.

### PR 5: Region Masks And Area Weights

- [ ] Configure `regionmask` AR6 land regions for `WCE`, `MED`, and `EEU`.
- [ ] Add Europe land-only aggregate from configured bbox plus land fraction.
- [ ] Force regionmask/cache writes into project-local cache or `/tmp`, not hidden home state.
- [ ] Implement weights as `cos(latitude) * land_fraction * region_mask`.
- [ ] Validate longitude wrapping and empty-region failure modes.
- [ ] Acceptance: synthetic grid tests prove weights normalize to 1 and ocean-only cells receive zero weight.

### PR 6: Heatwave Definitions And Thresholds

- [ ] Implement run-length event detection independent of xclim.
- [ ] Implement absolute `TX > 30C` family.
- [ ] Implement calendar-day percentile `TX > p95` family.
- [ ] Implement compound `TX/TN > p95` family.
- [ ] Implement EHF-style `TG` family for v1, with method caveats documented.
- [ ] Implement calendar-day percentile thresholds from baseline years with +/-15-day smoothing.
- [ ] Define deterministic Feb 29 handling.
- [ ] Cross-check selected absolute/compound metrics against xclim where practical.
- [ ] Acceptance: unit tests cover event counts, event days, max duration, percentile thresholds, baselines, and leap-day behavior.

### PR 7: Annual Regional Metrics

- [ ] Build annual metrics over the full design matrix.
- [ ] Compute heatwave days, event count, max duration, mean intensity, peak intensity, and affected land-area fraction.
- [ ] Support the configured MJJAS season.
- [ ] Output a tidy table keyed by region, definition, baseline, percentile, duration, season, aggregation mode, and year.
- [ ] Add reduced offline smoke pipeline from synthetic daily data to annual metrics.
- [ ] Acceptance: smoke run creates a small annual metrics table with all required columns.

### PR 8: Trend And Uncertainty Module

- [ ] Estimate OLS slope per decade for annual metrics.
- [ ] Add Newey-West/HAC confidence intervals.
- [ ] Add deterministic block bootstrap confidence intervals.
- [ ] Add stability labels such as robust positive, robust negative, uncertain, or method-sensitive.
- [ ] Summarize definition spread and document the single-baseline limitation.
- [ ] Acceptance: synthetic known-slope tests recover expected trend; flat-series tests are stable and non-crashing.

### PR 9: Figures And Robustness Matrix

- [ ] Generate region overview figure.
- [ ] Generate processing pipeline schematic.
- [ ] Generate annual heatwave days/events panels by region.
- [ ] Generate slope-by-definition heatmap.
- [ ] Generate baseline context or limitation panel.
- [ ] Generate threshold/duration sensitivity panel.
- [ ] Generate affected-area-fraction time series.
- [ ] Generate uncertainty interval plot for core trends.
- [ ] Generate two or three event sanity-check panels.
- [ ] Generate final robust-vs-fragile conclusions summary.
- [ ] Acceptance: all figures are generated from tables by command, with no hand-edited outputs.

### PR 10: Research Note

- [ ] Add `reports/research_note.md` template or generated report.
- [ ] Include methods, validation, results, robustness checks, limitations, and reproducibility sections.
- [ ] State ERA5/reanalysis caveats and avoid overclaiming.
- [ ] Include a table of design choices and a concise conclusion matrix.
- [ ] Acceptance: one reduced command can regenerate metrics, trends, figures, and the report from a small fixture.

### PR 11: Full Data Run And Analysis Freeze

- [ ] Run the pipeline for the selected ERA5 period and regions.
- [ ] Record raw data manifest and exact config snapshot.
- [ ] Inspect sanity checks before interpreting trends.
- [ ] Freeze primary figures and trend tables for v1.
- [ ] Update the report with actual results.
- [ ] Acceptance: raw-to-report run is reproducible from committed code/config plus external ERA5 data.

### PR 12: Optional Extensions

- [ ] Add humidity-aware metrics using 2m dewpoint temperature.
- [ ] Add local-day sensitivity for one or more regions.
- [ ] Add ERA5-Land land-only comparison as a dataset-dependence appendix.
- [ ] Add 1950-1978 sensitivity appendix with explicit observing-system caveats.
- [ ] Acceptance: extensions are clearly separated from v1 headline conclusions.

## Test Strategy

- Unit tests: temperature conversion, hourly-to-daily aggregation, run-length event logic, percentile threshold calculation, leap-day policy, and trend slope estimation.
- Spatial tests: longitude convention, AR6/bbox mask behavior, land fraction, cosine-latitude weighting, and empty-region errors.
- Regression tests: small frozen synthetic fixtures for daily products and annual metrics.
- Smoke tests: one offline end-to-end command that uses synthetic data and writes only gitignored outputs.
- External-data tests: optional local/manual tests for CDS download and full ERA5 processing; these should not be mandatory in CI.

## Reproducibility Rules

- Raw data is immutable.
- Derived products are generated by commands, not edited by hand.
- Figures and reports are regenerated from tables.
- Thresholds, baselines, seasons, regions, and definitions live in committed configs.
- Every real download has a request sidecar and manifest entry.
- The full artifact must have a reduced smoke mode that runs without network access.

## Open Decisions Before PR 2

- Choose whether default daily/interim storage is NetCDF, Zarr, or both.
- Decide whether to add `PyYAML` directly or use a stdlib-compatible config format.
- Decide whether EHF is implemented from scratch in v1 or deferred behind a documented placeholder until the other three families are stable.
- Decide the exact Europe bbox for download and Europe land-only aggregation.
- Decide whether the first full run downloads one year per file or one region-period bundle per file.
