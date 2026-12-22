"""Left on read, one sentence: the funniest excuse.

The joke is built in three beats, each one raising the stakes of the
beat before it.

Beat one is the physical trap: the message was read while nail
polish was still wet, so typing was genuinely impossible. That is
small, concrete, and believable -- anyone can picture the helpless
hands, and the excuse starts out sounding completely honest.

Beat two reframes that trap in legal language: the thumbs were not
merely dry again, they were legal again. The odd, official-sounding
word choice quietly upgrades a grooming mishap into something that
sounds like it needed permission, which primes the reader for the
escalation without giving it away.

Beat three is the backstory-and-witness escalation, and it is where
the punchline lands. By the time replying was possible, the delay
itself had become the problem: a plain answer would no longer do,
because the silence now needed a backstory to explain it and a
witness to vouch for it. Saving that absurd requirement for the
very last words is deliberate -- the sentence reads as a sincere
apology right up until the final phrase, so the twist arrives too
late to take back and the whole excuse collapses into comedy.
"""

import os

LINE = (
    "Sorry, I read it with wet nail polish, and by the time my thumbs "
    "were legal again the reply needed a backstory and a witness."
)

EXPECTED_LENGTH = 125


def validate(text):
    # Type and length: the exact measured entry, inside the 1-240 gate.
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if len(text) != EXPECTED_LENGTH:
        raise ValueError("entry must be exactly 125 characters")
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be between 1 and 240 characters")

    # UTF-8 round-trip: what gets written must read back unchanged.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry must survive a UTF-8 round trip")

    # One line: real content, and no newline or carriage return.
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if chr(10) in text or chr(13) in text:
        raise ValueError("entry must be a single line")

    # Control characters: checked by code point via ord(), so no
    # escape sequences are needed anywhere in this file.
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must not contain control characters")

    # Single sentence ending: one closing period, nothing after it.
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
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
