#!/usr/bin/env bash
set -euo pipefail
name="$1"
source_dir="$2"
cfg="$(mktemp -d)"
trap 'rm -rf "$cfg"' EXIT
printf '# Include original test fixtures\n' > "$cfg/Dockerfile.dockerignore"
case "$name" in
  switchyard)
    cat > "$cfg/Dockerfile" <<'EOF'
FROM rust:latest@sha256:df62ac7989cb1de3fe91497ed50fdb5148534baafcb75bdabef0a5f7b965f7a2
WORKDIR /candidate
COPY . .
RUN rustc --version && cargo --version && cargo test -p switchyard-server --locked --no-run && cargo tree -p switchyard-server --locked -e normal
CMD ["cargo","test","-p","switchyard-server","--locked","--offline"]
EOF
    ;;
  semantic)
    cat > "$cfg/Dockerfile" <<'EOF'
FROM golang:1.25@sha256:699337d620559a59b4a2bb298ad59611e535d2ee755a34cf2d2a98f37578dc80
WORKDIR /candidate
COPY . .
WORKDIR /candidate/src/semantic-router
ENV SR_TEST_MODE=true SKIP_MILVUS_TESTS=true SKIP_QDRANT_TESTS=true SKIP_REDIS_TESTS=true SKIP_VALKEY_TESTS=true SKIP_LLAMA_STACK_TESTS=true SKIP_MODEL_DEPENDENT_TESTS=true
RUN go version && go mod download && go mod verify && go list -m all && go build -mod=readonly -o /tmp/router ./cmd
RUN go test -mod=readonly -run '^$' ./pkg/routing/... ./pkg/fallback ./pkg/extproc ./internal/gatewayparity
ENV GOPROXY=off GOSUMDB=off GOTOOLCHAIN=local
CMD ["bash","-ec","go test -mod=readonly -count=1 -v ./pkg/routing/... ./pkg/fallback ./internal/gatewayparity; go test -mod=readonly -count=1 -v ./pkg/extproc -run '^TestRouterLearningSession'"]
EOF
    ;;
  *) exit 2 ;;
esac
docker build --pull --file "$cfg/Dockerfile" --tag "swh-native-$name" "$source_dir"
docker image inspect "swh-native-$name" --format '{{.Id}}'
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges --pids-limit 1024 "swh-native-$name"
