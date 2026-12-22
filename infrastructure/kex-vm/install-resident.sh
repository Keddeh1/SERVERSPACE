#!/usr/bin/env bash
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
[[ "$ROOT" == /opt/keddeh/SERVERSPACE ]] || { echo "Install checkout at /opt/keddeh/SERVERSPACE"; exit 1; }
[[ $(id -u) == 0 ]] || { echo "Run as authorised host administrator"; exit 1; }
getent passwd keddeh >/dev/null
python3 "$ROOT/infrastructure/kex-vm/native/test_population.py"
install -m 0644 "$ROOT/infrastructure/kex-vm/keddeh-runner.service" /etc/systemd/system/keddeh-runner.service
systemctl daemon-reload
systemctl enable --now keddeh-runner.service
systemctl is-active keddeh-runner.service
