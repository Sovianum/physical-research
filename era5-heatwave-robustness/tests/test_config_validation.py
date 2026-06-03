from pathlib import Path

import pytest

from era5_heatwave_robustness.config import (
    ConfigValidationError,
    load_config_bundle,
    validate_config_bundle,
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_default_configs_validate() -> None:
    summary = validate_config_bundle(PROJECT_ROOT / "configs")

    assert summary.file_count == 7
    assert summary.region_count == 4
    assert summary.baseline_count == 1
    assert summary.definition_family_count == 1
    assert summary.design_slice_count == 1
    assert summary.expanded_combination_count == 32
    assert summary.output_contract_count == 1


def test_loader_rejects_missing_config_files(tmp_path: Path) -> None:
    with pytest.raises(ConfigValidationError, match="Missing config file"):
        load_config_bundle(tmp_path)
