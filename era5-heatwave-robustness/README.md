# ERA5 Heatwave Robustness

This directory is for a future study of how heatwave conclusions over Europe change under different definitions, baselines, temperature metrics, durations, and spatial aggregation choices.

At this stage the project contains only infrastructure. It intentionally does not include data downloads, analysis notebooks, computed figures, or research results.

## Setup

Create and sync the project-local virtual environment:

```bash
uv sync --all-groups --locked
```

Run the minimal smoke entrypoint:

```bash
uv run python -m era5_heatwave_robustness
```

Run the dependency import smoke check:

```bash
uv run python -c "import numpy, xarray, regionmask, xclim, statsmodels, arch, matplotlib, cdsapi, zarr, netCDF4; import dask.array"
```

## Research Boundary

The intended research will eventually cover ERA5-based heatwave robustness analysis. The current repository state only prepares the Python environment and directory layout so that the actual research can be added later in a reproducible way.
