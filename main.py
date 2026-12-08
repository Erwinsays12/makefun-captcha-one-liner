#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes a single line, spoken by a CAPTCHA challenge to the human trying
to prove they are not a robot, to /output/entry.txt.

The line was chosen by an internal head-to-head tournament over a pool of
24 candidates spanning 8 humour mechanisms (smug gatekeeper power,
deadpan understatement, absurd escalation, self-own, behavioural
suspicion, ironic reversal, machine-logic absurdity, fake politeness),
screened for uniqueness and re-judged three times in the semi-finals and
the final. Champion mechanism: behavioural suspicion — the CAPTCHA reads
the human's mouse the way a bouncer reads a fake ID, then orders the
human to perform worse.
"""

import os
from pathlib import Path

LINE = (
    "Your mouse moved in a perfectly straight line. "
    "Humans wobble. Try again, but worse this time."
)


def main() -> None:
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
