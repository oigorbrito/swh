#!/usr/bin/env bash
set -euo pipefail
name="$1"
source_dir="$2"
dockerfile="$(mktemp)"
trap 'rm -f "$dockerfile"' EXIT
case "$name" in
  jev)
    cat >"$dockerfile" <<'EOF'
FROM python:3.12-slim
WORKDIR /candidate
COPY . .
RUN python -m pip install --no-cache-dir '.[dev]' && python -m pip freeze
CMD ["python","-m","pytest","-q"]
EOF
    ;;
  gh-aw)
    cat >"$dockerfile" <<'EOF'
FROM python:3.12-slim
WORKDIR /candidate
COPY . .
RUN python -m pip install --no-cache-dir uv==0.12.6 && uv sync --locked --dev && uv pip freeze
CMD [".venv/bin/python","-m","pytest"]
EOF
    ;;
  amplifier)
    cat >"$dockerfile" <<'EOF'
FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends git ca-certificates && rm -rf /var/lib/apt/lists/*
WORKDIR /candidate
COPY . .
WORKDIR /candidate/modules/hooks-routing
RUN python -m pip install --no-cache-dir uv==0.12.6 && uv sync --locked --extra dev && uv pip freeze
CMD [".venv/bin/python","-c","import amplifier_core, amplifier_core.models, amplifier_foundation.spawn_utils, pytest; raise SystemExit(pytest.main(['-q','--tb=short']))"]
EOF
    ;;
  switchyard)
    cat >"$dockerfile" <<'EOF'
FROM rust:latest
WORKDIR /candidate
COPY . .
RUN rustc --version && cargo --version && cargo test -p switchyard-libsy --locked --no-run && cargo tree -p switchyard-libsy --locked -e normal
CMD ["cargo","test","-p","switchyard-libsy","--locked","--offline"]
EOF
    ;;
  *) echo "Unknown candidate" >&2; exit 2 ;;
esac
# Dependency acquisition is online inside an unprivileged build container.
# No host credentials, secrets, socket mounts, or build arguments are passed.
docker build --pull --file "$dockerfile" --tag "swh-audit-$name" "$source_dir"
# Tests have loopback networking only, for simulated upstream HTTP.
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges --pids-limit 512 "swh-audit-$name"
