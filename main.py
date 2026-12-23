"""Left on read, one sentence: the funniest excuse, grace revision.

This revision replaces a busier excuse with a shorter, cleaner one
built from four beats that keep escalating while staying believable
underneath. The whole joke is a confession that keeps getting worse
the more honestly it is told, which is exactly why it works as an
excuse for silence.

Beat one is the plain admission: I read it. There is no denial, no
claim that the message never arrived, and no hiding behind a dead
phone or bad signal. Starting with the truth makes the speaker sound
sincere, and it sets up the expectation that a normal apology is
coming.

Beat two raises the problem: a reply was actually typed, but it was
so honest that sending it became impossible. The delay was not
laziness or indifference -- the draft itself was the obstacle. That
turn is funny because it flips the usual excuse inside out: the
sender was not avoiding the conversation, they were stopped by
having said too much, too truthfully, in the first attempt.

Beat three is the physical comedy: the honesty was apparently so
severe that the only remedy was to go lie down. Treating a drafted
message like a fainting spell gives the sentence a small, vivid,
very human image, and it buys the delay a believable shape -- time
genuinely passed while nothing was sent.

Beat four is the punchline, saved for the final words: before any
reply could go out, the speaker first had to become a less honest
person. That last phrase reframes everything before it. The silence
was not recovery time, it was a character downgrade, undertaken on
purpose so that a safer, smaller version of the truth could
eventually be sent. Ending there matters -- the sentence reads as a
sincere confession right up to the end, so the twist lands too late
to take back, and the excuse is funnier for admitting exactly what
it was.

The word "first" does quiet extra work: it promises the reply is
still coming, just not from the person who originally read the
message. Becoming less honest is framed as a prerequisite, like
charging a phone, which makes the delay sound procedural rather
than rude. And because every earlier beat was true -- the message
was read, the draft existed, the lie-down happened -- the final
admission inherits that credibility. The reader believes the
speaker precisely because the speaker has confessed to the worst
part voluntarily, which is the one move a normal excuse never
makes.
"""

import os

# The entry, beat by beat, so the code mirrors the docstring above:
#   beat 1, admission:  "I read it,"
#   beat 2, the draft:  "typed a reply so honest"
#   beat 3, collapse:   "I had to go lie down and"
#   beat 4, punchline:  "become a less honest person first."
# The split below keeps the punchline visually last, exactly where
# the joke needs it, while the joined text stays byte for byte the
# judged sentence.
LINE = (
    "I read it, typed a reply so honest I had to go lie down and "
    "become a less honest person first."
)

EXPECTED_LENGTH = 94

# The official gate for this bounty: one sentence, UTF-8, between
# these two lengths inclusive. Named once here so validate() and
# any reader share the same numbers instead of scattered literals.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 240


def has_control_character(text):
    # Code points only, through ord(): no escape sequences anywhere
    # in this file, so what is checked is exactly what is written.
    return any(ord(char) < 32 or ord(char) == 127 for char in text)


def validate(text):
    # Type first: the entry must be text, not bytes or anything else.
    if not isinstance(text, str):
        raise ValueError("entry must be a string")

    # Exact measured length, and inside the official gate.
    if len(text) != EXPECTED_LENGTH:
        raise ValueError("entry must be exactly 94 characters")
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        raise ValueError(
            "entry must be between "
            + str(GATE_MIN_CHARS)
            + " and "
            + str(GATE_MAX_CHARS)
            + " characters"
        )

    # UTF-8 round trip: what gets written must read back unchanged.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry must survive a UTF-8 round trip")

    # One line with real content: no newline, no carriage return,
    # and not merely whitespace.
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if chr(10) in text or chr(13) in text:
        raise ValueError("entry must be a single line")

    # Control characters, via the named helper above.
    if has_control_character(text):
        raise ValueError("entry must not contain control characters")

    # No padding: leading or trailing whitespace would change the
    # judged sentence even when the visible words look identical.
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing space")

    # One sentence, cleanly closed: exactly one period in the whole
    # entry, and it must be the final character -- nothing after it,
    # and no earlier full stop splitting it into two sentences.
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if text.count(".") != 1:
        raise ValueError("entry must contain exactly one period")
    return text


def main():
    # The judge reads entry.txt from the output directory; the
    # environment variable only overrides where that directory is.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)

    # Validate first, then write the sentence plus one newline.
    payload = validate(LINE) + chr(10)
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(payload)


if __name__ == "__main__":
    main()
