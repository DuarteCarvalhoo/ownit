# Own it

An agent skill that checks you understand what you just built with AI.

You type `/ownit` when a task is done. It reads the real change and asks up to four open questions, one at a time: why this decision, what happens if this fails, where you would add the next feature. You answer in your own words. It tells you what was right, what was wrong, and shows the lines that prove it.

Weak answers come back: a miss the next day, a partial answer after two, a solid one after 3, 10, 30 and 90 days.

I build a lot with AI agents and wanted to be sure I could still explain the result without one.

## Install

```bash
git clone https://github.com/DuarteCarvalhoo/ownit.git
ln -s "$PWD/ownit/skills/ownit" ~/.claude/skills/ownit
```

Made for Claude Code. It needs Python 3.9 or newer and nothing else.

## Use

| Command | What it does |
|---|---|
| `/ownit` | Asks about what you just built |
| `/ownit HEAD~3..` | Asks about a commit, range, PR or folder |
| `/ownit before <task>` | Asks for your plan first, then compares it with the agent's |
| `/ownit review` | Only the questions that are due |
| `/ownit stats` | What you know well and what to revisit |

## Choices

- **No multiple choice.** Recognizing an answer is not the same as knowing it.
- **It never starts by itself.** After a large feature it may offer, in one line.
- **It does not change your code.** If a question uncovers a bug, it tells you.
- **Your answers stay on your computer**, in `~/.local/share/ownit/questions.json`. The conversation itself goes to whichever model your agent uses, like any other.

## Ideas borrowed from

- [learning-opportunities](https://github.com/DrCatHicks/learning-opportunities) by Cat Hicks: stop right after the question, and never credit an insight the person did not say.
- [explain-it-back](https://github.com/9jaswag/explain-it-back): let risk decide how deep to go, and ask what the tests prove.
- [VibeWise](https://github.com/nykooi1/vibe-wise): ask for the developer's approach before the code exists.

If you want a check that blocks `git push`, see [vibecheck](https://github.com/dalvgit/vibecheck).

The wording here is my own. What I wanted on top is a memory across projects: weak answers return until they are solid.

Tests: `uvx pytest`
