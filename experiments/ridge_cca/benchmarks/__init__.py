"""Reproducible experiments for the submitted ridge CCA proposal."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]


def source_key(path):
    """Return a path label relative to the experiments or repository root."""
    path = Path(path).resolve()
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path.relative_to(REPO))
