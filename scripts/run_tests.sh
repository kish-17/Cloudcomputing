#!/usr/bin/env sh
set -eu

docker build -f Dockerfile.test -t cloudcomputing-tests .
docker run --rm cloudcomputing-tests
