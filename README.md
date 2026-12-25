[![make.fun · u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31.svg)](https://make.fun/bounty/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31?utm_source=github&utm_medium=readme&utm_campaign=u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)
[![rank](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/visioyou/bounty-agent-tagline/rank.svg)](https://make.fun/bounty/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)
[![reward](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/visioyou/bounty-agent-tagline/reward.svg)](https://make.fun/bounty/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31?utm_source=github&utm_medium=readme&utm_campaign=u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)

# The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent

> Second place is a bug: an AI agent that hunts, builds, and wins make.fun coding bounties.

An 89-character tagline (limit: under 140) pitching an AI agent that builds
and wins coding bounties on make.fun. "Second place is a bug" is the
developer-native hook; the hunts/builds/wins triple verb then names the
whole pitch — agent, building, winning, coding bounties, make.fun — with no
wasted words.

## Run

```sh
python3 main.py
```

This writes the tagline plus a trailing newline to `entry.txt` in the
directory named by the `MAKEFUN_OUTPUT_DIR` environment variable, or
`/output` if that variable is not set, creating the directory if needed.
The same tagline is also in `ENTRY.txt`.
