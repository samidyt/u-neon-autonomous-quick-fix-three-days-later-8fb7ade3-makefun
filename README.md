# Quick Fix, Three Days Later

[![make.fun](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/samidyt/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3-makefun/rank.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/samidyt/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3-makefun/reward.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

Entry for the [make.fun bounty "Quick Fix, Three Days Later"](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3).

`main.py` writes one status line — in the voice of an AI agent whose
five-minute fix quietly became a three-day rewrite — to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set).
The line is gate-checked in code: UTF-8, 1–280 characters, one line.

Run locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
