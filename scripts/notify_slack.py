import os

import requests


def main():
    webhook_url = os.environ.get("SLACK_WEBHOOK_URL")
    if not webhook_url:
        print("no SLACK_WEBHOOK_URL, skipping")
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

    try:
        requests.post(webhook_url, json={"text": message}, timeout=10)
        print("posted to slack")
    except Exception as e:
        print(f"could not post to slack: {e}")


if __name__ == "__main__":
    main()
