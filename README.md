# Cloud Computing REST API

This repository contains a small Python project for learning automated tests, REST APIs, Docker, and GitHub Actions.

## What it does

The project includes:

- basic math utility functions from the first assignment
- a Flask REST API for managing in-memory items
- pytest tests for the math functions and every API verb
- Dockerfiles for running the API and running tests
- shell scripts for the Docker commands
- a GitHub Actions workflow that runs automatically and manually
- optional Slack workflow status notifications

## Vocabulary

- **API**: a set of URLs that another program can call.
- **REST API**: an API organized around resources, like `/api/items`, using HTTP verbs such as `GET`, `POST`, `PUT`, and `DELETE`.
- **Flask**: the Python library used here to create the API.
- **Test**: code that checks whether other code behaves correctly.
- **Dockerfile**: a recipe for building a Docker image.
- **Docker image**: a packaged version of the app and its dependencies.
- **Docker container**: a running copy of a Docker image.
- **Workflow**: a GitHub Actions automation file.
- **CI**: continuous integration, meaning tests run automatically when code changes.

## API endpoints

The API manages items shaped like this:

```json
{
  "id": 1,
  "name": "first item"
}
```

Available endpoints:

- `GET /health` returns `200` when the API is running.
- `GET /api/items` returns all items with status `200`.
- `POST /api/items` creates an item with status `201`.
- `GET /api/items/<id>` returns one item with status `200`, or `404` if it does not exist.
- `PUT /api/items/<id>` updates one item with status `200`, or `404` if it does not exist.
- `DELETE /api/items/<id>` deletes one item with status `204`, or `404` if it does not exist.

## Setup

Clone the repo:

```bash
git clone git@github.com:kish-17/Cloudcomputing.git
cd Cloudcomputing
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Install dependencies:

```bash
.venv/bin/python -m pip install -r requirements.txt
```

## Run tests locally

```bash
.venv/bin/python -m pytest
```

## Run the API locally

```bash
.venv/bin/python -m app.server
```

The API runs at:

```text
http://localhost:5000
```

Example request:

```bash
curl -X POST http://localhost:5000/api/items \
  -H "Content-Type: application/json" \
  -d '{"name":"first item"}'
```

## Run with Docker

Run the API until you manually stop it:

```bash
sh scripts/run_api.sh
```

Run the tests in Docker and exit:

```bash
sh scripts/run_tests.sh
```

The test script exits with status `0` when tests pass and a non-zero status when tests fail.

## GitHub Actions

This project uses GitHub Actions for continuous integration. The workflow is in:

```text
.github/workflows/ci.yml
```

The workflow runs on:

- every push
- every pull request
- manual runs from the GitHub Actions tab

The workflow:

1. Checks out the repository.
2. Installs Python dependencies.
3. Runs `pytest` directly.
4. Runs the tests inside Docker.
5. Posts a status summary to Slack if `SLACK_WEBHOOK_URL` is configured.

## Slack setup

Create a Slack incoming webhook URL, then add it to the GitHub repository as an Actions secret named:

```text
SLACK_WEBHOOK_URL
```

Do not put the Slack webhook URL directly in code. It is private, so it belongs in GitHub Secrets.
