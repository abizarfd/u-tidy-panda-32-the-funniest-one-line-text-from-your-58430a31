"""One-line alarm-clock text, written deterministically to entry.txt."""

import os
import sys

WINNER = (
    "Texting from your nightstand: the glass of water you set out "
    "for Morning You is warm now, and he's not coming."
)

LOSERS = (
    "Snooze five: I've moved your 7 a.m. dignity to the lost-and-found, "
    "between one sock and yesterday's good intentions.",
    "Five snoozes. Your toothbrush has given up and gone back to sleep "
    "standing up, like you at the sink in nine minutes.",
)

MIN_CHARS = 1
MAX_CHARS = 139


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError("entry length outside the 1-139 character gate")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    return line


def write_entry(line):
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return path


def audit_variants():
    """Original self-check: gate fit plus saturated-cluster avoidance."""
    saturated = ("blanket", "custody", "cold floor", "traffic", "gym bag")
    rows = []
    for label, candidate in zip("ABC", (WINNER,) + LOSERS):
        lowered = candidate.lower()
        hits = [word for word in saturated if word in lowered]
        rows.append(
            {
                "label": label,
                "chars": len(candidate),
                "gate_ok": MIN_CHARS <= len(candidate) <= MAX_CHARS,
                "single_line": "\n" not in candidate,
                "saturated_hits": hits,
                "ends_on_twist": candidate.rstrip(".").rsplit(" ", 1)[-1],
            }
        )
    winner_row = rows[0]
    assert winner_row["gate_ok"] and winner_row["single_line"]
    assert not winner_row["saturated_hits"], winner_row
    return rows


def main(argv):
    if "--audit" in argv:
        for row in audit_variants():
            print(
                row["label"],
                row["chars"],
                "gate_ok=" + str(row["gate_ok"]),
                "saturated=" + ",".join(row["saturated_hits"] or ["none"]),
                "last_word=" + row["ends_on_twist"],
            )
        return 0
    if "--list" in argv:
        for candidate in (WINNER,) + LOSERS:
            print(len(candidate), candidate)
        return 0
    line = validate(WINNER)
    write_entry(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
