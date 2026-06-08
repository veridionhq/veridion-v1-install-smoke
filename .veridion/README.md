# Veridion V1

This repo is configured for Veridion v1 dependency-risk governance.

Repo: veridionhq/veridion-v1-install-smoke
Service: install-smoke-payments
Team: platform
Action ref: veridionhq/veridion@develop

## What This Install Does

- runs Syft, Grype, and Trivy on pull-request head and base
- compares current findings against baseline findings
- separates introduced dependency risk from existing backlog
- posts a `GO`, `CONDITIONAL GO`, or `NO GO` PR comment
- writes `veridion-decision.json` for automation and audit

## Default V1 Rules

```text
Introduced CRITICAL dependency risk -> NO GO
Introduced HIGH dependency risk -> CONDITIONAL GO
No introduced severe dependency risk -> GO
Accepted-risk suppressions present -> CONDITIONAL GO
Baseline unavailable with findings -> CONDITIONAL GO with degraded confidence
```

## Accepted-Risk Suppressions

Use `.veridion/suppressions.json` only for reviewed exceptions. Supported `reason_type` values:

- `accepted_risk`
- `false_positive`
- `no_exposure`
- `risk_reduction`

For `risk_reduction`, include `reduced_severity` as `critical`, `high`, `medium`, or `low`.

Example suppression:

```json
{
  "exception_id": "AR-2026-001",
  "status": "approved",
  "rule_id": "CVE-2024-1234",
  "package_name": "urllib3",
  "package_version": "1.25.8",
  "reason_type": "accepted_risk",
  "reason": "temporary exception until upstream vendor patch",
  "owner": "platform-security",
  "approved_by": "security-owner",
  "ticket": "SEC-1234",
  "created_at": "2026-05-13T00:00:00Z",
  "reviewed_at": "2026-05-13T01:00:00Z",
  "expires_on": "2026-06-30"
}
```

## First-Run Checks

- If confidence is `MEDIUM`, inspect baseline attribution and report health in the PR comment.
- If findings look newly introduced but should be existing, verify baseline reports came from the PR base commit.
- If the action cannot comment, verify `pull-requests: write` permission.
- Do not add operational context, hosted sinks, approval maps, or AI settings until this dependency-risk loop is trusted.
