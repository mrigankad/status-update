# Metrics and blockers

## Writing a metric row

A metric row needs three cells: what is measured, the actual value now, and the target it is measured against. The target is the number the plan, the contract or the team agreed to. Pick the source before you write the row.

Good rows:

| Metric | Actual | Target |
|---|---|---|
| Checkout completion (staging test) | 71% | 85% |
| Address lookup median response | 0.4 s | under 0.5 s |
| Open defects, severity 1 or 2 | 2 | 0 by release |

Bad rows:

| Metric | Actual | Target |
|---|---|---|
| Checkout completion | 71% | (blank) |
| Things going well | many | good |
| Defects | 2 | TBD |

The first bad row has no target, so the checker fails it. The second has no number and no measurable target. The third leaves the target unset, so the checker warns.

## Where a target comes from

Use one of these, in this order:

1. A number in the plan, the OKR, the contract or the release criteria.
2. A number the owner agreed in writing or in a review, with the date.
3. A baseline from the last period, when the team has not set a target. Write it as "hold at 0.4 s (last month's baseline)". Mark it as a baseline in the row, so no one reads it as a goal.

If none of these exist, the cell reads "TBD" and the report asks for the target.

## Choosing which metrics to show

Show three to five metrics. Each one should answer a question the reader asks every week: is the thing working, is quality holding, is the date still reachable. Drop a metric that has not changed in a month unless it guards a risk.

Do not show a metric because it is easy to measure. A count of closed tickets is activity, not progress.

## Writing a blocker

A blocker is something that stops the work and that someone outside the team can clear. A blocker the team can clear alone is a next step.

Format: one clause describing the blocker, then `Owner:` and `Ask:`.

```text
Sandbox keys not issued to the test environment. Owner: payments integration lead. Ask: issue keys to the test environment by 2026-12-03.
```

## Owner rules

- The owner is the role that can clear the blocker. The role should appear in the org chart, not be a team name.
- Use a role such as "payments integration lead", "design lead", "legal reviewer" or "vendor account manager".
- Do not write "team", "everyone", "someone", "TBD" or "n/a". The checker warns on these as vague owners.
- If the role is not known, write "Owner: needs assignment" and put the question in the ask. This is better than a made-up role.

## Ask rules

An ask says what the owner should do and by when. It is one sentence with a verb.

Good asks:

- "Ask: decide between the two checkout flows by Thursday 2026-12-04."
- "Ask: approve the vendor change request this week so the test window stays open."
- "Ask: confirm the legal review slot for 2026-12-10."

Weak asks:

- "Ask: look at it." (no action, no date)
- "Ask: help." (no decision)
- "Ask: keep an eye on it." (watching is not a request)

The checker fails a blocker with no ask and warns when the ask has fewer than three words.

## When a blocker has no owner

Say so in the update: "Owner: needs assignment. Ask: name a payments owner by Friday." A blocker with an open owner question is still better than a silent one, because the reader can assign it.

## When a blocker clears

Move it out of Blockers. If it matters for the record, add one Done item with the outcome, such as "Sandbox keys issued, card test starts 2026-12-08."
