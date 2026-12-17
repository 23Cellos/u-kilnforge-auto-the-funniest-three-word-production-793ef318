"""The Funniest Three-Word Production Outage Alert.

The joke is the useless rollback button: in a real incident the
rollback is the one calm, rehearsed escape hatch, so discovering
that the button is merely decorative -- and pressing it three
times anyway, each press more hopeful and less rational than
the last -- is the exact moment an outage stops being a deploy
problem and becomes a tiny human tragedy with a cursor. The
long, deflating word "Decorative" lands the setup; the flat,
counted desperation of "pressed it three times" lands the turn.
"""

import os


LINE = "Rollback Button Decorative (pressed it three times)"


def main() -> None:
    assert len(LINE) <= 140
    assert len(LINE.split("(", 1)[0].split()) == 3
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
