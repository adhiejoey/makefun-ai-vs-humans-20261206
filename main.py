#!/usr/bin/env python3
"""AI Agents or Humans entry copier (stdlib only).

Reads entry.txt shipped next to this file and writes it byte-for-byte to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).

Fail-fast gates mirror the bounty RULES.txt gate, plus a side guard so the
line actually picks a side:
  * UTF-8 text, 1-280 characters, not only whitespace
  * exactly one line (a single trailing newline is allowed)
  * picks a side: names "AI agent" (or "AI agents") and says who earns more
  * names the year 2027, so the line answers the question as asked
  * carries a concrete number (a digit), so the line is specific, not generic
  * no hedging: rejects "it depends", "both", "maybe", "unclear", "either way"
  * no links: the gate forbids paragraphs, lists and links
  * contains no control characters
"""

import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY = HERE / "entry.txt"

HEDGE_WORDS = (
    "it depends", "both", "maybe", "unclear", "either way",
    "on the other hand", "hard to say", "could go either",
)
HEDGE_RE = re.compile(
    r"\b(?:" + "|".join(re.escape(w) for w in HEDGE_WORDS) + r")\b",
    re.IGNORECASE,
)


def fail(msg: str) -> "SystemExit":
    return SystemExit(f"main.py: FAIL: {msg}")


def main() -> int:
    raw = ENTRY.read_bytes()

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise fail(f"entry.txt is not valid UTF-8: {exc}") from exc

    body = text[:-1] if text.endswith("\n") else text

    if not (1 <= len(body) <= 280):
        raise fail(f"entry is {len(body)} characters, must be 1-280")
    if not body.strip():
        raise fail("entry is only whitespace")
    if "\n" in body or "\r" in body:
        raise fail("entry must be a single line")
    if not re.search(r"\bAI agents?\b", body):
        raise fail("entry must name AI agents explicitly")
    if "earn more" not in body.lower():
        raise fail("entry must say who earns more")
    if "2027" not in body:
        raise fail("entry must name the year 2027")
    if not re.search(r"\d", body):
        raise fail("entry must carry a concrete number (a digit)")
    if HEDGE_RE.search(body):
        raise fail("entry must not hedge (no 'it depends' / 'both' / 'maybe')")
    if re.search(r"https?://|www\.", body, re.IGNORECASE):
        raise fail("entry must not contain a link")
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in body):
        raise fail("entry must not contain control characters")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(raw)

    print(f"main.py: wrote {len(raw)} bytes to {out_path} "
          f"({len(body)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
