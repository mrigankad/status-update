# Turning raw input into done and next

Raw input is usually noisy: ticket exports with 80 rows, a commit log full of "fix typo", chat messages that mix news with small talk. This file says how to filter it down to what the status needs.

## Pick the window first

Set the reporting window before reading anything. A week is Monday to Sunday unless the team uses another rule. Drop everything outside the window, including items closed last week that you may remember.

## From tickets

Export or paste the tickets with their status, last changed date, and the milestone or epic they belong to.

Filter in this order:

1. Keep tickets that moved to Done or Released inside the window.
2. Keep tickets that changed the state of a milestone, such as "card flow passes staging".
3. Drop tickets that only moved a label, changed a title, or closed as duplicate.
4. Group the rest by epic. Each epic with real movement becomes one Done item.

Ticket states to map:

| Ticket state | In the status |
|---|---|
| Done, Released, Closed as fixed | Done, if it changed an outcome |
| In review, Ready for QA | Next, with "in review" dropped from the wording |
| Blocked, On hold | Blockers, with the owner from the ticket assignee's role |
| In progress with no movement for two weeks | Flag to the report as a stale item, not in the update |

## From commits

Commits show what the code did, not what the user got. Use them to fill gaps, not as the main source.

To list the commits in the window, run this in the repo (adjust the dates):

```bash
git log --since="2026-11-24" --until="2026-12-01" --no-merges --pretty=format:"%h %s"
```

Then:

1. Drop merge commits, version bumps, formatting-only changes and reverts that cancel out.
2. Group related commits by the feature they serve.
3. Write each group as an outcome, not a commit message. "Refund webhook handles replayed events" beats "fix handler idempotency".
4. Check the outcome against the ticket or test result before you claim it. A commit does not prove a test passed.

## From chat or meeting notes

Chat notes mix news, opinions and reminders. Pull out only three kinds of line:

- A result: something was done, measured or decided.
- A dependency: someone is waiting on someone else.
- A date: a milestone moved, or a date was set.

Ignore lines that only express mood or thanks. Keep a dated decision even when it is small, because it can explain a later change.

## Deciding what counts as done

Done is a change to an outcome. Use this test: if the reader asked "so what?", the answer should be a sentence about the product, the customer, the cost or the date. If the answer is "the ticket closed", the item does not belong in Done.

## Deciding what goes in next

Next is what the team will do in the coming window that the reader can check. Take the items from the plan for next week, then add any work that a blocker holds up. Drop items the team has not agreed to.

## Handling gaps

If the input does not cover a metric or a milestone:

- Mark the gap in the report, not in the update.
- Ask the owner for the number or the status.
- Do not estimate and present the estimate as a fact.

## Checklist before writing

- Window set.
- Tickets filtered and mapped.
- Commits used only to fill outcome gaps.
- Chat lines reduced to results, dependencies and dates.
- Every Done item is an outcome.
- Every Next item is checkable next week.
- Every gap is listed for the user.
