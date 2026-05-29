"""Payment authorization domain logic."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class AuthorizationRequest:
    account_id: str
    amount: Decimal
    currency: str


@dataclass(frozen=True)
class AuthorizationDecision:
    approved: bool
    reason: str


def authorize_payment(request: AuthorizationRequest, *, max_amount: Decimal) -> AuthorizationDecision:
    """Return a deterministic authorization decision for the smoke service."""

    if not request.account_id.strip():
        return AuthorizationDecision(approved=False, reason="missing_account")
    if request.amount <= Decimal("0"):
        return AuthorizationDecision(approved=False, reason="invalid_amount")
    if request.currency != "USD":
        return AuthorizationDecision(approved=False, reason="unsupported_currency")
    if request.amount > max_amount:
        return AuthorizationDecision(approved=False, reason="amount_limit_exceeded")
    return AuthorizationDecision(approved=True, reason="approved")
