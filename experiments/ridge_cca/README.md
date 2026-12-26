# Ridge CCA experiments

Reproducible benchmark, inference, and diagnostic scripts for the
ridge-regularized `CanCorr` proposal. The scripts exercise the statsmodels
estimator and its permutation rank tests; they are not part of the public
statsmodels package.

## Layout

- `benchmarks/` — estimation benchmark, baseline adapters, real-data loaders,
  and the canonical-rank inference experiments.
- `research/` — reference checks against R and GNU Octave, permutation
  diagnostics, and dataset downloaders.
- `tests/` — unit and numerical-reference tests for the experiment code.
- `data/` — dataset provenance and pinned source metadata (`sources.json`);
  raw data are downloaded separately.
- `pytest.ini` — local pytest configuration for the experiment tests.

## Prerequisites

The scripts require an editable install of this repository and the
ridge/permutation changes (`select_cancorr_penalty`, `CanCorr.permutation_test`,
and their test fixtures). Install the benchmark dependencies from the repository
root:

```bash
python -m pip install --no-build-isolation -e .
python -m pip install --group benchmark
```

The `benchmark` dependency group is defined in `pyproject.toml` and includes
`cca-zoo`, `scikit-learn`, `threadpoolctl`, and the test dependencies. If you
prefer not to use dependency groups, install those packages directly.

Optional external tools:

- **R** with `CCA` (1.2.2), `PMA`, and `jsonlite` for the R baselines and
  independent numerical references.
- **GNU Octave** for the original PermCCA comparison. The pinned
  `permcca.m` file is fetched by `research.fetch_stage1`.
- Network access for downloading the pinned datasets and reference artifacts.

The benchmark compares the legacy `CanCorr` module at commit
`295b96e65000793aeaf9a95fd7e97e73bace6557` with the ridge estimator and
third-party baselines. Keep that commit available in the local git history.

## Running

Run commands from `experiments/ridge_cca`. Set BLAS threads and a writable
matplotlib cache as in the original experiment scripts:

```bash
cd experiments/ridge_cca

# Fetch pinned data, third-party source references, and PermCCA artifacts.
OPENBLAS_NUM_THREADS=1 python -m research.fetch_stage1

# Small R reference check and Nutrimouse export.
MPLCONFIGDIR=/tmp/hdda-matplotlib OPENBLAS_NUM_THREADS=1 \
    python -m research.run_stage1

# Main estimation benchmark on synthetic and real data.
MPLCONFIGDIR=/tmp/hdda-matplotlib OPENBLAS_NUM_THREADS=1 \
    python -m benchmarks.run_experiments

# Inference on saved real-data splits (after run_experiments).
MPLCONFIGDIR=/tmp/hdda-matplotlib OPENBLAS_NUM_THREADS=1 \
    python -m benchmarks.real_inference

# Synthetic canonical-rank inference calibration.
MPLCONFIGDIR=/tmp/hdda-matplotlib OPENBLAS_NUM_THREADS=1 \
    python -m benchmarks.inference

# Permutation diagnostics and original PermCCA comparison.
MPLCONFIGDIR=/tmp/hdda-matplotlib OPENBLAS_NUM_THREADS=1 \
    python -m research.check_permutation_size
MPLCONFIGDIR=/tmp/hdda-matplotlib OPENBLAS_NUM_THREADS=1 \
    python -m research.check_permcca
```

Run the experiment tests with:

```bash
cd experiments/ridge_cca
python -m pytest
```

Tests marked for R or Octave comparison skip or require the corresponding
external reference artifacts; the main suite uses pinned fixtures where
available.

## Outputs

Generated results are written under `experiments/ridge_cca/reports/` (ignored
by git), including CSV tables, JSON checkpoints, and PNG figures. Downloaded
raw data and reference caches go to `data/raw/` and `research/cache/` and are
also ignored. Do not commit generated outputs or raw datasets.

See `data/README.md` for dataset provenance, splitting rules, and limitations,
and `data/sources.json` for pinned revisions and SHA-256 checksums.
