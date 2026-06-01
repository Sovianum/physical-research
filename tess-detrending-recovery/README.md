# TESS Detrending and Injection-Recovery

This directory is for a future observational-astronomy study comparing TESS light-curve detrending choices and transit injection-recovery sensitivity.

At this stage the project contains only infrastructure. It intentionally does not include target samples, downloaded light curves, injections, notebooks, figures, or research results.

## Setup

Create and sync the project-local virtual environment:

```bash
uv sync --all-groups --locked
```

Run the minimal smoke entrypoint:

```bash
uv run python -m tess_detrending_recovery
```

Run the dependency import smoke check:

```bash
uv run python -c "import numpy, scipy, matplotlib, lightkurve, astropy, batman, wotan"
```

## Research Boundary

The intended research will eventually cover TESS data ingest, detrending comparison, transit injection, BLS-style search, and recovery metrics. The current repository state only prepares the Python environment and directory layout.
