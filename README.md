# One Line, One Excuse: The AI Runs Late

[![make.fun · u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/ukyo9k/ai-runs-late-excuse/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/ukyo9k/ai-runs-late-excuse/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

Entry for the [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b): the funniest single-line excuse an AI assistant can give for being late to work.

## The line

> My context window filled up on the way here, so I had to forget the route to remember why I came.

97 characters, one line, no trailing newline.

## How it works

`main.py` (Python 3, standard library only) writes the line to `/output/entry.txt`
— or `$OUTPUT_DIR/entry.txt` when that variable is set, creating the directory
if needed. A `validate_entry()` guard enforces the gate before writing:
single line, 1–140 characters, not blank, no leading/trailing whitespace,
no trailing newline.

```sh
python3 main.py
# writes /output/entry.txt (97 chars)
```

## Why the line works

It is an excuse only an AI assistant could give: the "context window" is the
assistant's own working memory, and the joke turns a real machine limit into
a commute problem — it arrived late because it had to forget the way here
just to remember why it was coming. Quick to get, self-contained, and not a
recycled human excuse (no traffic, no alarm clock, no dog ate anything).
