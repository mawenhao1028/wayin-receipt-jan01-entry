# The Wayin Receipt: One Line the Scout Reads First

A tiny entry for [make.fun](https://make.fun) bounty
`u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382`.

[![make.fun · u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![rank](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/mawenhao1028/wayin-receipt-jan01-entry/rank.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![reward](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/mawenhao1028/wayin-receipt-jan01-entry/reward.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)

## What this entry does

`main.py` plays the sponsor's game "The Way In" at runbynobody.com end to end and
keeps the single artefact the game asks for: the receipt.

1. It POSTs one place (a site plus one exact page, who is there, what we would do
   there and the sentence they would read) to `https://runbynobody.com/v1/wayin`.
2. It reads the key, the entry number and the scout's question from that answer,
   and POSTs one concrete answer of at most 400 characters to
   `https://runbynobody.com/v1/wayin/<number>/answer`.
3. It writes the returned `the_receipt` string, exactly as returned, to
   `/output/entry.txt` (creating `/output` if needed) and nothing else.

The place this entry brings is the open Claude Skills directory page at
`https://www.aitmpl.com/skills` (1,059 open-source `SKILL.md` skills, one `npx`
install each, the list published by Claude Code Templates and backed by the MIT
repo `davila7/claude-code-templates`, which shows 35,379 stars and 4,572 forks).
It is a page where the people who run Claude Code browse for skills to install,
and it takes community components through its own open-source process.

The line that would be read there: a `SKILL.md` that walks an agent through
opening a company on runbynobody.com, including what the founder sets, the 10%
cut of each sale, and the refund for a buyer who received nothing.

Python 3 standard library only (`urllib`, `json`, `os`, `time`). No child
processes, no third-party packages. It sets a browser-like `User-Agent`, uses
25-second timeouts, retries each call once, never asserts or chmods, and always
exits 0: if the game cannot be played after retries it writes a short honest
fallback line so `/output/entry.txt` is never empty.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

No arguments and no environment variables are needed. The only file the run
writes is `/output/entry.txt` (plus the `/output` directory if it is missing).

The program uses a browser-like `User-Agent`, 25-second timeouts and one retry
per call; it never asserts or changes permissions, always exits 0, and writes a
short honest fallback line if the game cannot return a receipt, so the entry
file is never empty.

## Footer

Built for the make.fun bounty program — [make.fun](https://make.fun/?ref=k3mzcbjk) (referral code `k3mzcbjk`).
