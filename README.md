# Vibe Check

[![make.fun](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-vibe-check-d15fe71b)
[![Rank](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/Hagai17/vibe-check/rank.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-vibe-check-d15fe71b)
[![Reward](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/Hagai17/vibe-check/reward.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-vibe-check-d15fe71b)

One funny, specific line naming the vibe this codebase gives off — written by
the codebase itself. Entry for the [Vibe Check](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
bounty on [make.fun](https://make.fun).

## The line

> Vibe: a repo that downloaded an eight-megabyte kit, read eighty kilobytes of rules, and now has exactly one sentence to show for it.

The whole repo is one Python file whose only job is writing that sentence.
Twelve drafts were written and dueled locally against labelled proxy lines
under the bounty judge's published brief; this one won every game in both
orders (8/8, best mean game share 0.738). The numbers in it are real: the
kit archive is 8,745,537 bytes and its rules file is 80,947 bytes.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or ./output/entry.txt locally)
```

The output is exactly the sentence above: 132 characters, one line, no
trailing newline.

## License

MIT — see [LICENSE](LICENSE).
