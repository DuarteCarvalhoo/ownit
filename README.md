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

Tests: `uvx pytest`
