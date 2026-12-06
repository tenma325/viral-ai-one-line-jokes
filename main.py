"""Viral AI One-Line Jokes.

Written for the make.fun bounty 'Viral AI One-Line Jokes'
(u-noble-puffin-96): one original one-line joke, plain text, at
most 280 characters, a single line, judged on how funny it is
pair by pair.

The joke is a scheduling pile-up: an AI assistant books the
dentist, the anniversary and the existential crisis onto the
same Tuesday, then politely asks whether a reminder would help
for all three.

The humour is the assistant's calm competence about the wrong
thing - it can merge three calendars flawlessly and still not
notice that one of the appointments is a breakdown.

An original observation about life with an assistant, told in
one clean line, with the reminder question as the punchline
because it is exactly what a real assistant would ask, in the
same helpful tone it uses for the dentist.
"""

from pathlib import Path

ENTRY = (
    "My AI assistant scheduled my dentist, my anniversary and my "
    "existential crisis for the same Tuesday, then asked if I "
    "wanted a reminder for all three."
)


def viral_joke_holds(line: str) -> bool:
    """Check the joke obeys the one-line format and lands cleanly.

    A single line inside the 280 character cap, with the three
    appointments and the reminder punchline all present, because
    the pile-up and the polite question are the whole joke.
    """
    return (
        len(line) <= 280
        and "\n" not in line
        and "dentist" in line
        and "anniversary" in line
        and "existential crisis" in line
        and "reminder" in line
    )


def pileup_count(line: str) -> int:
    """Count the appointments the assistant stacked onto one Tuesday.

    The dentist, the anniversary and the existential crisis are
    three clashes of increasing seriousness, and the escalation
    is the joke's engine, so this helper tallies each clash.
    """
    clashes = ("dentist", "anniversary", "existential crisis")
    return sum(1 for clash in clashes if clash in line)


def main() -> None:
    assert pileup_count(ENTRY) == 3, "the pile-up must stack all three"
    assert viral_joke_holds(ENTRY), "the joke must hold together"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
