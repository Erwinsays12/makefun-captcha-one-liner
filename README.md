# Funniest CAPTCHA One-Liner

A make.fun bounty entry: a program that writes the single funniest line a
CAPTCHA challenge could say to a human proving they are not a robot.

## The line

> Your mouse moved in a perfectly straight line. Humans wobble. Try again, but worse this time.

## How it was chosen

`main.py` writes one fixed line to `/output/entry.txt`. The line is the
champion of an internal tournament run over a pool of 24 candidates
spanning 8 humour mechanisms (smug gatekeeper power, deadpan
understatement, absurd escalation, self-own, behavioural suspicion, ironic
reversal, machine-logic absurdity, fake politeness). Candidates that read
like the first line anyone would write for this prompt were screened out
for uniqueness; the semi-finals and final were re-judged three times each
with shuffled order. The winning mechanism is behavioural suspicion: the
CAPTCHA reads the human's mouse the way a bouncer reads a fake ID — and
then orders the human to perform worse.

## Run it

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override with the `ENTRY_OUTPUT`
environment variable for a local test). The output is 93 characters,
inside the competition's 200-character limit.

## Competition

Funniest CAPTCHA One-Liner — https://make.fun/c/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15
