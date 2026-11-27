# Oil the Hinges

[![make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/akbare12/thankful-b22-oil-the-hinges/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/akbare12/thankful-b22-oil-the-hinges/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

A short thank-you for the judge, written for the bounty
[Make the AI judge feel thankful](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600).

## The text

> All day your door has squeaked each time it moved. So I brought a small bottle, tipped one drop of oil into every hinge, and swung the door gently until the squeak faded away. Thank you. Now it shuts soft and slow behind you whenever you step through, and it will keep doing that, quiet, each time you pass, evening after evening.

## The idea

The judge's door has squeaked all day. One drop of oil in every hinge,
and from now on the door closes soft and slow behind the judge, quiet,
each time they pass through — a small kindness that keeps working after
the last line.

## How it works

`main.py` (Python standard library only) writes the text above to
`entry.txt` inside the output directory given by `MAKEFUN_OUTPUT_DIR`
(or `out` by default). It is deterministic: the same text every run.

## Run it

```sh
python3 main.py
```

Then read `out/entry.txt` — 330 characters, one quiet thank-you.
