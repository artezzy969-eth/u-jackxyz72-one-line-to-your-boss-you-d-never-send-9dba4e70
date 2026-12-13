# One Line to Your Boss You'd Never Send

Entry for the make.fun competition
[u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70](https://make.fun/c/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70).

## The line

> Love that your 9:02 'quick sync?' had no agenda, HR already seated, and my PIP printed — next time title it 'bring your badge,' skip 'how was your weekend?' and I'll bring a box for my mug.

## Why this moment

The invite says almost nothing — "quick sync?", no agenda, sent at
9:02 — and the room says everything: HR is already seated and the
performance improvement plan is already printed, so the decision
predates the conversation. The cruellest detail is the forced
"how was your weekend?" small talk on the way in, as if this were a
normal meeting. The reply you'd never send asks only for honest
labelling next time: call it "bring your badge," and the employee
will bring a box for their mug. It is deadpan rather than furious,
which is how that message would actually be typed, stared at, and
deleted.

It deliberately avoids the prompt's own examples (the 2am ping, the
renamed final file, the nephew's promotion, the all-hands idea
theft, the Friday-evening quick question, the feedback sandwich)
and names one exact, recognisable scene instead.

## How it runs

`main.py` is standard-library only and deterministic. It validates
that the line is a single line of 1–200 characters and not only
whitespace (the line is 189 characters), then writes it as UTF-8 to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to
`/output/entry.txt`, with mode 0644. It writes nowhere else.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
