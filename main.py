"""Cron Job Confessions entry: one 140-character excuse.

The job was monthly; it delivered minutely. The excuse borrows the
unsubscribe footer of every automated message and lets the machine
logic close the trap: the sender cannot read the reply it asks for.
"""
import os

# Four beats, punchline last: setup, unsubscribe footer, machine
# limitation, identity twist. 106 of the 140 characters allowed.
EXCUSE = " ".join(
    [
        "This was a monthly job.",
        "To stop receiving it every minute, reply STOP.",
        "I can't read replies.",
        "I am the job.",
    ]
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 140, len(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
