# Finding triage and exception policy

| Field | Meaning |
| --- | --- |
| CVE ID | Unique vulnerability identifier |
| Target | Trivy result target, such as an image package layer |
| Package/version | Installed vulnerable dependency |
| Fixed version | Version identified by the scanner, if available |
| Severity | Initial prioritization from the advisory database |
| Owner | Engineer accountable for remediation |
| Decision | Fix, investigate, mitigate or temporary exception |
| Review date | Date for rechecking the decision |

## Guidelines

- **CRITICAL/HIGH:** review promptly, even if no fix is listed. Don't silently ignore these.
- **MEDIUM/LOW:** track and prioritize according to exposure and business context.
- **No fixed version:** document mitigations and continue monitoring.
- **False positive:** preserve evidence of the mismatch, such as package provenance.
- **Temporary exception:** document scope, owner, reason, expiry and compensating control. Avoid blanket ignore rules.

A passing CI gate is a minimum threshold, not proof that an image is secure. Never store real credentials in examples or reports.
