# 1D MHD Alfven Wave Benchmark

This directory is for a future numerical-physics benchmark around one-dimensional MHD Alfven wave propagation, convergence, and diagnostic checks.

At this stage the project contains only infrastructure. It intentionally does not include solvers, benchmark runs, notebooks, figures, or research results.

## Setup

Create and sync the project-local virtual environment:

```bash
uv sync --all-groups --locked
```

Run the minimal smoke entrypoint:

```bash
uv run python -m alfven_wave_benchmark
```

Run the dependency import smoke check:

```bash
uv run python -c "import numpy, scipy, matplotlib, plasmapy"
```

## Research Boundary

The intended research will eventually cover wave-speed validation, convergence behavior, and numerical damping for a controlled Alfven-wave benchmark. The current repository state only prepares the Python environment and directory layout.
