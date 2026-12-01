"""Post a triage analysis on a from-form issue (.github/workflows/post-triage-analysis.yml). Standard library only.

The issue number and the text are read from the workflow's event file as data. Nothing is posted unless every check passes."""
from __future__ import annotations

import json
import os
import re
import sys
import urllib.request

LABEL = "from-form"
MAX_LENGTH = 60_000             # GitHub allows 65,536 characters; the rest is room for the footer
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)+")
MENTION = re.compile(r"(?<![\w`])@[A-Za-z0-9]")


class Refused(Exception):
    pass


def check_inputs(inputs: dict) -> tuple[int, str]:
    number = str(inputs.get("issue") or "").strip().removeprefix("#")
    if not re.fullmatch(r"[1-9][0-9]{0,8}", number):
        raise Refused("'issue' must be an issue number")
    text = (inputs.get("analysis") or "").replace("\r\n", "\n").strip()
    if not text:
        raise Refused("the analysis is empty")
    if text.startswith("@") and "\n" not in text:
        raise Refused("the analysis is a file name, not its text: use -F analysis=@file.md (capital F)")
    if len(text) > MAX_LENGTH:
        raise Refused(f"the analysis is longer than {MAX_LENGTH} characters")
    if EMAIL.search(text):              # the address is not repeated here: the log is public too
        raise Refused("the analysis contains an email address (TRIAGE.md: never in an issue); this run's inputs may need deleting")
    if MENTION.search(re.sub(r"`[^`\n]*`", "", text)):
        raise Refused("the analysis has an @name that would notify someone: drop the @ or put it in backticks")
    return int(number), text


def check_issue(issue: dict) -> None:
    if "pull_request" in issue:
        raise Refused("that number is a pull request, not an issue")
    if LABEL not in {label["name"] for label in issue.get("labels", [])}:
        raise Refused(f"that issue is not labelled {LABEL}")


def compose(text: str, actor: str, run_url: str) -> str:
    # the name is in backticks so that it notifies nobody
    return (f"{text}\n\n---\n*Drafted by an AI assistant. Posted by the Straatwijsheid Triage Analysis app; "
            f"workflow run by `{actor}` ([run]({run_url})).*\n")


def github(path: str, data: dict | None = None) -> dict:
    request = urllib.request.Request(
        f"{os.environ.get('GITHUB_API_URL', 'https://api.github.com')}/{path}",
        data=None if data is None else json.dumps(data).encode(),
        headers={"Authorization": f"Bearer {os.environ['GH_TOKEN']}", "Accept": "application/vnd.github+json",
                 "Content-Type": "application/json", "User-Agent": "straatwijsheid-triage-analysis"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def run(event: dict, env: dict, api=github) -> str:
    inputs = event.get("inputs") or {}
    number, text = check_inputs(inputs)
    repo = env["GITHUB_REPOSITORY"]
    check_issue(api(f"repos/{repo}/issues/{number}"))
    body = compose(text, env["GITHUB_ACTOR"], f"{env['GITHUB_SERVER_URL']}/{repo}/actions/runs/{env['GITHUB_RUN_ID']}")
    if str(inputs.get("dry_run")).lower() == "true":
        return f"Dry run: the analysis for #{number} passes every check. Nothing was posted."
    return f"Posted: {api(f'repos/{repo}/issues/{number}/comments', {'body': body})['html_url']}"


def main() -> int:
    with open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8") as f:
        event = json.load(f)
    try:
        print(run(event, dict(os.environ)))
    except Refused as why:
        print(f"::error::Nothing posted: {why}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
