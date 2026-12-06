#!/usr/bin/env python3
"""Convert Trivy image JSON into an editable, deterministic CSV triage queue."""
import argparse
import csv
import json
from pathlib import Path

SEVERITY_RANK = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3, "UNKNOWN": 4}
FIELDS = ["severity", "vulnerability_id", "target", "package", "installed_version", "fixed_version", "owner", "decision", "review_date", "notes"]


def rows_from_report(report):
    """Return sorted, deduplicated findings without fabricating security decisions."""
    rows = {}
    for result in report.get("Results") or []:
        target = result.get("Target") or "unknown"
        for vuln in result.get("Vulnerabilities") or []:
            row = {
                "severity": (vuln.get("Severity") or "UNKNOWN").upper(),
                "vulnerability_id": vuln.get("VulnerabilityID") or "unknown",
                "target": target,
                "package": vuln.get("PkgName") or "unknown",
                "installed_version": vuln.get("InstalledVersion") or "",
                "fixed_version": vuln.get("FixedVersion") or "",
                "owner": "",
                "decision": "review",
                "review_date": "",
                "notes": "",
            }
            key = tuple(row[k] for k in ("vulnerability_id", "target", "package", "installed_version"))
            # Keep the highest-priority entry if scanner output repeats the same finding.
            if key not in rows or SEVERITY_RANK.get(row["severity"], 4) < SEVERITY_RANK.get(rows[key]["severity"], 4):
                rows[key] = row
    return sorted(rows.values(), key=lambda r: (SEVERITY_RANK.get(r["severity"], 4), r["vulnerability_id"], r["target"], r["package"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path, help="JSON report from trivy image --format json")
    parser.add_argument("--output", type=Path, required=True, help="CSV output path")
    args = parser.parse_args()
    report = json.loads(args.report.read_text(encoding="utf-8"))
    if not isinstance(report, dict):
        parser.error("Trivy report must be a JSON object")
    rows = rows_from_report(report)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as output:
        writer = csv.DictWriter(output, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} findings to {args.output}")


if __name__ == "__main__":
    main()
