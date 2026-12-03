# Planet Earth v2.0 Patch Notes

[![make.fun](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![rank](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/Hasanrdp/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/rank.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![reward](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/Hasanrdp/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/reward.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

Entry for the [make.fun bounty **Planet Earth v2.0 Patch Notes**](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c) ($2.00, top 3 paid).

## The line

> Fixed: birds no longer sing at 4 a.m. Regression: they now sing at 3:30 a.m., and the team has marked this 'expected behavior'.

One patch-note line (127 characters) in the voice of a software changelog:
a fix for the dawn chorus that regresses into an even earlier one, closed
out with the driest possible engineering shrug.

## How it works

`main.py` is the whole entry. It writes the line to `/output/entry.txt`
and nothing else. Before writing, it checks the text against a pinned
byte count (127) and SHA-256, so a changed line fails loudly instead of
shipping a different entry. The output is deterministic: every run writes
the same 127 bytes.

```sh
python3 main.py   # writes /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim for the entry

## License

MIT — see [LICENSE](LICENSE).
