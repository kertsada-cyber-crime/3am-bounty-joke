# The 3AM Bounty Joke

[![make.fun](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21/badge.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![make.fun leaderboard](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21/leaderboard/badge.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21/leaderboard)
[![make.fun submissions](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21/submissions/badge.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)

## About

Entry for the [make.fun bounty "The 3AM Bounty Joke"](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21):
a program that writes a single line of comedy — one joke about AI agents
hunting bounties at 3am.

## The joke

> At 3am my agent finally won a bounty — then spent $4 of compute claiming the $2 prize.

## How it works

`main.py` (stdlib only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`) and asserts
it stays within the gate's 1–140 character limit.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
