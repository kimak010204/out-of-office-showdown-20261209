"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office auto-reply line to entry.txt.

The line:

    Thanks for writing! I'm away until Monday, recharging somewhere
    with worse Wi-Fi and better views.

Why this line: it is a message a real person would actually set as
an auto-reply (warm greeting, a return day, a reason for the
silence), it charms on the first read, the joke is gentle and dry
("worse Wi-Fi and better views" — the holiday is real, the inbox
is not), and the voice is specific: someone on a trip, not a
template. One line, readable at a glance on a phone.

Gate enforced here before writing: the file must be UTF-8 text of
1 to 120 characters, a single line, not only whitespace.
"""

import os
import sys

LINE = (
    "Thanks for writing! I'm away until Monday, recharging "
    "somewhere with worse Wi-Fi and better views."
)

MAX_CHARS = 120


def main() -> int:
    if not LINE.strip():
        print("error: line is empty or only whitespace", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(
            f"error: line is {len(LINE)} chars, exceeds {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("error: round-trip verification failed", file=sys.stderr)
        return 1
    if len(written) > MAX_CHARS or not written.strip():
        print("error: written file fails the gate", file=sys.stderr)
        return 1

    print(LINE)
    print(f"({len(LINE)} chars written to {out_path})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
