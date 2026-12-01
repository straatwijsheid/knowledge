"""Tests for post_triage_analysis.py. No network. Run: python3 .github/scripts/test_post_triage_analysis.py"""
import post_triage_analysis as P

ENV = {"GITHUB_REPOSITORY": "o/r", "GITHUB_ACTOR": "someone", "GITHUB_SERVER_URL": "https://github.com", "GITHUB_RUN_ID": "7"}
FORM = {"labels": [{"name": "from-form"}]}


def attempt(inputs, issue=FORM):
    calls = []

    def api(path, data=None):
        calls.append((path, data))
        return issue if data is None else {"html_url": "URL"}

    try:
        return P.run({"inputs": inputs}, ENV, api), calls
    except P.Refused as why:
        return f"refused: {why}", calls


def posted(calls):
    return [data for _, data in calls if data is not None]


text = "**Outcome:** accepted.\n\n| Claim | What we found |\n|---|---|\n| `$(rm -rf /)` \"quoted\" | as written |"
result, calls = attempt({"issue": "33", "analysis": text, "dry_run": "false"})
assert result == "Posted: URL", result
assert [p for p, _ in calls] == ["repos/o/r/issues/33", "repos/o/r/issues/33/comments"]
body = posted(calls)[0]["body"]
assert body.startswith(text) and "Drafted by an AI assistant" in body and "`someone`" in body
assert "https://github.com/o/r/actions/runs/7" in body

for dry in (True, "true"):
    result, calls = attempt({"issue": "#33", "analysis": text, "dry_run": dry})
    assert result.startswith("Dry run") and not posted(calls), result

# refused before the API is asked anything, without repeating the private text
for inputs in ({"issue": "33; ls", "analysis": text}, {"issue": "0", "analysis": text}, {"issue": "", "analysis": text},
               {"issue": "33", "analysis": " \n "}, {"issue": "33", "analysis": "x" * (P.MAX_LENGTH + 1)},
               {"issue": "33", "analysis": "@analysis.md"}, {"issue": "33", "analysis": "Reply to jan.jansen@example.org today"},
               {"issue": "33", "analysis": "mail `jan@example.org`"}, {"issue": "33", "analysis": "thanks @somebody"}):
    result, calls = attempt(inputs)
    assert result.startswith("refused") and not calls and "jan" not in result, (inputs, result)

assert attempt({"issue": "33", "analysis": "the `@human` placeholder"})[0] == "Posted: URL"

for issue in ({"labels": []}, {"labels": [{"name": "bug"}]}, dict(FORM, pull_request={})):
    result, calls = attempt({"issue": "33", "analysis": text}, issue)
    assert result.startswith("refused") and not posted(calls), result

print("ok")
