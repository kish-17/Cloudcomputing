#!/usr/bin/env sh
set -eu

docker build -f Dockerfile.api -t cloudcomputing-api .
docker run --rm -p 5000:5000 cloudcomputing-api
