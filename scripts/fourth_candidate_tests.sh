#!/usr/bin/env bash
set -euo pipefail
name="$1"
source_dir="$2"
config="$(mktemp -d)"
trap 'rm -rf "$config"' EXIT
printf '# Include original source\n' > "$config/Dockerfile.dockerignore"
case "$name" in
  orbit) install='apt-get update && apt-get install -y --no-install-recommends git && rm -rf /var/lib/apt/lists/* && pip install --index-url https://download.pytorch.org/whl/cpu torch==2.8.0 torchvision==0.23.0 && pip install -r requirements-ci.txt'; command='python -m unittest discover -s tests -p test_metrics.py -v' ;;
  routeprofile) install='pip install --index-url https://download.pytorch.org/whl/cpu torch && pip install ".[dev]"'; command='python -m pytest tests/test_imports.py -v' ;;
  semantic) install='pip install pytest'; command='python -m pytest bench/test_agent_session_replay.py -v' ;;
  routellm) install='true'; command='python /audit/probe.py routellm' ;;
  carrot) install='pip install numpy'; command='python /audit/probe.py carrot' ;;
  graphrouter) install='pip install --index-url https://download.pytorch.org/whl/cpu torch && pip install torch-geometric scikit-learn'; command='python /audit/probe.py graphrouter' ;;
  routerr1) install='pip install openai tqdm'; command='python /audit/probe.py routerr1' ;;
  skillorchestra) install='pip install sympy pylatexenc'; command='python /audit/probe.py skillorchestra' ;;
  xrouter) install='true'; command='python /audit/probe.py xrouter' ;;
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
docker build --pull --file "$config/Dockerfile" --tag "swh-fourth-$name" "$source_dir"
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges --pids-limit 512 -v "$(realpath scripts/fourth_candidate_probe.py):/audit/probe.py:ro" "swh-fourth-$name"
