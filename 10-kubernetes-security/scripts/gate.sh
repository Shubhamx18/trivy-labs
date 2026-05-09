#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
trivy config --severity HIGH,CRITICAL --exit-code 1 "${1:-manifests/hardened.yaml}"
