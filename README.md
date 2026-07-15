# Cloud Computing REST API

REST API for items, stored in DynamoDB and S3 using LocalStack, run with Docker Compose and tested in CI.

## What it does

- a Flask REST API for creating, reading, updating, and deleting items
- each item is saved in a DynamoDB table and an S3 bucket
- LocalStack runs a local fake of AWS, so no real AWS account is needed
- pytest tests for every endpoint, run against LocalStack
- two Docker Compose setups: one to run the app, one to run the tests
- a GitHub Actions workflow that runs the tests automatically or manually
- Slack notifications with the CI result
- basic math utility functions left over from the first assignment

## Items and endpoints

An item looks like this:

```json
{
  "id": "apple",
  "name": "Red Apple"
}
```

- `GET /health` returns `200` when the API is running.
- `GET /api/items` returns all items (`200`).
- `GET /api/items?id=<id>` returns one item (`200`), or `404` if it does not exist.
- `GET /api/items?<other>=...` returns `400` for an unsupported parameter.
- `POST /api/items` creates an item from JSON `{"id": ..., "name": ...}` (`201`); `409` if the id already exists; `400` if `id` or `name` is missing.
- `PUT /api/items/<id>` updates an item (`200`), or `404` if it does not exist.
- `DELETE /api/items/<id>` deletes an item (`204`), or `404` if it does not exist.

Every create, update, and delete changes both the DynamoDB item and the matching S3 object.

## Requirements

- Docker Desktop (running)
- a free LocalStack auth token from https://app.localstack.cloud

## Setup

Copy the example env file:

```bash
cp .env.example .env
```

Then edit `.env` and paste your LocalStack token:

```text
LOCALSTACK_AUTH_TOKEN=ls-your-token
```

## Run the stack

Start the API and LocalStack together (runs until you press Ctrl+C):

```bash
sh scripts/run_stack.sh
```

The API is then available at `http://localhost:8000`. Example request:

```bash
curl -X POST http://localhost:8000/api/items \
  -H "Content-Type: application/json" \
  -d '{"id":"apple","name":"Red Apple"}'
```

## Run the tests

Run the tests against LocalStack in Docker, then exit:

```bash
sh scripts/run_tests.sh
```

It exits with status `0` when the tests pass and non-zero when they fail.

## GitHub Actions

The workflow in `.github/workflows/ci.yml` runs on every push, every pull request, and manual runs from the Actions tab. It runs the tests in Docker and posts the result to Slack.

It needs two repository secrets (Settings → Secrets and variables → Actions):

- `LOCALSTACK_AUTH_TOKEN` — the same token as in your `.env`
- `SLACK_WEBHOOK_URL` — your Slack incoming webhook URL
