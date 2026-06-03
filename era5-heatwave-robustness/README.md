# ERA5 Heatwave Robustness

This directory is for a future study of how heatwave conclusions over Europe change under different definitions, baselines, temperature metrics, durations, and spatial aggregation choices.

At this stage the project contains infrastructure plus the PR 2 configuration schema and runbook. It intentionally does not include data downloads, analysis notebooks, computed figures, or research results.

## Setup

Create and sync the project-local virtual environment:

```bash
uv sync --all-groups --locked
```

Run the minimal smoke entrypoint:

```bash
uv run python -m era5_heatwave_robustness
```

Validate the committed configuration files:

```bash
uv run python -m era5_heatwave_robustness validate-config
```

Run the dependency import smoke check:

```bash
uv run python -c "import numpy, xarray, regionmask, xclim, statsmodels, arch, matplotlib, cdsapi, zarr, netCDF4; import dask.array"
```

## Configuration

Committed defaults live in `configs/` and are documented in `reproducibility/runbook.md`. The validation command checks config shape and cross-file references only; it does not download, preprocess, analyze, or write ERA5 artifacts.

## Research Boundary

The intended research will eventually cover ERA5-based heatwave robustness analysis. The current repository state prepares the Python environment, directory layout, configuration defaults, design matrix, and output contracts so that the actual research can be added later in a reproducible way.
