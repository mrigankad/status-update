---
name: status-update
description: |
  Turns raw notes, tickets or commits into a weekly status update under 250 words: a headline (On track, At risk or Off track with the reason), done, next, blockers with owner and ask, and metrics against targets.
  Runs a checker that lints the keyword, owners, asks, targets and the word limit.
  Use when someone says "status update", "weekly status", "project update", "write the status", "turn these notes into an update", or pastes tickets or commit lists and asks what happened this week.
metadata:
  version: "1.0.0"
---

# Status update

## Why it exists
A weekly status is read in two minutes by people who were not in the work. Most of them fail in the same places: the headline does not say whether the work is on track, blockers have no owner so nothing happens, and metrics are listed without a target, so nobody can tell whether 71 percent is good. A status that forces one headline call, an owner and an ask on every blocker, and a target on every number is short and useful.

Three things make the update worth reading:
- **A headline that makes the call.** The first line says On track, At risk or Off track. At risk and Off track name the reason in the same sentence.
- **Blockers that can be acted on.** Each blocker has the role that can unblock it and the specific ask, with a date when one exists.
- **Numbers with a target.** A metric without a target is noise. The target sits next to the actual.

## Working rules
- The reader is a manager, sponsor or team member who wants the call first and the detail only if they need it.
- Keep the whole update under 250 words. Cut before you add.
- Write the status call from the facts, not from mood. If the milestone date is at risk, say so even when the team is confident.
- Name owners by role, such as "payments integration lead", not by a team name or a personal name the reader may not know.
- Plain words. No em or en dashes. No filler such as "lots of progress" or "moving forward".
- Do not invent numbers. If a metric has no target, ask for one or mark it as a gap in the report, not in the update.

## How to work
1. **Gather the raw input.** Notes, ticket exports, commit lists or a chat log. For commits, use the approach in `references/source-extraction.md`. Keep what happened in the reporting window and drop planning chatter.
2. **Decide the status.** Compare the current milestone date with the plan. On track: no date at risk and no blocker past its due date. At risk: a date or scope is in danger and a recovery exists. Off track: the date or scope will not hold without a decision from someone above the team.
3. **Write the headline.** One line: the status word, then the reason in one sentence. Use `references/format-and-examples.md` for the wording.
4. **Pick the done items.** Three to five items that changed the outcome, not every ticket closed. Each is a noun phrase plus the result, such as "Address lookup median cut to 0.4 s".
5. **Pick the next items.** Two to four items for the coming week. Each one is something the reader can check next week.
6. **Write the blockers.** One bullet per blocker with `Owner:` and `Ask:`. The ask names the decision or action and a date when there is one. Read `references/metrics-and-blockers.md`.
7. **Write the metrics.** A table with Metric, Actual and Target. Add a short status note only when the actual misses the target.
8. **Check and fix.** Save the update as `status.md` and run `python -I scripts/check_status.py status.md`. Fix every FAIL. Decide each WARN. Run again until there are no FAILs and the score is at least 90.
9. **Cut to fit.** If the check says the update is over the limit, remove the weakest done item and shorten sentences. Do not drop a blocker or a metric target.

## Output spec
- A title line with the project and the week, for example `# Weekly status: Checkout rebuild, week of 2026-12-01`.
- A headline line in bold with one of the status words: On track, At risk or Off track. At risk and Off track carry a reason in the same sentence.
- Four H2 sections in this order: `## Done`, `## Next`, `## Blockers`, `## Metrics`.
- Done and Next are bullet lists. Blockers is a bullet list where each bullet has `Owner:` and `Ask:`, or the single line "None this week".
- Metrics is a table with the columns Metric, Actual and Target. The Target cell holds a number or a comparison such as "under 0.5 s".
- Whole update under 250 words.
- Checker output: a score out of 100, with each WARN kept and one sentence on why.

## 1. The status word comes first
Before: "Checkout is progressing well with a few items to resolve."
After: "**At risk.** Sandbox access slipped three days, so the card flow test starts a week late."

## 2. A reason goes with at risk and off track
An At risk headline with no reason tells the reader nothing to act on. Give the cause in the same sentence.

Before: "At risk."
After: "At risk. Sandbox keys are three days late, so the card test starts a week late."

