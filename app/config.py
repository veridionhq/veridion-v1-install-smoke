"""Application configuration helpers."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class ServiceConfig:
    service_name: str
    environment: str
    max_authorization_amount: int


def load_config(path: str | Path) -> ServiceConfig:
    """Load service config from a small YAML file."""

    payload = _parse_simple_yaml(Path(path).read_text())
    return ServiceConfig(
        service_name=_required_string(payload, "service_name"),
        environment=_required_string(payload, "environment"),
        max_authorization_amount=_required_int(payload, "max_authorization_amount"),
    )


def _parse_simple_yaml(text: str) -> dict[str, Any]:
    """Parse the tiny key/value YAML shape used by this smoke app."""

    payload: dict[str, Any] = {}
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        key, separator, value = line.partition(":")
        if not separator:
            raise ValueError(f"invalid config line: {raw_line}")
        normalized = value.strip()
        payload[key.strip()] = int(normalized) if normalized.isdigit() else normalized
    return payload


def _required_string(payload: dict[str, Any], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{key} must be a non-empty string")
    return value.strip()


def _required_int(payload: dict[str, Any], key: str) -> int:
    value = payload.get(key)
    if not isinstance(value, int):
        raise ValueError(f"{key} must be an integer")
    return value
