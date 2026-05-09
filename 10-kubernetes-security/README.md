# Lab 10 — Kubernetes manifest security

Extend the earlier image scanning and automation labs to Kubernetes infrastructure-as-code. No running cluster is required. Never deploy the insecure fixture.

## Prerequisites

Ubuntu/Linux or WSL, Trivy with configuration scanning support, Bash and Python 3. Initial policy downloads may require network access.

## Practice

```bash
bash scripts/scan.sh
python3 -m unittest discover -s tests -v
bash scripts/gate.sh manifests/insecure.yaml
bash scripts/gate.sh manifests/hardened.yaml
```

The insecure fixture should fail the HIGH/CRITICAL gate. Review the hardened result and investigate remaining findings; policy versions may change results. Exit code zero means the gate passed, not that the workload is completely secure. Scanner errors must also be treated as failures.

The scan script saves JSON reports under `reports/` and prints counts of failed checks by severity. Compare findings before and after hardening using `remediation.md`. Do not commit generated reports. This lab scans configuration only; use earlier image-scanning labs for CVEs.

## Learning outcomes

- Identify insecure Kubernetes security contexts.
- Apply least privilege and resource controls.
- Compare machine-readable findings and enforce a security gate.
