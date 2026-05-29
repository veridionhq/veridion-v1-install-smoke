# Veridion V1 Install Smoke

This repository is a controlled outside-repo smoke test for Veridion v1.

It is intentionally separate from the Veridion codebase and should be treated like a first-time user repository.

## Purpose

Validate the external install path:

```bash
python3 -m pip install "git+https://github.com/veridionhq/veridion.git@v1.0.1"
veridion-bootstrap --preset dependency-risk-v1
```

The repo starts as a small Python service with ordinary dependency files. Veridion bootstrap files should be added in a separate commit so we can see the first-install experience clearly.

## App

The app is a minimal HTTP-style payment authorization service implemented without a web framework. It has enough structure for realistic pull requests without adding unnecessary moving parts.

## Planned Smoke Branches

- `smoke/go`: docs-only or dependency-neutral change
- `smoke/conditional`: introduce a high-severity vulnerable dependency
- `smoke/no-go`: introduce a critical vulnerable dependency
- `smoke/accepted-risk`: add an accepted-risk suppression for a known vulnerable dependency

## Local Checks

```bash
python3 -m pytest
python3 -m app.main
```

Do not add `.veridion/` or `.github/workflows/veridion-rdi.yml` by hand. Generate them with `veridion-bootstrap` during the install smoke.
