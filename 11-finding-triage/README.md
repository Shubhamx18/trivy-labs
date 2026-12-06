# Lab 11 — Vulnerability finding triage

This lab builds on image scanning, JSON reporting and automation in Labs 02, 06, 07 and 09. It does **not** repeat those scans. The goal is to convert findings into an actionable review queue.

## Requirements

- Python 3.9+ (standard library only)
- Trivy for live image scanning (optional when using the example JSON fixture)

## Workflow

```bash
cd 11-finding-triage
python3 scripts/triage.py fixtures/sample-trivy.json --output reports/triage.csv
python3 -m unittest discover -s tests -v
# Optional live scan:
trivy image --format json --output reports/image-scan.json nginx:stable-alpine
python3 scripts/triage.py reports/image-scan.json --output reports/image-triage.csv
```

The program processes `Results[].Vulnerabilities[]`, combines repeated vulnerability/package findings, and emits CSV records ordered by severity. The CSV is a *review queue*, not a decision to suppress a finding. A scanner result alone does not prove exploitability.

Generated reports are ignored by Git. Do not check in reports containing private package or environment metadata.

## Manual review

1. Confirm the affected package, installed version and any fixed version.
2. Check whether the vulnerable component is actually present and reachable in the deployed workload.
3. Prefer updating to a fixed package or base image.
4. Record owner, rationale, review date and compensating controls before accepting an exception.
5. Re-scan and compare results after a fix.

See `triage-policy.md` for the decision rules.
