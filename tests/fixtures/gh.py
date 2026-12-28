"""A stand-in for the `gh` command. It keeps issues, pull requests and releases in $GH_STORE, and rejects
every option that GitHubForge is not known to need, so a typing mistake cannot pass a test."""

import json
import os
import pathlib
import shutil
import sys

STORE = pathlib.Path(os.environ["GH_STORE"])
FILE = STORE / "gh.json"
FLAGS = {"--auto", "--squash", "--disable-auto", "--delete-branch", "--draft", "--force", "--yes"}
data = json.loads(FILE.read_text()) if FILE.exists() else {"next": 1, "issues": [], "pulls": [], "releases": {}}
group, action, *rest = sys.argv[1:]
options, values = {}, []
while rest:
    item = rest.pop(0)
    if item in FLAGS or "=" in item and item.startswith("--"):
        options[item.split("=")[0]] = item.partition("=")[2] or True
    elif item.startswith("--"):
        options[item] = rest.pop(0)
    else:
        values.append(item)
body = sys.stdin.read() if options.get("--body-file", options.get("--notes-file")) == "-" else None


def find(kind):
    return next(item for item in data[kind] if item["number"] == int(values[0]))


def number():
    data["next"] += 1
    return data["next"] - 1


if group == "api":  # only the state of workflows
    path = values[-1] if action == "--method" else action
    states = data.setdefault("workflows", {})
    if path.endswith("/enable"):
        states[path.split("/")[-2]] = "active"
        FILE.write_text(json.dumps(data))
    else:
        print(json.dumps({"state": states[path.split("/")[-1]]}))
    sys.exit()

match group, action:
    case "issue", "list":
        print(json.dumps([item for item in data["issues"] if options["--label"] == item["label"]]))
    case "issue", "create":
        if options["--label"] not in data.get("labels", []):
            sys.exit("could not add label: not found")
        data["issues"].append(
            {"number": number(), "title": options["--title"], "body": body, "label": options["--label"]}
        )
    case "issue" | "pr", "edit":
        find("issues" if group == "issue" else "pulls").update(title=options["--title"], body=body)
    case "issue" | "pr", "close":
        data["issues" if group == "issue" else "pulls"].remove(find("issues" if group == "issue" else "pulls"))
    case "pr", "list":
        author = options.get("--author", "me")
        print(json.dumps([item for item in data["pulls"] if item["author"] == author or author == "me"]))
    case "pr", "create":
        data["pulls"].append(
            {
                "number": number(),
                "headRefName": options["--head"],
                "title": options["--title"],
                "body": body,
                "headRefOid": "",
                "autoMergeRequest": None,
                "isCrossRepository": False,
                "createdAt": "2027-01-01T00:00:00Z",
                "files": [],
                "author": "me",
            }
        )
    case "pr", "merge":
        find("pulls")["autoMergeRequest"] = {"commit": options["--match-head-commit"]} if "--auto" in options else None
    case "label", "create":
        data["labels"] = [values[0]]
    case "release", "list":
        print(json.dumps([{"tagName": tag, "isDraft": item["draft"]} for tag, item in data["releases"].items()]))
    case "release", "delete":
        del data["releases"][values[0]]
    case "release", "create":
        data["releases"][values[0]] = {"files": [], "draft": "--draft" in options, "notes": options["--notes"]}
    case "release", "upload":
        for path in values[1:]:
            shutil.copy(path, STORE)
            data["releases"][values[0]]["files"].append(pathlib.Path(path).name)
    case "release", "download":
        for name in data["releases"][values[0]]["files"]:
            shutil.copy(STORE / name, options["--dir"])
    case "release", "edit":
        data["releases"][values[0]].update(draft=options["--draft"] != "false", notes=body)
    case _:
        sys.exit(f"unexpected command: {sys.argv[1:]}")
FILE.write_text(json.dumps(data))
