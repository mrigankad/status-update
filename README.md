<p align="center"><img src="assets/logo.png" width="88" alt="status-update logo"></p>
<h1 align="center">status-update</h1>
<p align="center">Turns notes and tickets into a weekly status update: on track or not, done, next, blockers with an owner and an ask.</p>
<p align="center"><a href="https://github.com/mrigankad/status-update/releases"><img src="https://img.shields.io/github/v/release/mrigankad/status-update?color=111111&label=release" alt="release"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111111" alt="MIT"></a> <img src="https://img.shields.io/badge/python-3.8%2B-111111?logo=python&logoColor=white" alt="python"> <img src="https://img.shields.io/badge/Claude%20Code-skill-111111?logo=anthropic&logoColor=white" alt="Claude Code skill"></p>
<p align="center"><img src="assets/hero.png" alt="status-update"></p>
## What it does
Turns raw notes, tickets or commits into a weekly status update under 250 words: a headline (On track, At risk or Off track with the reason), done, next, blockers with owner and ask, and metrics against targets. Runs a checker that lints the keyword, owners, asks, targets and the word limit. Use when someone says "status update", "weekly status", "project update", "write the status", "turn these notes into an update", or pastes tickets or commit lists and asks what happened this week.

## How it works
1. **Gather the raw input.** Notes, ticket exports, commit lists or a chat log. For commits, use the approach in `references/source-extraction.md`. Keep what happened in the reporting window and drop planning chatter.
2. **Decide the status.** Compare the current milestone date with the plan. On track: no date at risk and no blocker past its due date. At risk: a date or scope is in danger and a recovery exists. Off track: the date or scope will not hold without a decision from someone above the team.
3. **Write the headline.** One line: the status word, then the reason in one sentence. Use `references/format-and-examples.md` for the wording.
4. **Pick the done items.** Three to five items that changed the outcome, not every ticket closed. Each is a noun phrase plus the result, such as "Address lookup median cut to 0.4 s".
5. **Pick the next items.** Two to four items for the coming week. Each one is something the reader can check next week.
6. **Write the blockers.** One bullet per blocker with `Owner:` and `Ask:`. The ask names the decision or action and a date when there is one. Read `references/metrics-and-blockers.md`.
7. **Write the metrics.** A table with Metric, Actual and Target. Add a short status note only when the actual misses the target.
8. **Check and fix.** Save the update as `status.md` and run `python -I scripts/check_status.py status.md`. Fix every FAIL. Decide each WARN. Run again until there are no FAILs and the score is at least 90.
9. **Cut to fit.** If the check says the update is over the limit, remove the weakest done item and shorten sentences. Do not drop a blocker or a metric target.

## Install
```sh
git clone https://github.com/mrigankad/status-update ~/.claude/skills/status-update
```
Restart Claude Code, then ask for it by name or run `/status-update`.

## Check the output
Every run ends with a checker pass. You can also run it yourself, no dependencies:
```sh
python scripts/check_status.py scripts/examples/status.bad.md
```

## The rules (18)
| # | Rule |
|---|---|
| 1 | The status word comes first |
| 2 | A reason goes with at risk and off track |
| 3 | The call follows the date, not the mood |
| 4 | Done lists outcomes |
| 5 | Done stays short |
| 6 | Next is checkable next week |
| 7 | Every blocker has an owner by role |
| 8 | Every blocker has a specific ask |
| 9 | Blockers have a date when one exists |
| 10 | Metrics always carry a target |
| 11 | A metric that has no target is a gap |
| 12 | One headline status, no mixed signals |
| 13 | Numbers are dated and sourced |
| 14 | No filler sentences |
| 15 | Use the same units as the plan |
| 16 | Dashes are commas or colons |
| 17 | Keep the update in one file |
| 18 | Point to detail, do not paste it |

Full rules with examples are in [SKILL.md](SKILL.md).

## Repo layout
| Path | What |
|---|---|
| `SKILL.md` | the skill Claude loads |
| `references/format-and-examples.md` | format and examples |
| `references/metrics-and-blockers.md` | metrics and blockers |
| `references/source-extraction.md` | source extraction |
| `scripts/check_status.py` | output checker |

## Part of a set
One of a family of Claude Code skills that ship with a checker and a designed README. See also [humanize](https://github.com/mrigankad/humanize).

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
[MIT](LICENSE)
