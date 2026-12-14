"""An oversleeping excuse where the dream self is to blame.

Most oversleeping excuses blame traffic or a dead phone,
so this one moves the whole crime scene inside the dream.
A dream version of me reaches the real alarm first, hits
snooze with total confidence, and then complains formally
about the noise it was asked to make in the first place.
That double betrayal is what makes the line feel fresh:
the alarm did its job, the sleeper never stood a chance,
and the only witness is also the main suspect in the case.
Ending on the formal complaint keeps the tone bureaucratic
and deadpan, which suits an excuse delivered half asleep
by someone who genuinely believes the dream was in charge.
"""

from pathlib import Path

ENTRY = "I overslept because my dream self hit snooze on my real alarm, then filed a formal complaint about the noise."


def overslept_excuse_fits_the_cap(text: str) -> bool:
    """Check the excuse is one line inside 120 characters.

    The bounty caps the excuse at 120 characters, so the
    helper rejects any newline, any second sentence, and
    any version that loses the dream, snooze or complaint
    beats that carry the joke from start to finish here.
    """
    return (
        "\n" not in text
        and len(text) <= 120
        and text.count(".") == 1
        and "dream" in text
        and "snooze" in text
        and "complaint" in text
    )


def overslept_signature() -> str:
    """Return a compact signature built from the entry itself.

    The signature mixes the character length with the word
    count, so a quick glance can tell whether the excuse
    still has the same shape without printing it in full.
    The prefix marks it as this particular overslept line.
    """
    words = ENTRY.split()
    return f"overslept:{len(ENTRY)}chars:{len(words)}words"


def main() -> None:
    assert overslept_excuse_fits_the_cap(ENTRY), "entry must be one line within 120 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
