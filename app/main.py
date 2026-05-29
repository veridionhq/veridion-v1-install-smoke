"""Command-line entrypoint for the install-smoke app."""

from __future__ import annotations

from decimal import Decimal
from pathlib import Path

from app.config import load_config
from app.payments import AuthorizationRequest, authorize_payment


def main() -> int:
    config = load_config(Path("config.yaml"))
    decision = authorize_payment(
        AuthorizationRequest(account_id="acct_demo", amount=Decimal("42.00"), currency="USD"),
        max_amount=Decimal(config.max_authorization_amount),
    )
    print(f"{config.service_name}:{config.environment}:{decision.reason}")
    return 0 if decision.approved else 1


if __name__ == "__main__":
    raise SystemExit(main())
