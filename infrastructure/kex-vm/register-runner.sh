#!/usr/bin/env bash
set -euo pipefail
: "${KEX_RUNNER_HOME:?Existing owner-managed GitHub Actions runner installation}"
: "${KEX_RUNNER_TOKEN:?Short-lived repository runner registration token}"
cd "$KEX_RUNNER_HOME"
test -x ./config.sh
test -x ./run.sh
if [[ ! -f .runner ]]; then
  ./config.sh --unattended --url https://github.com/Keddeh1/SERVERSPACE --token "$KEX_RUNNER_TOKEN" --name "${KEX_RUNNER_NAME:-kex-node-01}" --labels keddeh-serverspace --work _work
fi
unset KEX_RUNNER_TOKEN
exec ./run.sh
