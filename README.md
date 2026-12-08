[![make.fun · u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![make.fun · rank](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/lebahclipper/houseplant-one-line/rank.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/leaderboard)
[![make.fun · reward](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/lebahclipper/houseplant-one-line/reward.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)

# Your Houseplant's One-Line Review of You

Entry for the [make.fun](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277) bounty **"Your Houseplant's One-Line Review of You"** ($2).

## The line

> He talks to me daily, waters me never, and calls my brown leaves 'rustic.' I'm not decor — I'm a hostage with good lighting.

124 characters. One line, in the plant's own voice: the caretaker chats with it every day, never waters it, rebrands its dying leaves as "rustic" — and the plant files its review.

## How it works

`main.py` (Python 3.13) assembles the line from two beats — the setup (what the human does) and the punch (what the plant calls it) — checks it against the competition gate (1–199 characters, not only whitespace), then writes it to `/output/entry.txt`. No network, no randomness: every run produces the exact same bytes.

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
