from pathlib import Path

import pytest

from app.config import load_config


def test_load_config_reads_required_values(tmp_path: Path) -> None:
    config_path = tmp_path / "config.yaml"
    config_path.write_text(
        "service_name: smoke\n"
        "environment: test\n"
        "max_authorization_amount: 100\n"
    )

    config = load_config(config_path)

    assert config.service_name == "smoke"
    assert config.environment == "test"
    assert config.max_authorization_amount == 100


def test_load_config_rejects_missing_service_name(tmp_path: Path) -> None:
    config_path = tmp_path / "config.yaml"
    config_path.write_text("environment: test\nmax_authorization_amount: 100\n")

    with pytest.raises(ValueError, match="service_name"):
        load_config(config_path)
