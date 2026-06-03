# ERA5 Heatwave Robustness Runbook

This runbook documents the committed configuration defaults for the ERA5 heatwave robustness project. PR 2 only defines and validates configuration; it does not download ERA5 data, preprocess arrays, compute heatwave metrics, fit trends, draw figures, or generate the research note.

## Validation

Validate the committed configs with:

```bash
uv run python -m era5_heatwave_robustness validate-config
```

The command reads every TOML file in `configs/`, checks cross-file references, and reports the expanded design-matrix size. It does not touch `data/`, `figures/`, or `reports/generated/`.

## Config Files

| File | Purpose |
|---|---|
| `configs/data_request.toml` | ERA5 dataset, variables, Europe bounding box, date coverage, UTC daily window, and raw file naming defaults. |
| `configs/regions.toml` | AR6 land regions, Europe land-only aggregate, region source, and area-weighting policy. |
| `configs/baselines.toml` | Configured baseline and calendar-day threshold defaults. |
| `configs/heatwave_definitions.toml` | Configured heatwave definition family, percentile choices, duration defaults, and required daily metrics. |
| `configs/paths.toml` | Generated directories, file templates, and storage format defaults. |
| `configs/design_matrix.toml` | Explicit design-matrix dimensions and slices. |
| `configs/output_contracts.toml` | Expected output paths, formats, key fields, and fields for currently configured outputs. |

All configs use TOML. Python 3.11+ reads them with `tomllib`; Python 3.10 uses the conditional `tomli` dependency.

## Data Request Defaults

The default source is Copernicus CDS `reanalysis-era5-single-levels` with product type `reanalysis`.

Required variables:

| Variable | Purpose |
|---|---|
| `2m_temperature` | Source for daily `TX`, `TN`, and `TG`. |
| `land_sea_mask` | Land fraction for land-only regional weights. |

Optional extension variable:

| Variable | Purpose |
|---|---|
| `2m_dewpoint_temperature` | Reserved for humidity-aware extension metrics. |

The primary period is 1979-2025 inclusive. The configured date coverage is all months and all calendar days; hourly request details are left to the download builder.

Europe download bounding box:

| Coordinate | Value |
|---|---:|
| North | 72.0 |
| West | -25.0 |
| South | 34.0 |
| East | 45.0 |

The bounding box is deliberately wider than the three primary AR6 regions so that region masking and the Europe land-only aggregate can be derived from a common raw data domain. The daily window is the UTC calendar day.

Default download partitioning is one NetCDF file per year:

```text
data/raw/era5_single_levels_europe_{year}.nc
data/raw/era5_single_levels_europe_{year}.request.json
```

## Region Defaults

Primary regions are AR6 land regions from `regionmask.defined_regions.ar6.land`:

| Region ID | Label |
|---|---|
| `WCE` | Western and Central Europe |
| `MED` | Mediterranean |
| `EEU` | Eastern Europe |

The secondary aggregate is `europe_land`, built from the configured download bounding box and ERA5 `land_sea_mask`.

Regional weights are defined as:

```text
cos(latitude) * land_fraction * region_mask
```

Weights are normalized to sum to one per region. Regionmask/cache writes should be directed to a project-local cache or `/tmp` in later processing PRs, not hidden home-directory state.

## Baseline Defaults

Configured baseline:

| Baseline ID | Years | Role |
|---|---|---|
| `baseline_1979_2008` | 1979-2008 | Historical primary |

Percentile thresholds will use calendar-day climatology within this baseline and a +/-15 day smoothing window. The deterministic leap-day policy is `interpolate_feb29_from_feb28_mar01`.

## Heatwave Definition Defaults

The primary event duration is at least 3 consecutive days. The sensitivity duration is at least 5 consecutive days. Events are joined only across contiguous days that satisfy the configured condition.

Percentile choices:

| Percentile ID | Value | Role |
|---|---:|---|
| `p95` | 95.0 | Primary |
| `p975` | 97.5 | Sensitivity |

Configured definition family:

| Family ID | Condition | Baseline | Percentile | Required daily metrics |
|---|---|---|---|---|
| `relative_tx_percentile` | `TX` exceeds calendar-day percentile | Yes | Yes | `TX` |

## Design Matrix

Shared dimensions:

| Dimension | Values |
|---|---|
| Regions | `WCE`, `MED`, `EEU`, `europe_land` |
| Definition families | `relative_tx_percentile` |
| Seasons | `MJJAS` |
| Durations | 3 days, 5 days |
| Aggregation modes | `area_weighted_mean`, `affected_land_area_fraction` |

Seasons:

| Season ID | Months | Role |
|---|---|---|
| `MJJAS` | May-September | Primary |

Configured matrix slices:

| Slice | Baselines | Percentiles | Expanded combinations |
|---|---:|---:|---:|
| `relative_tx_percentile` | 1 | 2 | 32 |

The total configured matrix has 32 combinations. Future annual metrics must be keyed by `region_id`, `definition_family_id`, `baseline_id`, `percentile_id`, `duration_days`, `season_id`, `aggregation_mode`, and `year`.

## Storage Defaults

Default storage choices are:

| Artifact | Format |
|---|---|
| Raw manifest | JSON Lines |
| Daily products | NetCDF |
| Threshold products | NetCDF |
| Annual metrics | Parquet |
| Trend tables | Parquet |
| Figures | PNG |
| Generated report | Markdown |

NetCDF is the default interim array format for v1 because it is easy to inspect, is already supported by the dependency set, and is sufficient for the planned per-year partitioning. Zarr remains available in the dependency set for later scaling work, but is not the PR2 default.

## Output Contracts

Configured output contract:

| Output ID | Producer command | Path template | Format |
|---|---|---|---|
| `raw_manifest` | `download` | `data/raw/manifest.jsonl` | JSON Lines |

The raw manifest contract includes dataset, variables, bounding box, year, request metadata path, data path, file size, checksum, and retrieval timestamp fields. Later PRs should add output contracts for daily products, thresholds, annual metrics, trend tables, figures, and the generated report when those stages are implemented.

## PR 2 Decisions

Resolved choices for this PR:

| Decision | Choice |
|---|---|
| Config format | TOML with `tomllib`/`tomli`, not YAML. |
| Configured baseline | `baseline_1979_2008` only. |
| Configured season | `MJJAS` only. |
| Configured definition family | `relative_tx_percentile` only. |
| Configured design slice | `relative_tx_percentile` only. |
| Default daily/interim storage | NetCDF. |
| Europe bbox | North 72.0, west -25.0, south 34.0, east 45.0. |
| Full-run raw partitioning | One ERA5 file per year. |

These choices are configuration defaults, not scientific results.
