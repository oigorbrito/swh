#!/usr/bin/env bash
set -euo pipefail
src="$1"
cfg="$(mktemp -d)"
trap 'rm -rf "$cfg"' EXIT
cp "$(dirname "$0")/uncommon_trained_probe.py" "$src/swh_probe.py"
printf '# Include original artifacts\n' > "$cfg/Dockerfile.dockerignore"
cat > "$cfg/Dockerfile" <<'EOF'
FROM python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016
WORKDIR /candidate
COPY . .
RUN python -m pip install --no-cache-dir uv==0.12.6 && (uv sync --locked || (echo 'GAP: original lock rejected; fresh resolution for scoped functional probe only' && cp uv.lock /tmp/original-uv.lock && uv sync && sha256sum /tmp/original-uv.lock uv.lock)) && uv pip freeze
ENV HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
CMD [".venv/bin/python","swh_probe.py"]
EOF
docker build --pull --file "$cfg/Dockerfile" --tag swh-uncommon-trained "$src"
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges --pids-limit 512 swh-uncommon-trained
