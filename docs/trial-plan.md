# Trial Plan

This repo should validate the Veridion v1 outside-install path.

## Baseline

The `main` branch should contain only the sample app, tests, dependency files, and docs.

## Install Commit

Run `veridion-bootstrap` in a separate commit and verify it creates:

- `.veridion/policy.yaml`
- `.veridion/suppressions.json`
- `.veridion/README.md`
- `.github/workflows/veridion-rdi.yml`

## Smoke PRs

After bootstrap lands on `main`, create smoke branches for:

- `GO`
- `CONDITIONAL GO`
- `NO GO`
- `CONDITIONAL GO` with accepted risk

Keep all Veridion references pinned to `veridionhq/veridion@v1.0.1`.
