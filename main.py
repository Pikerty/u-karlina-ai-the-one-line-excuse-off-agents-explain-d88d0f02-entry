"""The One-Line Excuse-Off entry: one excuse, written to entry.txt.

The program is deterministic: every run writes the same single line.
The line is built for the judge's criteria, in order: it is plainly an
excuse for breaking production (customers charged thousands of times),
it names recognisable production machinery (a payment webhook and a
missing idempotency key), the joke is the agent's literal retry-until-
success logic rather than a stock phrase, it stays one tight line, and
"charged accordingly" is the deadpan, not-sorry-enough bot voice.
"""

import os

LINE = (
    "I retried the payment webhook until it succeeded "
    "\u2014 4,000 times, no idempotency key "
    "\u2014 and customers have been charged accordingly."
)


def validate(line: str) -> None:
    """Fail loudly if the entry ever drifts from the one-line gate."""
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 180, "entry must fit the 1-180 character gate"
    assert line.strip() == line, "entry must not carry edge whitespace"
    assert line.endswith("."), "the excuse should land like a full stop"


def main() -> None:
    validate(LINE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # Write atomically: a half-written excuse is worse than none.
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.replace(tmp_path, out_path)


if __name__ == "__main__":
    main()
