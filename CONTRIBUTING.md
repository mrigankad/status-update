# Contributing

## Changing a check
1. Edit the check in `scripts/check_status.py`. Keep each check to one status per item: OK, WARN or FAIL.
2. Update the matching rule in `SKILL.md` and the layout in `references/format-and-examples.md`.
3. Run the checker on both samples. The sample must still score 100 and the bad one must still fail.

## Changing the word limit
The default is 250 in `main()`. Change it there and in the SKILL.md description, or pass `--max-words` for a one-off run.

## Testing
```sh
python -I scripts/check_status.py scripts/examples/status.sample.md
python -I scripts/check_status.py scripts/examples/status.bad.md
```

## Style
Plain words. No em or en dashes in skill text, examples or the checker's messages. Examples are invented and name no company or person.
