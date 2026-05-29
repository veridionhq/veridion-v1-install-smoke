from decimal import Decimal

from app.payments import AuthorizationRequest, authorize_payment


def test_authorize_payment_approves_valid_usd_request() -> None:
    decision = authorize_payment(
        AuthorizationRequest(account_id="acct_123", amount=Decimal("25.00"), currency="USD"),
        max_amount=Decimal("100.00"),
    )

    assert decision.approved is True
    assert decision.reason == "approved"


def test_authorize_payment_rejects_amount_above_limit() -> None:
    decision = authorize_payment(
        AuthorizationRequest(account_id="acct_123", amount=Decimal("250.00"), currency="USD"),
        max_amount=Decimal("100.00"),
    )

    assert decision.approved is False
    assert decision.reason == "amount_limit_exceeded"
