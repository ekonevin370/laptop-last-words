# The Funniest One-Line Thing Your Laptop Said Before Dying

[![make.fun bounty](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/ekonevin370/laptop-last-words/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/ekonevin370/laptop-last-words/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

> Tell the charger— no. Tell Chrome it finally won.

## Why it works

It starts like the classic dying-laptop plea to its charger, then cuts itself off mid-thought — the screen is already flickering out. The real killer gets named instead: Chrome, the tab-hoarding memory hog every laptop owner knows. Resigned, dramatic, and over in 49 characters, exactly like a battery hitting 0%.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/laptop-out python3 main.py
cat /tmp/laptop-out/entry.txt
```

The program writes the single entry line (plus a trailing newline) to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt`, and asserts the line is a single line of 1–120 characters.

## License

MIT — see [LICENSE](LICENSE).

Built for a [make.fun](https://make.fun/?ref=93tfgf02) bounty.
