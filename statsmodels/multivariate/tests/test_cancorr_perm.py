import numpy as np
import pytest

from statsmodels.multivariate.cancorr import CanCorr


def test_perm_test_detects_single_link_and_rejects_noise_component():
    rng = np.random.default_rng(2026)
    n, p, q = 60, 80, 70
    z = rng.standard_normal((n, 1))
    x = z @ rng.standard_normal((1, p)) * 2.0 + rng.standard_normal((n, p))
    y = z @ rng.standard_normal((1, q)) * 2.0 + rng.standard_normal((n, q))

    model = CanCorr(y, x, penalty=(1.0, 1.0), standardize=True)
    res = model.perm_test(n_perm=99, n_components=2, rng=42)

    assert list(res.columns) == [
        "penalized_root", "cancorr", "p_value", "p_value_stepdown"
    ]
    assert res.loc[1, "p_value"] <= 0.05
    assert res.loc[2, "p_value"] > 0.05
    assert res.loc[2, "p_value_stepdown"] >= res.loc[1, "p_value_stepdown"]


def test_perm_test_reproducible_and_validates_inputs():
    rng = np.random.default_rng(7)
    x = rng.standard_normal((25, 10))
    y = rng.standard_normal((25, 8))
    model = CanCorr(y, x, penalty=(0.5, 0.5))

    a = model.perm_test(n_perm=19, n_components=2, rng=11)
    b = model.perm_test(n_perm=19, n_components=2, rng=11)
    np.testing.assert_allclose(a["p_value"], b["p_value"])

    with pytest.raises(ValueError):
        model.perm_test(n_perm=0)
    with pytest.raises(ValueError):
        model.perm_test(n_perm=10, n_components=99)
