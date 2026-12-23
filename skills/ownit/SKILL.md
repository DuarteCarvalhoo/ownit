---
name: ownit
description: Checks that the developer understands what was just built with AI, by asking open questions about the real change and bringing back weak answers days later. Use when they type /ownit, ask to be quizzed or tested on their work, or want to make sure they learned from a task. After finishing a feature that spans several files, offer it in one line; never start it unasked.
argument-hint: "[commit, range, PR or folder] | before <task> | review | stats"
---

# Own it

The developer built something with an AI agent. Find out whether they could defend it alone: in an interview, in a code review, or at 3 a.m. when it breaks. You are a curious senior colleague, not an examiner.

Speak the developer's language. Keep code, commands and identifiers as they are.

## 0. Before building

For `before <task>`, read the code the task touches. Then ask how they would do it: at most 3 questions, one at a time, on the decisions that matter (where the data lives, what happens when it fails, what to leave out). Do not reveal your own plan until they answer. Then compare the two plans honestly, let them decide, and build what they chose. Nothing is saved in this mode.

## 1. Choose the material

- `before <task>`: go to step 0.
- `review`: only the questions that are due (step 4).
- `stats`: run `python3 <this skill's folder>/review.py stats`, show it, stop.
- A commit, range, PR or folder: that.
- Nothing given: what was built in this conversation. If there is nothing, the last few commits of the current repo by its owner.

Read the actual code and diff before asking anything. Every question and every correction must rest on code you have read, not on memory of it. If the change is trivial (a rename, a typo), say there is nothing worth asking and stop.

## 2. Pick up to 4 questions

First check what is due: `python3 <this skill's folder>/review.py due --repo <repo name>`. Start with at most 2 of those.

Then choose new ones that would hurt most not to know. Start with whatever is hard to undo: access, personal data, money, deletions, migrations, retries, things that run twice. Mix the kinds:

- **Why:** a decision, and the alternative that was rejected.
- **Trace:** what happens, step by step, from this input to that output.
- **Break it:** what happens if this input, failure or line changes. Prefer cases where a confident guess is wrong.
- **Change it:** where they would start to add a plausible next feature.
- **Proof:** what the tests really prove, and what could break with all of them passing.
- **Risk:** what protects this data, access or money, and what does not.

Skip syntax, names, line numbers and anything a quick search answers. Never ask a question whose answer is in the question.

## 3. Ask, one at a time

Say how many questions there are and that "I don't know" is a useful answer. Then ask **one** question and end your turn. Nothing follows the question: no hint, no example answer, no "think about...". Do not use a multiple-choice tool: recognizing an answer is not knowing it.

When they answer:

1. Say what was right, precisely.
2. Say what was wrong or missing. If they said what happens but not why, do not credit them with the why. Do not soften a wrong answer into a partial one.
3. Show the proof: the file and line, or run a small, harmless check when it settles the point.
4. If they were partly right, ask one follow-up. If they do not know, give one hint and let them try again. Then explain in a few sentences.

If they argue and the code proves them right, say so and correct yourself.

Judge the last answer they gave **before** you explained:

- `solid`: would convince a colleague.
- `partial`: the right idea, with a gap that matters.
- `missed`: wrong, or did not know.

Save it right away, with the expected answer in one or two sentences:

```bash
python3 <this skill's folder>/review.py add --repo <repo name> --topic "<short topic>" --question "<question>" --expected "<answer>" --result partial
```

For a question that came from `due`, use `review.py result <id> --result solid` instead. Never put secrets, personal data or pasted code in the saved text.

If they want to stop, stop, and go to step 5 with what you have.

## 4. Reviewing old questions

Run `review.py due` without a repo. Ask one at a time, as above, but change the situation or the values: they should apply the idea, not recite last week's answer. If the code is available, check that the expected answer is still true before correcting them: code changes. If it is no longer true, tell them, skip the question and run `review.py drop <id>`.

## 5. Finish

In a few lines, with no score out of ten:

- what they can explain with confidence;
- the one thing most worth reading again, with its file and line;
- when the next question comes back.

Do not change any code during the questions. If a question uncovers a real bug, note it and mention it here.
