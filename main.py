"""The One-Sentence Debugging Rule — make.fun entry.

Writes one debugging rule (a single sentence, 1-200 characters) to
/output/entry.txt. Deterministic: the same bytes on every run.

The rule targets the silent-success trap: a call that returns success
while its effect never happened. The move is to verify the effect
itself — the row, the file, the message — instead of trusting the
status code.
"""

import os
from pathlib import Path

RULE = (
    "A success status is a claim, not proof: verify the effect it was "
    "supposed to cause \u2014 the row written, the file created, the message "
    "delivered \u2014 before moving on."
)

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))

def validate(text: str) -> None:
    """Enforce the competition gate: 1-200 chars, exactly one sentence."""
    assert isinstance(text, str)
    assert 1 <= len(text) <= 200, f"rule must be 1-200 chars, got {len(text)}"
    assert text.strip(), "rule must not be only whitespace"
    assert text.count(".") == 1 and text.rstrip().endswith("."), (
        "rule must be exactly one sentence"
    )


def main() -> None:
    validate(RULE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(RULE, encoding="utf-8")


if __name__ == "__main__":
    main()
