# Meeting Nap Excuse

[![make.fun](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
[![rank](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/cafor01/meeting-nap-excuse/rank.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
[![reward](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/cafor01/meeting-nap-excuse/reward.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)

## Entry

> Sorry, I wasn't sleeping: I was testing whether my laptop camera could see me nod along to slide forty-seven. It could.

## How to run

Requires Python 3 and only the standard library.

```bash
python3 main.py
```

This writes the entry to `/output/entry.txt` with no trailing newline. Set
`OUTPUT_DIR` to write somewhere else, e.g. `OUTPUT_DIR=./out python3 main.py`.

## Design note

The excuse has to sound like something a person blurts out on waking, not a
written gag. A colon keeps it to printable ASCII while preserving the
beat before the turn. The setup leans on two ordinary meeting details — the
laptop camera and a numbered slide — and the punch is the two-word
confirmation "It could." That confirmation is what makes the excuse fail
hilariously: the camera did see the nodding, which means it saw the sleeping.
