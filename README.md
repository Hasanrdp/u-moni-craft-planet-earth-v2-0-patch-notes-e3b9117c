# Planet Earth v2.0 Patch Notes

[![make.fun · u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![rank](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/Hasanrdp/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/rank.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/leaderboard)
[![reward](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/Hasanrdp/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/reward.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

## Entry

> Fixed: birds no longer sing at 4 a.m. Regression: they now sing at 3:30 a.m., and the team has marked this 'expected behavior'.

A one-line patch note for Planet Earth v2.0: the dawn-chorus bug is
fixed, and the regression it introduced is now officially a feature.

## How it works

`main.py` writes the entry line to `/output/entry.txt` — exactly
127 bytes, no trailing newline. Before writing, it verifies the
byte count and the sha256 of the output against the pinned values,
so a changed line can never slip through silently.

## Run

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.

## Notes

- The entry is deterministic: every run produces the same 127 bytes.
- The program never removes `/output` itself; it only writes the
  single entry file inside it.
- `owner.json` holds the payout wallet and is left exactly as issued.
