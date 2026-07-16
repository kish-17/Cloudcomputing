#!/usr/bin/env sh
set -u

docker compose -f docker-compose.test.yml up --build --exit-code-from tests
status=$?

docker compose -f docker-compose.test.yml down
exit $status
