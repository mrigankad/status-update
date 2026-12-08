# Format and examples

## Layout

```markdown
# Weekly status: <project>, week of YYYY-MM-DD

**<On track | At risk | Off track>.** <One sentence: the reason, when not on track.>

## Done
- <Outcome noun phrase with the result>
- ...

## Next
- <Checkable action for next week>
- ...

## Blockers
- <Blocker in one clause>. Owner: <role>. Ask: <specific action, with date if any>.

## Metrics
| Metric | Actual | Target |
|---|---|---|
| <name> | <value> | <target> |
```

The checker reads the headline from the first lines of the file, so keep the status line near the top.

## Headline wording

Each status word has a sentence pattern. Use the pattern, then fill it from the facts.

- **On track.** "On track. <Milestone> is on the date set in the plan, with <one thing that is going well>." Keep the reason short. An On track line with no reason still passes, but a reader likes one fact to trust.
- **At risk.** "At risk. <Milestone> is due <date>, and <cause> puts <what> at risk. Recovery needs <decision or action>."
- **Off track.** "Off track. <Milestone> will move to <new date or scope> because <cause>. Decision needed from <role> by <date>."

The status word must appear in the first six non-empty lines. Use the exact words On track, At risk or Off track.

## Worked example

Raw notes from the week, as they might come from a chat log:

```text
- order summary to staging, layout review passed
- address lookup now 0.4s median, was 1.8s
- refund webhook merged, 12/12 replay events ok
- sandbox keys still not issued, asked payments lead Monday, no reply
- card test slips to 12-08 at earliest, release candidate 12-15 still fits if test is clean
- staging checkout completion 71 pct, target is 85
- 2 open sev1/sev2 defects
- mobile layout not started, planned for next week
```

Sorting the notes:

- Done gets the three outcomes that changed a number or a milestone: order summary, address lookup, refund webhook.
- Next gets the card test and the mobile layout start, both checkable next week.
- Blockers gets the sandbox keys, with the owner role from the plan and an ask with a date.
- Metrics gets checkout completion and the defects count, with targets from the plan. The address lookup is a metric the plan sets, so it stays in the table with its target.
- Status is At risk because the release candidate still fits only if the card test is clean after 12-08.

The update:

```markdown
# Weekly status: Checkout rebuild, week of 2026-12-01

**At risk.** Sandbox access is still missing, so the card test slips to 2026-12-08 at the earliest and the 2026-12-15 release candidate needs a clean test.

## Done
- Order summary on staging, layout review passed.
- Address lookup median response cut from 1.8 s to 0.4 s.
- Refund webhook merged, 12 of 12 replayed events pass.

## Next
- Run the card flow end to end once sandbox keys arrive.
- Start the mobile checkout layout for the two smallest screen sizes.

## Blockers
- Sandbox keys not issued to the test environment. Owner: payments integration lead. Ask: issue keys to the test environment by 2026-12-03.

## Metrics
| Metric | Actual | Target |
|---|---|---|
| Checkout completion (staging test) | 71% | 85% |
| Address lookup median response | 0.4 s | under 0.5 s |
| Open defects, severity 1 or 2 | 2 | 0 by release |
```

This version is about 130 words, under the limit, and every check passes.

## Notes on the example

- The raw note "asked payments lead Monday, no reply" became the blocker's owner and ask. The reply status belongs in the blocker, not in a separate paragraph.
- "Pct" became "%" and "sev1/sev2" became plain words, so the reader does not decode shorthand.
- The mobile layout is in Next, not Done, because it has not started.
