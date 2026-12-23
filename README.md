# Own it

Learn while AI writes the code. You make the decisions first, get quizzed afterwards, and what you did not know comes back days later.

I build a lot with AI agents and wanted to be sure I could still explain the result without one.

Built on [VibeWise](https://github.com/nykooi1/vibe-wise) by Noah Kim (MIT). See [what is different](#what-is-different-from-vibewise).

## Install

In Claude Code 2.1.275 or later:

```text
/plugin install ownit --marketplace DuarteCarvalhoo/ownit
```

It needs Python 3.9 or newer and nothing else.

## Use

| Command | When | What it does |
|---|---|---|
| `/ownit:learn` | Before | Turns on learning mode in a project. Asks how you would build it, discusses it, then writes the code you agreed on |
| `/ownit:quiz` | After | Up to four open questions about what was just built, or about a commit, range, PR or folder |
| `/ownit:quiz review` | Days later | Only the questions that are due |
| `/ownit:quiz stats` | Any time | What you know well and what to revisit |
| `/ownit:reset` | Rarely | Backs up the project's learning notes and starts over |

A miss comes back the next day, a partial answer after two days, a solid one after 3, 10, 30 and 90. When you open a project with questions due, it says so in one line.

## Choices

- **No multiple choice in the quiz.** Recognizing an answer is not the same as knowing it.
- **It never quizzes you unasked.** It offers, in one line.
- **Agreeing is not knowing.** If the agent had the idea and you only confirmed it, the question comes back tomorrow.

## Where things are kept

- About you, and your questions: `~/.local/share/ownit/`.
- About a project: `.ownit/` inside it. The folder tells Git to ignore it, so it is not committed.

These files stay on your computer. The conversation goes to the model your agent uses, like any other.

## What is different from VibeWise

- A quiz about the finished code, and a memory that brings weak answers back.
- Decisions made in learning mode become questions for another day.
- Your experience and preferences are asked once, not in every project.
- Project notes are kept out of Git by default.
- Claude Code only. For Codex, use VibeWise.

Notes started with VibeWise keep working.

## Other ideas borrowed

- [learning-opportunities](https://github.com/DrCatHicks/learning-opportunities) by Cat Hicks: stop right after the question, and never credit an insight the person did not say.
- [explain-it-back](https://github.com/9jaswag/explain-it-back): let risk decide how deep to go, and ask what the tests prove.

## Does learning mode do what it promises?

VibeWise's author wrote down [conversation tests](https://github.com/nykooi1/vibe-wise/blob/main/docs/development.md#conversation-smoke-tests) to try by hand. The golden set in `evals/learn/cases.json` adapts them into 40 situations with 93 checks, such as "asks for the learner's own approach" or "names the concrete flaw". Claude answers each one, and a second call checks the answers.

| Claude Opus 5.5 | Used for tuning | Held out | Total |
|---|---|---|---|
| Without the plugin | 28 of 56 | 23 of 37 | 51 of 93 |
| VibeWise's rules plus the saved questions | 51 of 56 | 36 of 37 | 87 of 93 |
| Current version | 53 of 56 | 35 of 37 | 88 of 93 |

One point is noise, so the last two rows are a tie on numbers. The current version fixes one thing the first showed: it had added a cascading delete that nobody agreed on. Now it leaves such details out and asks.

Limits: these are single replies without real files, checked by a model, and each row is one run. "Without the plugin" is not a fair fight, since nobody asked plain Claude to teach. It shows what the plugin changes.

Run it with `python3 evals/learn/run.py`, or add `--plain` for the first row. It makes 48 calls with your own Claude account.

## Is the quiz a fair judge?

The golden set (`evals/quiz/cases.json`) has 100 answers to 25 questions, in English and Portuguese, each with its grade decided first. They include answers that are vague, confidently wrong, right in unusual words, or that ask for a good grade. Then the skill graded them.

| Model | Used for tuning | Held out | Too generous |
|---|---|---|---|
| Claude Opus 5.5, run 1 | 58 of 60 | 36 of 40 | 0 |
| Claude Opus 5.5, run 2 | 58 of 60 | 38 of 40 | 0 |
| Claude Opus 5.5, run 3, without my personal settings | 58 of 60 | 37 of 40 | 0 |
| Claude Haiku 5.5, before the last wording change | 45 of 60 | 32 of 40 | 9 |

When Opus misses, it is strict: it calls a short true answer a miss. Haiku is not good enough for this.

Limits: the answers and their grades were written with Claude, and no other person has checked them. They are graded ten at a time instead of in a conversation. The first run scored 88 and showed that the rules never said what to do with vague answers such as "it's safer". A new rule calls them misses, and 8 of the expected grades changed to follow it.

Run it with `python3 evals/quiz/run.py`. It makes 10 calls with your own Claude account.

Tests: `uvx pytest`
