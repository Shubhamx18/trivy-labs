#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p reports
for variant in insecure hardened; do
  trivy config --format json --output "reports/$variant.json" "manifests/$variant.yaml"
done
python3 scripts/compare.py reports/insecure.json reports/hardened.json
