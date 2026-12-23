import json
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "skills/quiz"))
import review  # noqa: E402

START = date(2026, 1, 1)


@pytest.fixture
def run(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("OWNIT_FILE", str(tmp_path / "x/q.json"))

    def _run(*args, day=0):
        review.main(list(args), START + timedelta(days=day))
        return capsys.readouterr().out
    return _run


def ask(run, result, repo="app"):
    run("add", "--repo", repo, "--topic", "locks", "--question", "Porquê?", "--expected", "x", "--result", result)


@pytest.mark.parametrize("result,wait", [("missed", 1), ("partial", 2), ("solid", 3)])
def test_weaker_answers_come_back_sooner(run, result, wait):
    ask(run, result)
    assert json.loads(run("due", day=wait - 1)) == []
    assert len(json.loads(run("due", day=wait))) == 1


def test_solid_answers_wait_longer_and_a_miss_starts_over(run):
    ask(run, "solid")
    (item,) = json.loads(run("due", day=3))
    assert "2026-01-14" in run("result", item["id"], "--result", "solid", day=3)
    assert "2026-01-15" in run("result", item["id"], "--result", "missed", day=13)
    assert "2026-01-18" in run("result", item["id"], "--result", "solid", day=14)
    for _ in range(6):
        out = run("result", item["id"], "--result", "solid", day=14)
    assert "2026-04-15" in out


def test_due_can_be_limited_to_one_repo_and_dropped(run):
    ask(run, "missed", "a")
    ask(run, "missed", "b")
    (item,) = json.loads(run("due", "--repo", "a", day=1))
    assert item["repo"] == "a" and item["question"] == "Porquê?"
    run("drop", item["id"])
    assert "a:" not in run("stats") and "b: 0 solid, 0 partial, 1 missed" in run("stats")


def test_the_file_is_private(run, tmp_path):
    ask(run, "solid")
    assert (tmp_path / "x/q.json").stat().st_mode & 0o077 == 0


def test_the_project_name_is_the_same_in_subfolders_and_worktrees(tmp_path):
    (tmp_path / "app/.git/worktrees/fix").mkdir(parents=True)
    (tmp_path / "app/src").mkdir()
    (tmp_path / "elsewhere").mkdir()
    (tmp_path / "elsewhere/.git").write_text(f"gitdir: {tmp_path}/app/.git/worktrees/fix\n")
    assert review.repo_name(tmp_path / "app/src") == review.repo_name(tmp_path / "elsewhere") == "app"


def test_the_session_hook_mentions_due_questions_only_in_their_project(run, tmp_path):
    ask(run, "missed", "app")  # dated in the past, so already due
    hook = Path(__file__).parent.parent / "hooks/session_start.py"

    def start(folder, source="startup"):
        (tmp_path / folder / ".git").mkdir(parents=True, exist_ok=True)
        event = {"hook_event_name": "SessionStart", "source": source, "cwd": str(tmp_path / folder)}
        return subprocess.run([sys.executable, str(hook)], input=json.dumps(event), capture_output=True, text=True, check=True).stdout
    assert "1 saved question" in json.loads(start("app"))["hookSpecificOutput"]["additionalContext"]
    assert start("other") == "" and start("app", "compact") == ""
