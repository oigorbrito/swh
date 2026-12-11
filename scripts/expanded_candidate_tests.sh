#!/usr/bin/env bash
set -euo pipefail
name="$1"
source_dir="$2"
config="$(mktemp -d)"
trap 'rm -rf "$config"' EXIT
printf '# Audit includes original manifests and test sources\n' > "$config/Dockerfile.dockerignore"
case "$name" in
  uncommon)
    cat > "$config/Dockerfile" <<'EOF'
FROM python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016
WORKDIR /candidate
COPY . .
RUN python -m pip install --no-cache-dir uv==0.12.6 && (uv sync --locked --extra dev || (echo 'GAP: upstream lock rejected; separate fresh resolution for functional test only' && cp uv.lock /tmp/original-uv.lock && uv sync --extra dev && sha256sum /tmp/original-uv.lock uv.lock)) && uv pip freeze
ENV HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1
CMD [".venv/bin/python","-m","pytest","tests","-v"]
EOF
    ;;
  blockrun)
    cat > "$config/Dockerfile" <<'EOF'
FROM node:22-bookworm-slim@sha256:bb1bfa8eeb0ecbb463fc52f1b689d147b73f53cc57ab6cf0d22eb27504e27070
WORKDIR /candidate
COPY . .
RUN node --version && npm --version && npm ci && npm ls --omit=dev
CMD ["npm","run","check"]
EOF
    ;;
  autohand)
    cat > "$config/Dockerfile" <<'EOF'
FROM rust:latest@sha256:df62ac7989cb1de3fe91497ed50fdb5148534baafcb75bdabef0a5f7b965f7a2
WORKDIR /candidate
COPY . .
RUN rustc --version && cargo --version && cargo test --locked --no-run && cargo tree --locked -e normal
CMD ["cargo","test","--locked","--offline"]
EOF
    ;;
  *) exit 2 ;;
esac
docker build --pull --file "$config/Dockerfile" --tag "swh-expanded-$name" "$source_dir"
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges --pids-limit 512 "swh-expanded-$name"
