#!/usr/bin/env bash
set -euo pipefail
name="$1"
source_dir="$2"
config="$(mktemp -d)"
trap 'rm -rf "$config"' EXIT
printf '# Include pinned original sources\n' > "$config/Dockerfile.dockerignore"
case "$name" in
  acrouter) install='pip install --index-url https://download.pytorch.org/whl/cpu torch && pip install -r requirements.txt'; command='python scripts/run_acrouter_ood176.py --output-dir /tmp/replay && python -m unittest discover -s tests -p test_bundle_integrity.py -v' ;;
  saverouter) install='pip install ".[dev]"'; command='python -m pytest tests -v' ;;
  routefm) install='pip install huggingface_hub safetensors'; command='PYTHONPATH=src python -m unittest discover -s tests -v' ;;
  agentopt) install='pip install ".[dev]"'; command='python -m pytest tests/test_routing.py -v' ;;
  llmrouter) install='pip install pytest'; command='python -m pytest -q tests/test_hermes_handoff.py tests/test_websocket.py' ;;
  *) exit 2 ;;
esac
cat > "$config/Dockerfile" <<EOF
FROM python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016
WORKDIR /candidate
COPY . .
RUN $install && pip freeze
ENV HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1
CMD ["bash","-c","$command"]
EOF
docker build --pull --file "$config/Dockerfile" --tag "swh-third-$name" "$source_dir"
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges --pids-limit 512 "swh-third-$name"
