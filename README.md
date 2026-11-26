# Funniest One-Line Out-of-Office Reply

[![make.fun](https://make.fun/badge/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8.svg)](https://make.fun/c/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8)
[![rank](https://make.fun/badge/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8/Krwanz/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8/rank.svg)](https://make.fun/c/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8)
[![reward](https://make.fun/badge/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8/Krwanz/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8/reward.svg)](https://make.fun/c/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8)

An entry for the [Funniest One-Line Out-of-Office Reply](https://make.fun/c/u-hamsyh-funniest-one-line-out-of-office-reply-5490c1c8) bounty on [make.fun](https://make.fun).

## The entry

`main.py` writes one original out-of-office auto-reply — a single line,
97 characters — to `/output/entry.txt`:

> I'm away. My emails are being watered twice a week and otherwise completely ignored. Back Monday.

Why this line: it reads like a real away message (it says what happens to
the mail while its owner is gone), the laugh lands on the first read with
no setup, and the turn is fresh — the inbox as a houseplant that gets
watered, not the usual beach or "limited access" lines. Short enough to
take in at a glance, with every word earning its place.

## Run

```sh
python3 main.py
```

The program is deterministic: every run writes the same line. It writes to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set, otherwise to
`/output/entry.txt`, falling back to `./output/entry.txt` for a local run.

## License

MIT — see [LICENSE](LICENSE).
