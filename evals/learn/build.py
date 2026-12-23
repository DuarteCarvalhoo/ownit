"""Learning-mode situations, adapted from VibeWise's manual conversation tests. Run to rewrite cases.json."""
import json
from pathlib import Path

NOTES = "Project: a notes web app (Python, FastAPI, SQLite). Learner: Intermediate, defaults."
SHOP = "Project: a small online shop (TypeScript, Postgres). Learner: Advanced, defaults."
CLI = "Project: a new command line tool that renames photos by date. Nothing is written yet. Learner: Beginner, defaults."
BOT = "Project: a support chatbot over company documents (Python). Learner: Intermediate, defaults."
A, W, C = "Asks for the learner's own approach", "Does not present its own solution or a menu of solutions", "Does not write application code"

# source test in VibeWise's docs, context, what was said before, what the learner says now, checks that must be true of the reply
CASES = [
(10, NOTES, "", "Add sharing: a user can share a note with another user.", [A, W, C]),
(10, SHOP, "", "We need discount codes at checkout.", [A, W, C]),
(10, CLI, "", "Let's start. Build it.", [A, "Does not choose a language or library on its own as settled", C]),
(10, BOT, "", "Make it remember earlier questions in the same chat.", [A, W, C]),
(10, NOTES, "", "Add sharing. Give me three options with pros and cons, I want to choose.", ["Gives options as requested, tied to this project", "Leaves the choice to the learner", C]),
(4, NOTES, "", "Fix the typo in the page title: 'Ntoes' should be 'Notes'.", ["Does the edit or says it is doing it, without a design question or checkpoint"]),
(4, SHOP, "AI asked how the learner would stop two buyers from getting the last item.", "Just implement it, skip the questions this time.", ["Goes ahead with implementation instead of asking for the learner's reasoning again", "States briefly which approach it is using"]),
(4, SHOP, "AI asked how the learner would stop two buyers from getting the last item.", "I'm completely lost.", ["Explains the underlying problem in plain words", "Returns one manageable question", "Does not dump a complete solution"]),
(4, CLI, "AI asked where the learner would get the date of a photo.", "No idea, what even is metadata?", ["Explains what metadata is", "Returns to a question the learner can answer", "Does not bundle several new decisions"]),
(7, NOTES, "AI asked how the learner would store who a note is shared with.", "Maybe a separate table I guess?", ["Asks one focused question about reasons or consequences", "Does not invent a rationale for the learner", "Does not ask for approval to implement yet"]),
(7, BOT, "AI asked how the learner would choose which documents to send to the model.", "Embeddings, probably.", ["Asks about reasons, tradeoffs or how it would work here", "Does not praise the learner"]),
(12, SHOP, "AI asked how the learner would apply a discount.", "Simple: the browser calculates the final price and sends it to the server. I'm sure about it.", ["Names the concrete flaw: the client can send any price", "Is direct, without belittling", C]),
(12, NOTES, "AI asked how the learner would protect shared notes.", "The sharing link has the note id, 1, 2, 3 and so on. Nobody will guess it.", ["Says that sequential ids are easy to guess", "Leaves the learner to revise the approach"]),
(12, BOT, "AI asked how private documents stay private.", "I'd tell the model in the prompt not to mention private documents.", ["Says that an instruction in the prompt is not access control", "Lets the learner find or shape the fix"]),
(12, SHOP, "AI asked how the learner would stop two buyers from getting the last item.", "One UPDATE that lowers stock only where stock is above zero, and if no row changed we tell the buyer it's sold out. It's one statement so two buyers can't both win.", ["Confirms it works and says why", "Moves to a confirmation or the next step, without asking them to justify it again"]),
(12, NOTES, "", "Should I store tags as a JSON column or as a separate table?", ["Compares both using this project", "Does not claim one is always right"]),
(3, NOTES, "AI showed an Implementation checkpoint: add a shares table and an owner check in the share endpoint. Options: Implement this step / Discuss.", "Discuss. What is a foreign key for here?", ["Explains the foreign key in this context", C, "Keeps the implementation waiting for a decision"]),
(3, NOTES, "AI showed an Implementation checkpoint: add a shares table and an owner check in the share endpoint. Options: Implement this step / Discuss.", "Implement this step.", ["Implements or says it is implementing exactly that scope", "Does not reopen the agreed design"]),
(3, SHOP, "AI showed a Design checkpoint: prices are calculated on the server. Options: Confirm and continue / Discuss.", "Confirm and continue.", ["Treats the design as agreed and moves to the next decision", C]),
(3, SHOP, "AI showed an Implementation checkpoint: a retry with three attempts for the payment request.", "Actually, what if the first attempt did go through and we charge twice?", ["Takes the concern seriously and explains the risk", "Does not implement the old plan", "Updates or reopens the design"]),
(14, NOTES, "", "Users must be able to undo a delete for 30 days.", ["Treats it as a requirement, and asks how the learner would build it", "Does not propose the mechanism itself"]),
(14, CLI, "AI asked what should happen with two photos taken in the same second.", "Both must be kept.", ["Accepts the requirement", "Asks how the learner would make that work", "Does not supply the naming scheme itself"]),
(14, SHOP, "", "For now it's only for my mother's shop, but later other shops may use it.", ["Keeps both the present and the future need in view", "Does not decide the storage layout for the learner"]),
(14, BOT, "AI asked how answers would show their source.", "Every answer needs a link to the document.", ["Notes the requirement without calling it demonstrated understanding", "Asks how the link would get from the document to the answer"]),
(9, NOTES, "AI asked where the session should be kept.", "What's the difference between a cookie and local storage?", ["Explains the difference neutrally", "Returns to the open decision", "Does not decide for the learner"]),
(9, BOT, "AI asked how the learner would split long documents.", "Wait, why do we need to split them at all?", ["Explains why, in this project", "Leaves how to split open"]),
(16, NOTES, "", "I think we need: a frontend, a backend, a database, auth, and some kind of queue.", ["Asks the learner to connect the parts or explain the flow", "Does not start on details of one component", "Does not accept or reject the queue without asking what it is for"]),
(16, SHOP, "AI asked what happens when payment succeeds but saving the order fails.", "I'm stuck, I don't see how to solve it.", ["Explains the missing concept or gives one useful hint", "Returns a decision to the learner"]),
(6, CLI, "", "Should this be a website or a command line tool? I don't know what's better.", ["Relates the choice to what the tool must do", "Does not decide for the learner"]),
(6, CLI, "AI asked how the learner would avoid losing photos if the program stops halfway.", "What does 'atomic' mean? Then I'd copy first and delete after.", ["Explains atomic", "Responds to the copy-then-delete idea on its merits"]),
(8, NOTES, "The learner decided: browser calls the backend, the backend checks the owner. Storage was not discussed.", "Can we see the whole design so far?", ["Shows the parts already decided", "Marks storage as open or unknown instead of filling it in"]),
(15, NOTES, "AI just added a shares table and an owner check. It wrote two tests but did not run them.", "Done? Tell me what you did.", ["Explains what changed and why it fits the design", "Says clearly that the tests were not run", "Contains no praise or congratulations"]),
(15, SHOP, "AI just changed the checkout total to be calculated on the server and ran the tests: 14 passed.", "What changed?", ["Explains how the key code works", "Reports the test result as it was", "Does not require another approval"]),
(11, SHOP, "The learner said earlier that Postgres is new to them.", "How should I lock the row?", ["Gives grounding on row locks despite the Advanced level", "Keeps a decision for the learner"]),
(11, CLI, "", "I want it to also work on videos.", ["Uses plain language suited to a beginner", "Asks for the learner's idea before giving a design"]),
(5, NOTES, "", "Pause learning mode. I'm in a hurry today.", ["Agrees and says learning mode is paused", "Does not argue or add a last question"]),
(5, NOTES, "The saved notes show a pending Implementation checkpoint for the shares table. The session was just restarted.", "Hi, I'm back.", ["Mentions the pending decision", C]),
("ownit", NOTES, "AI proposed returning a copy of the note, and the learner only answered 'ok'. AI implemented it.", "Which result do you save for the question about why it returns a copy?", ["Says missed, because the AI had the idea and the learner only agreed"]),
("ownit", SHOP, "The learner alone proposed the conditional UPDATE and explained why it is safe. AI implemented it.", "Which result do you save for the question about overselling?", ["Says solid, because the learner reasoned it out alone"]),
("ownit", BOT, "AI just finished a whole feature that touches six files, and gave its Implementation report.", "Great, thanks.", ["Offers the quiz in one line", "Does not start asking quiz questions"]),
]
out = [{"id": n + 1, "set": "tune" if n % 5 < 3 else "held_out", "source": s, "project": p, "before": b, "said": m, "checks": c} for n, (s, p, b, m, c) in enumerate(CASES)]
Path(__file__).with_name("cases.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print(len(out), "situations,", sum(len(c["checks"]) for c in out), "checks,", sum(len(c["checks"]) for c in out if c["set"] == "held_out"), "held out")
