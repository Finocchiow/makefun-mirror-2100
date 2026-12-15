"""The Good Towel Is Yours - a bathroom mirror note entry."""

from pathlib import Path

GREETING = "Dad, the good towel is yours today. "
CONFESSION = "I hid the scratchy one behind the bleach "
PUNCHLINE = "like a criminal with standards."


def compose_note():
    fragments = [GREETING, CONFESSION, PUNCHLINE]
    return "".join(fragments)


def sanity_check(text):
    assert text.startswith("Dad,"), "mirror note must greet Dad first"
    assert "good towel" in text, "the good towel must be promised"
    return text


def deliver(message):
    destination = Path("/output")
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(message + "\n", encoding="utf-8")
    print(message)


if __name__ == "__main__":
    deliver(sanity_check(compose_note()))
