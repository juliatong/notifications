"""Checks that a pull request description is a complete change record.

Every section of .github/pull_request_template.md must be filled in:
  Finding           links to the scanner alert, or names a CVE or GHSA ID
  Summary           not empty
  Impact assessment not empty
  Test evidence     contains at least one link
  Rollback          not empty
  Risk              says Low, Medium or High
Reads the description from PR_BODY. Writes a table to the job summary.
"""
import os
import re
import sys

PLACEHOLDER = re.compile(r"^\s*(tbd|todo|n/?a|none|-+|\.+)\s*$", re.I)
LINK = re.compile(r"\[[^\]]+\]\([^)]+\)|https?://\S+")
FINDING_ID = re.compile(r"\bCVE-\d{4}-\d{4,}\b|\bGHSA(-[23456789cfghjmpqrvwx]{4}){3}\b", re.I)

RULES = {
    "Finding": (lambda t: LINK.search(t) or FINDING_ID.search(t), "must link to the alert or name a CVE or GHSA ID"),
    "Summary": (lambda t: True, ""),
    "Impact assessment": (lambda t: True, ""),
    "Test evidence": (lambda t: LINK.search(t), "must link to the results"),
    "Rollback": (lambda t: True, ""),
    "Risk": (lambda t: re.search(r"\b(low|medium|high)\b", t, re.I), "must say Low, Medium or High"),
}


def sections(body):
    body = re.sub(r"<!--.*?-->", "", body or "", flags=re.S)
    found = {}
    for block in re.split(r"^##\s+", body, flags=re.M)[1:]:
        heading, _, text = block.partition("\n")
        found[heading.strip().lower()] = text.strip()
    return found


def check(body):
    found = sections(body)
    results = []
    for name, (rule, why) in RULES.items():
        text = found.get(name.lower())
        if text is None:
            results.append((name, False, "section missing"))
        elif not text or PLACEHOLDER.match(text):
            results.append((name, False, "empty"))
        elif not rule(text):
            results.append((name, False, why))
        else:
            results.append((name, True, ""))
    return results


def main():
    results = check(os.environ.get("PR_BODY", ""))
    lines = ["| Section | Complete | Why not |", "|---|---|---|"]
    lines += [f"| {n} | {'✅' if ok else '❌'} | {why} |" for n, ok, why in results]
    report = "\n".join(lines)
    print(report)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a") as f:
            f.write("### Change record\n\n" + report + "\n")
    missing = [n for n, ok, _ in results if not ok]
    if missing:
        print(f"\nIncomplete change record: {', '.join(missing)}. Incomplete records are not reviewed.")
        sys.exit(1)
    print("\nChange record complete.")


if __name__ == "__main__":
    main()
