#!/usr/bin/env python3
"""Remembers what you were asked and brings weak answers back sooner. Standard library only."""
import argparse
import json
import os
import uuid
from datetime import date, timedelta
from pathlib import Path

DAYS = [3, 10, 30, 90]  # wait after 1, 2, 3 and 4+ solid answers in a row


def path():
    return Path(os.environ.get("OWNIT_FILE", Path.home() / ".local/share/ownit/questions.json"))


def repo_name(cwd):
    """The project's folder name, the same from any subfolder or worktree."""
    cwd = Path(cwd).resolve()
    for folder in (cwd, *cwd.parents):
        git = folder / ".git"
        if git.is_file():  # a worktree points at <project>/.git/worktrees/<name>
            target = Path(git.read_text().partition("gitdir:")[2].strip())
            if target.parent.name == "worktrees":
                return target.parents[2].name
        if git.exists():
            return folder.name
    return cwd.name


def load():
    return json.loads(path().read_text()) if path().exists() else []


def save(items):
    path().parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    tmp = path().with_suffix(".tmp")
    tmp.touch(mode=0o600)
    tmp.write_text(json.dumps(items, ensure_ascii=False, indent=1))
    tmp.replace(path())


def grade(item, result, today):
    item["streak"] = item["streak"] + 1 if result == "solid" else 0
    wait = {"missed": 1, "partial": 2}.get(result) or DAYS[min(item["streak"], len(DAYS)) - 1]
    item["due"] = (today + timedelta(days=wait)).isoformat()
    item["history"].append([today.isoformat(), result])


def main(argv=None, today=None):
    today = today or date.today()
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="do", required=True)
    add = sub.add_parser("add")
    add.add_argument("--repo", default=repo_name(Path.cwd()), help="default: the current project")
    for name in ("topic", "question", "expected"):
        add.add_argument("--" + name, required=True)
    result = sub.add_parser("result")
    for c in (add, result):
        c.add_argument("--result", required=True, choices=["solid", "partial", "missed"])
    drop = sub.add_parser("drop")
    for c in (result, drop):
        c.add_argument("id")
    due = sub.add_parser("due")
    due.add_argument("--repo")
    due.add_argument("--here", dest="repo", action="store_const", const=repo_name(Path.cwd()), help="only the current project")
    sub.add_parser("stats")
    a = p.parse_args(argv)
    items = load()

    if a.do == "add":
        item = {"id": uuid.uuid4().hex[:6], "repo": a.repo, "topic": a.topic, "question": a.question,
                "expected": a.expected, "streak": 0, "history": []}
        grade(item, a.result, today)
        save(items + [item])
        print(f"saved {item['id']}, back on {item['due']}")
    elif a.do in ("result", "drop"):
        item = next((i for i in items if i["id"] == a.id), None)
        if not item:
            p.error(f"no question {a.id}")
        if a.do == "drop":
            save([i for i in items if i is not item])
            print(f"dropped {a.id}")
        else:
            grade(item, a.result, today)
            save(items)
            print(f"saved {a.id}, back on {item['due']}")
    elif a.do == "due":
        due = sorted((i for i in items if i["due"] <= today.isoformat() and a.repo in (None, i["repo"])), key=lambda i: i["due"])
        print(json.dumps(due, ensure_ascii=False, indent=1))
    else:
        if not items:
            print("nothing saved yet")
        for repo in sorted({i["repo"] for i in items}):
            mine = [i for i in items if i["repo"] == repo]
            last = [i["history"][-1][1] for i in mine]
            print(f"{repo}: {last.count('solid')} solid, {last.count('partial')} partial, {last.count('missed')} missed")
            for i in mine:
                if i["history"][-1][1] != "solid":
                    print(f"  to revisit on {i['due']}: {i['topic']}")


if __name__ == "__main__":
    main()