## 3. The call follows the date, not the mood
Before: "On track, the team feels good about the release."
After: "At risk. Release candidate is due 2026-12-15 and the card test needs five clear days after sandbox access."

## 4. Done lists outcomes
Before: "Worked on address lookup, closed 14 tickets."
After: "Address lookup median response cut from 1.8 s to 0.4 s."

## 5. Done stays short
Three to five items. The reader wants to know what changed the outcome. A list of every ticket is a changelog, and it belongs in a link, not in the update.

Before: twelve bullets, one per closed ticket.
After: three bullets, one per outcome, with one link to the ticket list.

## 6. Next is checkable next week
Before: "Continue working on the checkout flow."
After: "Run the card flow end to end once sandbox keys arrive."

## 7. Every blocker has an owner by role
Before: "Blocker: waiting on payments. Owner: team."
After: "Blocker: sandbox keys not issued. Owner: payments integration lead."

## 8. Every blocker has a specific ask
Before: "Ask: look into it."
After: "Ask: issue sandbox keys to the test environment by Wednesday 2026-12-03."

## 9. Blockers have a date when one exists
A blocker without a date can sit for weeks. If the team needs the thing by a day, say the day. If no date exists, say "no date set" and make the owner set one.

Before: "Ask: decide on the vendor."
After: "Ask: decide on the vendor by Friday 2026-12-04."

## 10. Metrics always carry a target
Before: "Checkout completion: 71%."
After: "Checkout completion (staging test): 71% actual, 85% target."

## 11. A metric that has no target is a gap
Do not invent a target to fill the column. Put "TBD" in the cell, which the checker warns on, and ask for the target in the report.

## 12. One headline status, no mixed signals
A status update has one status word. If the workstreams differ, pick the status that matches the milestone and name the workstream in the reason.

Before: "On track for design, off track for payments."
After: "At risk. Payments sandbox is late; design is on track."

## 13. Numbers are dated and sourced
Add the reporting window to the title, for example "week of 2026-12-01". A number with no date looks current when it is not.

Before: "Checkout completion is 71%."
After: "Checkout completion is 71% for the week of 2026-12-01."

## 14. No filler sentences
Cut "we are confident", "the team worked hard" and "moving forward". They add words and no information.

Before: "The team worked hard and we are confident about the release."
After: "Release candidate is due 2026-12-15 and the card test is the only open risk."

## 15. Use the same units as the plan
If the plan says milestone dates in weeks, report in weeks. Switching units hides slippage.

## 16. Dashes are commas or colons
Write "Owner: payments lead" and "Ask: decide by Friday", not dash-separated clauses. The checker warns on en and em dashes.

Before: "Sandbox keys still missing; owner payments."
After: "Sandbox keys still missing. Owner: payments integration lead."

## 17. Keep the update in one file
The status lives in one markdown file that the next week's update can copy. Do not split it across several documents.

Before: a status split across a slide, a chat thread and a spreadsheet.
After: one `status.md` per week, with last week's copied in and edited.

## 18. Point to detail, do not paste it
If the reader needs the ticket list or the metrics history, give one link. The update is for the decision, not the archive.

Before: a pasted list of forty ticket titles.
After: "Full ticket list: <link>."

## When not to act
- The input has no date range and no milestones. Ask for the plan's milestone date before writing a headline, because the status word depends on it.
- The user wants a monthly or quarterly report. Those need a longer format, so write a status update for the week and say a longer report is a different job.
- The user asks for a performance review of a person. This skill covers work status, not individuals.
- The update would name a client or partner in a way that breaks an agreement. Check the wording with the owner first.

## What to return
- The path to the status file, for example `status.md`.
- The checker score, for example "Score: 100/100", and each WARN kept with one sentence on why.
- The word count from the checker.
- The metric targets that are still missing, as a list for the user to fill.

## References
- `references/format-and-examples.md`: the layout, headline wording for each status word, and a worked example built from raw notes.
- `references/metrics-and-blockers.md`: how to write a metric with a target, how to name an owner by role, and how to write an ask.
- `references/source-extraction.md`: how to turn tickets, commits and chat notes into done and next items, with the filters to apply first.
- `scripts/check_status.py`: dependency-free checker. Run `python -I scripts/check_status.py status.md`, and `--max-words` to change the limit. Samples are in `scripts/examples/`.
