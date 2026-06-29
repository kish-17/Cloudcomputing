#!/usr/bin/env python3
"""Post a short CI status summary to Slack.

GitHub Actions provides the GITHUB_* variables automatically. The workflow
step adds SLACK_WEBHOOK_URL (from repository secrets) and JOB_STATUS. If the
webhook secret is missing we skip quietly so the build still passes (for
example on forks, where secrets are not available).
"""

import os

import requests


def main():
    webhook_url = os.environ.get("SLACK_WEBHOOK_URL")
    if not webhook_url:
        print("SLACK_WEBHOOK_URL is not set; skipping Slack notification.")
        return

    repo = os.environ["GITHUB_REPOSITORY"]
    workflow = os.environ["GITHUB_WORKFLOW"]
    run_id = os.environ["GITHUB_RUN_ID"]
    branch = os.environ["GITHUB_REF_NAME"]
    status = os.environ["JOB_STATUS"]
    run_url = f"https://github.com/{repo}/actions/runs/{run_id}"

    message = (
        f"{workflow} finished with status: {status}\n"
        f"Repository: {repo}\n"
        f"Branch: {branch}\n"
        f"Run: {run_url}"
    )

    # Slack incoming webhooks just need a JSON body shaped like {"text": "..."}.
    try:
        requests.post(webhook_url, json={"text": message}, timeout=10)
        print("Posted workflow summary to Slack.")
    except requests.RequestException as error:
        # A Slack problem should not fail an otherwise successful build.
        print(f"Could not post to Slack: {error}")


if __name__ == "__main__":
    main()
